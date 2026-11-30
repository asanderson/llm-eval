"""Strict visual answers and task-level scores without repetition or retry selection bias."""
from collections import Counter, defaultdict
import json
from statistics import mean

from llm_eval.report import quantile, safe_cell


def score(text, task):
    expected = task['expected']

    def unique_object(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError('Duplicate JSON field')
            result[key] = value
        return result

    def invalid_constant(value):
        raise ValueError('Nonfinite JSON value')

    answer = None
    if isinstance(text, str) and len(text) <= 128 * 1024:
        try:
            answer = json.loads(text, object_pairs_hook=unique_object, parse_constant=invalid_constant)
        except (ValueError, TypeError, RecursionError):
            pass
    answer = answer if isinstance(answer, dict) else {}
    correct = sum(type(answer.get(k)) is type(v) and answer.get(k) == v for k, v in expected.items())
    valid = set(answer) == set(expected) and all(type(answer.get(k)) is type(v) for k, v in expected.items())
    return {'visual_format_valid': valid, 'visual_correct_fields': correct, 'visual_expected_fields': len(expected),
            'visual_kind': task['kind'], 'visual_frame_count': len(task['frames']),
            'visual_frames': [{k: f[k] for k in ('sha256', 'bytes', 'mime', 'width', 'height', 'timestamp_ms')}
                              for f in task['frames']],
            'quality_pass': valid and correct == len(expected), 'quality': correct / len(expected)}


def visual_metrics(rows, planned_tasks=()):
    measured = [r for r in rows if not r.get('warmup')]
    first = {}
    for row in measured:
        task_id = row['task_id']
        if task_id not in first or row.get('repetition', 0) < first[task_id].get('repetition', 0):
            first[task_id] = row
    missing = 0
    for task in planned_tasks:
        if task['task_id'] not in first:
            first[task['task_id']] = {**task, 'status': 'missing', 'quality_pass': False,
                                      'visual_correct_fields': 0, 'visual_format_valid': False}
            missing += 1
    tasks = list(first.values())

    def aggregate(population):
        count = len(population)
        fields = sum(r['visual_expected_fields'] for r in population)
        good = [r for r in population if r.get('status') == 'ok']
        return {'unique_tasks': count, 'task_accuracy': sum(r.get('quality_pass') is True for r in good) / count if count else None,
                'expected_fields': fields, 'field_accuracy': sum(r.get('visual_correct_fields', 0) for r in good) / fields if fields else None,
                'format_valid_rate': sum(r.get('visual_format_valid') is True for r in good) / count if count else None,
                'first_request_status': dict(Counter(r.get('status', 'unknown') for r in population))}

    categories = defaultdict(list)
    for row in tasks:
        categories[row.get('category', 'unspecified')].append(row)
    timing = {}
    for field in ('elapsed_s', 'first_output_s', 'first_visible_s', 'output_tokens_per_wall_second'):
        values = [r[field] for r in measured if r.get('status') == 'ok' and
                  not r.get('synthetic') and type(r.get(field)) in {int, float}]
        timing[field] = {'requests': len(values), 'p50': quantile(values, .5), 'p95': quantile(values, .95)}
    per_category = [{'category': category, **aggregate(population)} for category, population in sorted(categories.items())]
    return {**aggregate(tasks), 'measured_requests': len(measured), 'missing_tasks': missing,
            'synthetic': any(r.get('synthetic') for r in measured),
            'request_status': dict(Counter(r.get('status', 'unknown') for r in measured)),
            'per_category': per_category,
            'macro_category_task_accuracy': mean(r['task_accuracy'] for r in per_category) if per_category else None,
            'timing_all_measured_repetitions': timing}


def report_supplement(records):
    groups = defaultdict(list)
    names, metadata = {}, {}
    for record in records:
        if not record.get('latest_attempt'):
            continue
        if record.get('source_file') == 'job.json':
            names[record['job_id']] = record['data'].get('case_id', record['job_id'])
        if record.get('source_file') == 'metadata.json' and 'planned_tasks' in record['data']:
            key = record['job_id'], record['data'].get('benchmark', 'visual')
            metadata[key] = record['data']
            groups[key]       # retain an attempt that produced metadata but no measured request
        if record['record_type'] == 'request' and record['data'].get('task_id') is not None:
            row = record['data']
            if not row.get('warmup'):
                groups[record['job_id'], row.get('benchmark', 'visual')].append(row)
    if not groups:
        return None, ''
    data = []
    for (job, benchmark), rows in sorted(groups.items()):
        meta = metadata.get((job, benchmark), {})
        metric = visual_metrics(rows, meta.get('planned_tasks', []))
        metric['synthetic'] = metric['synthetic'] or meta.get('synthetic', False)
        data.append({'job_id': job, 'benchmark': benchmark, **metric,
                     'planned_measured_requests': meta.get('measured_requests')})
    lines = ['## Visual analysis scores', '',
             'Task scores use the first measured repetition of each task, including errors. Warmups are excluded; '
             'timing uses all successful measured repetitions. These original fixtures check the harness and do not '
             'establish accuracy on representative images or native video.', '',
             '[Category scores, field denominators, failures and timing](visual-analysis-summary.json)', '',
             '| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |',
             '|---|---|---:|---:|---:|---:|---:|']

    def fmt(value):
        return 'unavailable' if value is None else f'{value:.4g}'

    for row in data:
        name = str(safe_cell(names.get(row['job_id'], row['job_id']))).replace('|', '\\|').replace('\n', ' ')
        lines.append(f"| {name} | {str(row['synthetic']).lower()} | {row['unique_tasks']} | {row['measured_requests']} | "
                     f"{fmt(row['task_accuracy'])} | {fmt(row['field_accuracy'])} | {fmt(row['format_valid_rate'])} |")
    return data, '\n'.join(lines) + '\n\n'
