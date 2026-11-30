"""Versioned transcript normalization and deterministic edit-count metrics."""
from __future__ import annotations

import math
import statistics
import unicodedata

NORMALIZATION = 'unicode-nfkc-casefold-punctuation-space-v1'
MAX_ALIGNMENT_CELLS = 4_000_000


def normalize(text):
    """NFKC, casefold, Unicode punctuation to spaces, then collapse whitespace.

    Digits are not spelled out, accents are retained, and symbols are not removed.
    This is a fixed comparison policy, not a language-specific ASR normalizer.
    """
    text = unicodedata.normalize('NFKC', text).casefold()
    return ' '.join(''.join(' ' if unicodedata.category(c).startswith('P') else c for c in text).split())


def align(reference, hypothesis):
    """Levenshtein S/D/I counts. Equal-cost choices prefer substitution, deletion, insertion.

    A row holds cost and counts, so memory is linear in hypothesis length. Work is
    bounded: split long recordings into frozen clips before evaluation.
    """
    n, m = len(reference), len(hypothesis)
    if n * m > MAX_ALIGNMENT_CELLS:
        raise ValueError('Transcript alignment is too large; split the recording into shorter clips')
    previous = [(j, 0, 0, j) for j in range(m + 1)]
    for i, expected in enumerate(reference, 1):
        current = [(i, 0, i, 0)]
        for j, actual in enumerate(hypothesis, 1):
            if expected == actual:
                current.append(previous[j - 1])
            else:
                cost, substitutions, deletions, insertions = previous[j - 1]
                sub = (cost + 1, substitutions + 1, deletions, insertions)
                cost, substitutions, deletions, insertions = previous[j]
                delete = (cost + 1, substitutions, deletions + 1, insertions)
                cost, substitutions, deletions, insertions = current[j - 1]
                insert = (cost + 1, substitutions, deletions, insertions + 1)
                current.append(min((sub, delete, insert), key=lambda item: item[0]))
        previous = current
    errors, substitutions, deletions, insertions = previous[-1]
    return {'reference': n, 'hypothesis': m, 'substitutions': substitutions, 'deletions': deletions,
            'insertions': insertions, 'errors': errors, 'rate': errors / n if n else None}


def score(reference, hypothesis):
    expected, actual = normalize(reference), normalize(hypothesis)
    return {'normalization': NORMALIZATION, 'words': align(expected.split(), actual.split()),
            'characters': align(expected.replace(' ', ''), actual.replace(' ', ''))}


def number(value):
    return type(value) in (int, float) and math.isfinite(value)


def aggregate(rows, planned_tasks, repeats):
    """Quality uses repetition zero once per task; timing uses all successful repetitions.

    Failed/missing first repetitions are explicit coverage, never replaced by a
    later success. WER/CER are conditional on returned transcripts; their coverage
    is part of the result. Empty successful transcripts count deletions normally.
    """
    measured = [r for r in rows if r.get('warmup') is False]
    first = [r for r in measured if r.get('repetition') == 0]
    if len({r['task_id'] for r in first}) != len(first):
        raise ValueError('Duplicate first measured transcription task')
    scored = [r for r in first if r.get('status') == 'ok' and isinstance(r.get('scores'), dict)]
    good = [r for r in measured if r.get('status') == 'ok']
    corpus = {}
    for unit in ('words', 'characters'):
        counts = {key: sum(r['scores'][unit][key] for r in scored)
                  for key in ('reference', 'hypothesis', 'substitutions', 'deletions', 'insertions', 'errors')}
        counts['rate'] = counts['errors'] / counts['reference'] if counts['reference'] else None
        corpus[unit] = counts
    # Paired observations only: a missing duration cannot lower the RTF denominator.
    timed = [r for r in good if r.get('synthetic') is False and number(r.get('elapsed_s'))
             and r['elapsed_s'] >= 0 and number(r.get('audio_duration_s')) and r['audio_duration_s'] > 0]
    wall = sum(r['elapsed_s'] for r in timed) if timed else None
    audio = sum(r['audio_duration_s'] for r in timed) if timed else None
    timing = {'requests': len(timed), 'wall_s_total': wall, 'audio_duration_s_total': audio,
              'rtf': wall / audio if audio else None,
              'wall_s_median': statistics.median(r['elapsed_s'] for r in timed) if timed else None}
    for field in ('preprocessing_s', 'adapter_s'):
        values = [r[field] for r in timed if number(r.get(field))]
        timing[field + '_median'] = statistics.median(values) if values else None
    return {'normalization': NORMALIZATION, 'planned_tasks': planned_tasks, 'quality_tasks': len(scored),
            'failed_quality_tasks': len(first) - len(scored), 'missing_quality_tasks': max(0, planned_tasks - len(first)),
            'warmup_requests': len(rows) - len(measured), 'measured_requests': len(measured),
            'planned_requests': planned_tasks * repeats, 'successful_requests': len(good),
            'failed_requests': len(measured) - len(good), 'missing_requests': max(0, planned_tasks * repeats - len(measured)),
            'corpus': corpus, 'timing': timing, 'synthetic': any(r.get('synthetic') for r in rows)}
