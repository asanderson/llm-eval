"""Transcription supplement over sanitized, latest-attempt measurements."""
from collections import defaultdict

from .metrics import NORMALIZATION, aggregate
from .runtime import BENCHMARK


def report_supplement(records):
    requests, metadata = defaultdict(list), {}
    for record in records:
        if not record.get('latest_attempt'):
            continue
        data = record.get('data', {})
        if data.get('benchmark') != BENCHMARK:
            continue
        if record['record_type'] == 'request':
            requests[record['job_id']].append(data)
        elif record['record_type'] == 'metadata' and record.get('source_file') == 'metadata.json':
            metadata[record['job_id']] = data
    if not metadata:
        return None, ''
    cohorts = []
    for job_id, info in sorted(metadata.items()):
        tasks = info.get('tasks', [])
        for category in [None, *sorted({task['category'] for task in tasks})]:
            planned = info['planned_tasks'] if category is None else sum(t['category'] == category for t in tasks)
            rows = [row for row in requests[job_id] if category is None or row['category'] == category]
            cohorts.append({'job_id': job_id, 'category': category, **aggregate(rows, planned, info['repeats']),
                            'synthetic': info.get('synthetic', False)})
    value = {'schema_version': 1, 'benchmark': BENCHMARK, 'normalization': NORMALIZATION,
             'quality_repetition': 0, 'cohorts': cohorts}
    lines = ['## Transcription measurements', '',
             'Corpus WER and CER sum substitutions, deletions and insertions before dividing by reference length. '
             'Quality uses the first measured repetition per task; errors and missing tasks remain in coverage and are never replaced by later successes. '
             'Rates describe returned transcripts; compare coverage alongside the rates. CER excludes spaces.', '',
             'RTF is total successful request wall seconds divided by the corresponding decoded audio seconds over all measured repetitions. '
             'The request includes audio preparation, wrapper startup, model loading and transcription. Warmups and errors are excluded from rates and timings, '
             'and remain in raw records. Synthetic fixtures measure no speech quality or model performance.', '',
             '| Job | Category | Scored / planned tasks | Errors / missing tasks | Corpus WER | Corpus CER | Word S / D / I | RTF |',
             '|---|---|---:|---:|---:|---:|---:|---:|']
    def fmt(value):
        return 'unavailable' if value is None else f'{value:.6g}'
    for cohort in cohorts:
        words, characters = cohort['corpus']['words'], cohort['corpus']['characters']
        lines.append('| ' + ' | '.join([cohort['job_id'], cohort['category'] or 'all categories',
                     f"{cohort['quality_tasks']} / {cohort['planned_tasks']}",
                     f"{cohort['failed_quality_tasks']} / {cohort['missing_quality_tasks']}",
                     fmt(words['rate']), fmt(characters['rate']),
                     f"{words['substitutions']} / {words['deletions']} / {words['insertions']}", fmt(cohort['timing']['rtf'])]) + ' |')
    return value, '\n'.join(lines) + '\n'
