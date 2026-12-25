"""Answer accuracy on distinct questions; timing on every measured repetition."""
from collections import Counter, defaultdict
import math

from llm_eval.experiments.content_common import suite_lines, truncated
from llm_eval.report import quantile

TIMING_KEYS = ('elapsed_s', 'first_output_s', 'first_visible_s', 'output_tokens_per_wall_second',
               'backend_decode_tps', 'backend_prefill_tps', 'backend_load_s', 'prompt_tokens', 'completion_tokens')


def _ratio(numerator, denominator):
    return numerator / denominator if denominator else None


def _correct(row):
    return row.get('status') == 'ok' and row.get('answer_correct') is True


def _groups(tasks, key):
    result = {}
    for name in sorted({row[key] for row in tasks}):
        members = [row for row in tasks if row[key] == name]
        correct = sum(_correct(row) for row in members)
        result[name] = {'questions': len(members), 'correct': correct, 'accuracy': correct / len(members)}
    return result


def qa_metrics(rows, planned_tasks=()):
    """Scores of one job. The first measured repetition of each planned question counts; a failed, invalid or
    missing question counts as wrong and stays in every denominator."""
    measured = [row for row in rows if not row.get('warmup')]
    first = {}
    for row in measured:
        if row['task_id'] not in first or row.get('repetition', 0) < first[row['task_id']].get('repetition', 0):
            first[row['task_id']] = row
    for task in planned_tasks:
        first.setdefault(task['task_id'], {**task, 'status': 'missing'})
    tasks = list(first.values())
    if not tasks:
        return {}
    correct = sum(_correct(row) for row in tasks)
    answerable = [row for row in tasks if row['answer_type'] != 'none']
    unanswerable = [row for row in tasks if row['answer_type'] == 'none']
    spans = [row for row in tasks if row['answer_type'] == 'span']
    timing = {}
    for key in TIMING_KEYS:
        values = [row[key] for row in measured if row.get('status') == 'ok' and not row.get('synthetic')
                  and type(row.get(key)) in {int, float} and math.isfinite(row[key])]
        timing[key] = {'requests': len(values), 'p50': quantile(values, .5), 'p95': quantile(values, .95)}
    return {
        'synthetic': any(row.get('synthetic') for row in tasks),
        'questions': len(tasks), 'documents': len({row.get('document_sha256') for row in tasks}),
        'measured_requests': len(measured), 'correct': correct, 'accuracy': correct / len(tasks),
        'answerable_questions': len(answerable),
        'answerable_accuracy': _ratio(sum(_correct(row) for row in answerable), len(answerable)),
        'abstentions': sum(row.get('status') == 'ok' and row.get('abstained') is True for row in answerable),
        'unanswerable_questions': len(unanswerable),
        'unanswerable_declined': sum(_correct(row) for row in unanswerable),
        'unanswerable_answered': sum(row.get('status') == 'ok' and row.get('answer_correct') is False
                                     for row in unanswerable),
        'span_questions': len(spans),
        'span_f1_mean': _ratio(sum((row.get('span_f1') or 0.0) if row.get('status') == 'ok' else 0.0
                                   for row in spans), len(spans)),
        'invalid_answers': sum(row.get('status') == 'invalid' for row in tasks),
        'truncated_answers': sum(truncated(row) for row in tasks),      # a part of the invalid answers
        'errors': sum(row.get('status') == 'error' for row in tasks),
        'missing_questions': sum(row.get('status') == 'missing' for row in tasks),
        'answer_kinds': dict(sorted(Counter(row.get('answer_kind') or '<none>' for row in tasks).items())),
        'by_answer_type': _groups(tasks, 'answer_type'),
        'by_category': _groups(tasks, 'category'),
        'first_request_status': dict(sorted(Counter(row.get('status', 'missing') for row in tasks).items())),
        'request_status': dict(sorted(Counter(row.get('status', 'missing') for row in measured).items())),
        'timing_all_measured_repetitions': timing,
    }


def qa_report(records):
    """One entry per job and fixture flag, from the latest attempt of each job."""
    groups, planned, benchmarks, suites = defaultdict(list), defaultdict(list), {}, {}
    for record in records:
        if not record['latest_attempt']:
            continue
        row, job = record['data'], record['job_id']
        if record['record_type'] == 'request' and 'answer_type' in row:
            key = (job, bool(row.get('synthetic')))
            groups[key].append(row)
            benchmarks[key] = row.get('benchmark')
        elif record['record_type'] == 'metadata' and record.get('source_file') == 'metadata.json':
            suites[job, bool(row.get('synthetic', False))] = row.get('suite')
            for task in row.get('planned_tasks', []):
                if 'answer_type' in task:
                    key = (job, bool(row.get('synthetic', False)))
                    planned[key].append({'synthetic': row.get('synthetic', False), **task})
                    benchmarks.setdefault(key, row.get('benchmark'))
    result = []
    for key in sorted(set(groups) | set(planned)):
        metrics = qa_metrics(groups[key], planned[key])
        if metrics:
            result.append({'job_id': key[0], 'benchmark': benchmarks[key], 'suite': suites.get(key), **metrics})
    return result


def report_supplement(records):
    report = qa_report(records)
    if not report:
        return None, ''

    def share(value):
        return 'unavailable' if value is None else f'{value:.4g}'

    lines = ['## Financial report questions', '',
             'Accuracy counts the first measured reply to each distinct question. A number is correct within 1 % of '
             'an accepted gold value, a yes-or-no answer must be the JSON boolean, a text answer must match every '
             'gold span after normalization, and an unanswerable question is correct only when the answer is null. '
             'Invalid replies, errors and missing questions stay in the denominator. '
             'The figure in parentheses after the invalid count is the truncated part: invalid replies that the server '
             'cut for length (finish reason `length`), as when a reply reaches the output cap `max_output_tokens`. '
             'Whether a higher cap would have made them valid is not known. Timing uses every successful '
             'measured repetition and excludes fixtures.', '',
             '[Scores by category and answer type, answer kinds and timing](financial-analysis-summary.json)', '',
             '| Job | Test set | Questions | Accuracy | Numbers | Yes or no | Text: exact / F1 | Unanswerable declined | '
             'Invalid (truncated) / error / missing |',
             '|---|---|---:|---:|---:|---:|---:|---:|---:|']
    for row in report:
        types = row['by_answer_type']

        def typed(name):
            group = types.get(name)
            return f"{group['correct']}/{group['questions']}" if group else '-'

        text = f"{typed('span')} / {share(row['span_f1_mean'])}" if row['span_questions'] else '-'
        declined = (f"{row['unanswerable_declined']}/{row['unanswerable_questions']}"
                    if row['unanswerable_questions'] else '-')
        name = (row['benchmark'] or '-').removeprefix('financial-analysis-')
        lines.append(f"| {row['job_id']} | {name} | {row['questions']} | {share(row['accuracy'])} | {typed('number')} | "
                     f"{typed('boolean')} | {text} | {declined} | "
                     f"{row['invalid_answers']} ({row['truncated_answers']}) / {row['errors']} / {row['missing_questions']} |")
    return report, '\n'.join(lines + suite_lines(report)) + '\n'
