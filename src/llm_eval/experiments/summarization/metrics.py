"""Deterministic summary proxies, deliberately separate from factuality review."""
import math
import re
import statistics
import unicodedata

from llm_eval.core.contracts import fields
from llm_eval.experiments.content_common import trial_outcomes, truncated
from .workload import strict_json


def tokens(text):
    return re.findall(r"\w+(?:['’]\w+)?", unicodedata.normalize('NFKC', text).casefold())


def rouge_l(candidate, reference):
    """Unstemmed, whole-summary ROUGE-L with the documented Unicode word tokenizer."""
    predicted, expected = tokens(candidate), tokens(reference)
    previous = [0] * (len(expected) + 1)
    for word in predicted:
        current = [0]
        for index, gold in enumerate(expected, 1):
            current.append(previous[index - 1] + 1 if word == gold else max(previous[index], current[-1]))
        previous = current
    matched = previous[-1]
    precision = matched / len(predicted) if predicted else 0
    recall = matched / len(expected) if expected else 0
    return {'precision': precision, 'recall': recall,
            'f1': 2 * precision * recall / (precision + recall) if precision + recall else 0}


def _contains(haystack, needle):
    return bool(needle) and any(haystack[index:index + len(needle)] == needle
                               for index in range(len(haystack) - len(needle) + 1))


def score(text, task):
    source_words = len(tokens(' '.join(s['text'] for s in task['_segments'])))
    row = {'quality_pass': False, 'summary_format_valid': False, 'human_review_pending': True,
           'key_fact_total': len(task['key_facts']), 'key_facts_covered': 0,
           'key_fact_recall': 0, 'covered_fact_ids': [], 'rouge_l_precision': 0,
           'rouge_l_recall': 0, 'rouge_l_f1': 0, 'summary_words': 0, 'source_words': source_words,
           'compression_ratio': None, 'within_word_budget': False, 'word_budget': task['word_budget'],
           'claims': 0, 'cited_claims': 0, 'citation_coverage': 0, 'unknown_citations': 0,
           'all_citations_known': False, 'source_sha256': task['source']['sha256'],
           **task.get('_lineage', {})}
    if text is None:
        return row
    try:
        if not isinstance(text, str) or len(text) > 65536:
            raise ValueError('Response too large')
        data = fields(strict_json(text), {'bullets'}, {'bullets'})
        bullets = data['bullets']
        if not isinstance(bullets, list) or not 1 <= len(bullets) <= 64:
            raise ValueError('Expected 1 to 64 bullets')
        for bullet in bullets:
            fields(bullet, {'text', 'source_ids'}, {'text', 'source_ids'})
            if not isinstance(bullet['text'], str) or not tokens(bullet['text']):
                raise ValueError('Expected textual claims')
            ids = bullet['source_ids']
            if not isinstance(ids, list) or len(ids) > 128 or any(not isinstance(x, str) for x in ids) or len(set(ids)) != len(ids):
                raise ValueError('Expected unique source IDs')
    except (ValueError, TypeError, RecursionError):
        return dict(row, status='invalid', error_type='InvalidSummary')
    combined = ' '.join(bullet['text'] for bullet in bullets)
    words = tokens(combined)
    # Match within a bullet, never across unrelated adjacent claims.
    bullet_words = [tokens(bullet['text']) for bullet in bullets]
    covered = [fact['id'] for fact in task['key_facts']
               if any(_contains(part, tokens(phrase)) for part in bullet_words for phrase in fact['alternatives'])]
    known = {s['id'] for s in task['_segments']}
    unknown = sum(source_id not in known for bullet in bullets for source_id in bullet['source_ids'])
    cited = sum(bool(bullet['source_ids']) and all(x in known for x in bullet['source_ids']) for bullet in bullets)
    rouge = rouge_l(combined, task['reference_summary'])
    row.update(summary_format_valid=True, key_facts_covered=len(covered), covered_fact_ids=covered,
               key_fact_recall=len(covered) / len(task['key_facts']),
               **{'rouge_l_' + key: value for key, value in rouge.items()},
               summary_words=len(words), compression_ratio=len(words) / source_words if source_words else None,
               within_word_budget=len(words) <= task['word_budget'], claims=len(bullets), cited_claims=cited,
               citation_coverage=cited / len(bullets), unknown_citations=unknown, all_citations_known=unknown == 0)
    row['quality_pass'] = (row['within_word_budget'] and cited == len(bullets) and
                           len(covered) == len(task['key_facts']) and unknown == 0)
    return row


def aggregate(rows, planned_tasks=()):
    measured = [row for row in rows if not row.get('warmup')]
    first = {}
    for row in measured:
        task_id = row['task_id']
        if task_id not in first or row.get('repetition', 0) < first[task_id].get('repetition', 0):
            first[task_id] = row
    for planned in planned_tasks:
        first.setdefault(planned['task_id'], dict(planned, status='missing', quality_pass=False))
    tasks = list(first.values())
    count = len(tasks)
    fact_total = sum(row.get('key_fact_total', 0) for row in tasks)
    covered = sum(row.get('key_facts_covered', 0) for row in tasks if row.get('status') == 'ok')
    times = [row['elapsed_s'] for row in measured if row.get('status') == 'ok' and not row.get('synthetic')
             and isinstance(row.get('elapsed_s'), (float, int)) and not isinstance(row['elapsed_s'], bool)
             and math.isfinite(row['elapsed_s']) and row['elapsed_s'] >= 0]
    passed = sum(row.get('status') == 'ok' and row.get('quality_pass', False) for row in tasks)
    lane = trial_outcomes(measured)
    return {**({'variability': lane} if lane else {}),      # absent outside a variability lane
            'distinct_tasks': count, 'distinct_sources': len({row['source_sha256'] for row in tasks}),
            'proxy_checks_passed': passed, 'proxy_pass_rate': passed / count if count else None,
            'failed_or_missing_tasks': sum(row.get('status') != 'ok' for row in tasks),
            'invalid_tasks': sum(row.get('status') == 'invalid' for row in tasks),
            'truncated_tasks': sum(truncated(row) for row in tasks),      # a part of the invalid tasks
            'key_facts_total': fact_total, 'key_facts_covered': covered,
            'key_fact_recall': covered / fact_total if fact_total else None,
            'rouge_l_f1_macro': sum(row.get('rouge_l_f1', 0) for row in tasks if row.get('status') == 'ok') / count if count else None,
            'citation_coverage_macro': sum(row.get('citation_coverage', 0) for row in tasks if row.get('status') == 'ok') / count if count else None,
            'unknown_citations': sum(row.get('unknown_citations', 0) for row in tasks),
            'word_budget_compliant_tasks': sum(row.get('status') == 'ok' and row.get('within_word_budget', False) for row in tasks),
            'human_review_pending_tasks': count,
            'timing_all_measured_repetitions': {'requests': len(times),
                                               'median_s': statistics.median(times) if times else None,
                                               'p95_s': sorted(times)[math.ceil(.95 * len(times)) - 1] if times else None}}


def report_supplement(records):
    grouped = {}
    for record in records:
        if not record.get('latest_attempt', True):
            continue
        data = record.get('data', {})
        if not isinstance(data, dict):
            continue
        is_request = record.get('record_type') == 'request' and 'task_id' in data
        is_manifest = record.get('record_type') == 'metadata' and 'planned_tasks' in data
        if not is_request and not is_manifest:
            continue
        key = (record['job_id'], record.get('attempt_id', 'unknown'))
        group = grouped.setdefault(key, {'rows': [], 'planned': [], 'synthetic': bool(data.get('synthetic'))})
        if is_request:
            group['rows'].append(data)
        else:
            group['planned'] = data['planned_tasks']
    jobs = [{'job_id': key[0], 'attempt_id': key[1], 'synthetic': group['synthetic'],
             **aggregate(group['rows'], group['planned'])} for key, group in sorted(grouped.items())]
    lines = ['## Summarization evaluation', '',
             'ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, '
             'entailment or completeness. Every task still needs human review for factual claims, omissions, '
             'negation, attribution and chronology.', '',
             'Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; '
             'timing uses all successful measured repetitions. Synthetic fixtures have no inference timings. '
             'Invalid counts the replies that broke the output contract or exceeded a declared token budget. The figure in '
             'parentheses is the truncated part, which the server cut for length (finish reason `length`), as when a reply '
             'reaches the output cap `max_output_tokens`; whether a higher cap would have made them valid is not known.', '',
             '| Job | Evidence | Tasks | Proxy checks passed | Invalid (truncated) | Key-fact recall | ROUGE-L F1 | '
             'Citation coverage | Human review pending |',
             '|---|---|---:|---:|---:|---:|---:|---:|---:|']
    def number(value):
        return f'{value:.3f}' if value is not None else 'n/a'
    for job in jobs:
        lines.append(f"| {job['job_id']} | {'synthetic fixture' if job['synthetic'] else 'model requests'} | "
                     f"{job['distinct_tasks']} | {job['proxy_checks_passed']}/{job['distinct_tasks']} | "
                     f"{job['invalid_tasks']} ({job['truncated_tasks']}) | "
                     f"{number(job['key_fact_recall'])} | {number(job['rouge_l_f1_macro'])} | "
                     f"{number(job['citation_coverage_macro'])} | {job['human_review_pending_tasks']} |")
    lanes = [job for job in jobs if job.get('variability')]
    if lanes:
        lines += ['', '### Variability lane', '',
                  'In these jobs the measured trials of a task differ in the seed, at the temperature of the case. A task '
                  'passes a trial when its proxy checks pass. Quality above is the first trial; the columns below say how many '
                  'tasks pass every trial and how many pass at least one. All planned tasks are the denominator. '
                  'The proxy limits above apply to every trial.', '',
                  '| Job | Varied | Trials per task | First trial passes | Pass every trial | Pass any trial | Mixed tasks |',
                  '|---|---|---:|---:|---:|---:|---:|']
        for job in lanes:
            lane, tasks = job['variability'], job['distinct_tasks']
            lines.append(f"| {job['job_id']} | {lane['varied']} | {lane['trials_per_task']} | {job['proxy_checks_passed']}/{tasks} | "
                         f"{lane['pass_every_trial']}/{tasks} | {lane['pass_any_trial']}/{tasks} | {lane['mixed_tasks']} |")
    return {'metric_version': 1, 'quality_repetition_policy': 'first measured attempt per distinct task',
            'human_review_required': True, 'jobs': jobs}, '\n'.join(lines) + '\n'
