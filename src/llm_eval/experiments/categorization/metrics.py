"""Fixed-taxonomy scores on distinct tasks; timing on all measured repetitions."""
from collections import Counter, defaultdict
import math
from statistics import mean

from llm_eval.report import quantile


def _ratio(numerator, denominator):
    return numerator / denominator if denominator else None


def _accepted(row):
    return row.get('status') == 'ok' and row.get('prediction_valid') is True and not row.get('abstained')


def classification_metrics(rows, planned_tasks=()):
    from llm_eval.experiments.content_common import truncated
    measured = [row for row in rows if not row.get('warmup')]
    first = {}
    for row in measured:
        if row['task_id'] not in first or row.get('repetition', 0) < first[row['task_id']].get('repetition', 0):
            first[row['task_id']] = row
    for task in planned_tasks:
        first.setdefault(task['task_id'], {**task, 'status': 'missing', 'predicted_labels': [],
                                          'prediction_valid': False, 'abstained': False})
    tasks = list(first.values())
    if not tasks:
        return {}
    taxonomy = tasks[0]
    if any((row['classification_mode'], row['taxonomy_sha256'], row['class_ids']) !=
           (taxonomy['classification_mode'], taxonomy['taxonomy_sha256'], taxonomy['class_ids']) for row in tasks):
        raise ValueError('Classification metrics require one mode and fixed taxonomy')
    labels = taxonomy['class_ids']
    correct, accepted, confusion = 0, [], Counter()
    counts = {label: Counter() for label in labels}
    for row in tasks:
        gold = set(row['expected_labels'])
        prediction = set(row.get('predicted_labels', [])) if _accepted(row) else set()
        if _accepted(row):
            accepted.append(row)
        correct += _accepted(row) and prediction == gold
        for label in labels:
            counts[label]['tp'] += label in gold and label in prediction
            counts[label]['fp'] += label not in gold and label in prediction
            counts[label]['fn'] += label in gold and label not in prediction
        if taxonomy['classification_mode'] == 'single-label':
            if prediction:
                chosen = next(iter(prediction))
            elif row.get('status') in {'error', 'missing', 'invalid'}:
                chosen = '<' + row['status'] + '>'
            elif row.get('abstained'):
                chosen = '<abstain>'
            else:
                chosen = '<invalid>'
            confusion[next(iter(gold)), chosen] += 1
    per_class = []
    for label in labels:
        tp, fp, fn = (counts[label][key] for key in ('tp', 'fp', 'fn'))
        per_class.append({'label': label, 'support': tp + fn, 'predicted': tp + fp,
                          'true_positive': tp, 'false_positive': fp, 'false_negative': fn,
                          'precision': _ratio(tp, tp + fp) or 0.0, 'recall': _ratio(tp, tp + fn) or 0.0,
                          'f1': _ratio(2 * tp, 2 * tp + fp + fn) or 0.0})
    total = {key: sum(value[key] for value in counts.values()) for key in ('tp', 'fp', 'fn')}
    timing = {}
    for key in ('elapsed_s', 'client_request_wall_s', 'first_output_s', 'first_visible_s',
                'output_tokens_per_wall_second', 'backend_decode_tps', 'backend_prefill_tps',
                'backend_load_s', 'prompt_tokens', 'completion_tokens'):
        values = [row[key] for row in measured if row.get('status') == 'ok' and not row.get('synthetic')
                  and type(row.get(key)) in {int, float} and math.isfinite(row[key])]
        timing[key] = {'requests': len(values), 'p50': quantile(values, .5), 'p95': quantile(values, .95)}
    return {
        'classification_mode': taxonomy['classification_mode'], 'taxonomy_id': taxonomy['taxonomy_id'],
        'taxonomy_sha256': taxonomy['taxonomy_sha256'], 'synthetic': any(row.get('synthetic') for row in tasks),
        'unique_tasks': len(tasks), 'distinct_source_hashes': len({row.get('source_sha256') for row in tasks}),
        'measured_requests': len(measured), 'accuracy': correct / len(tasks),
        'macro_f1': mean(label['f1'] for label in per_class), 'macro_f1_class_count': len(labels),
        'micro_f1': _ratio(2 * total['tp'], 2 * total['tp'] + total['fp'] + total['fn']),
        'accepted_tasks': len(accepted), 'accepted_share': len(accepted) / len(tasks),
        'accepted_accuracy': _ratio(correct, len(accepted)),
        'abstentions': sum(row.get('abstained') is True and row.get('status') == 'ok' for row in tasks),
        'unknown_predictions': sum(_accepted(row) and row.get('predicted_labels') == [row['unknown_label']] for row in tasks),
        'invalid_predictions': sum(row.get('status') == 'invalid' for row in tasks),
        'truncated_predictions': sum(truncated(row) for row in tasks),      # a part of the invalid predictions
        'errors': sum(row.get('status') == 'error' for row in tasks),
        'missing_tasks': sum(row.get('status') == 'missing' for row in tasks),
        'first_request_status': dict(sorted(Counter(row.get('status', 'missing') for row in tasks).items())),
        'request_status': dict(sorted(Counter(row.get('status', 'missing') for row in measured).items())),
        'per_class': per_class,
        'confusion': ([{'expected': a, 'predicted': b, 'count': count}
                       for (a, b), count in sorted(confusion.items())]
                      if taxonomy['classification_mode'] == 'single-label' else None),
        'timing_all_measured_repetitions': timing,
    }


def classification_report(records):
    groups, planned, benchmarks = defaultdict(list), defaultdict(list), {}

    def cohort(job, row):
        return job, row['classification_mode'], row['taxonomy_sha256'], bool(row.get('synthetic'))

    for record in records:
        if not record['latest_attempt']:
            continue
        row, job = record['data'], record['job_id']
        if record['record_type'] == 'request' and 'classification_mode' in row:
            key = cohort(job, row)
            groups[key].append(row)
            benchmarks[key] = row.get('benchmark')
        elif record['record_type'] == 'metadata' and record.get('source_file') == 'metadata.json':
            for task in row.get('planned_tasks', []):
                if 'classification_mode' in task:
                    task = {'synthetic': row.get('synthetic', False), **task}
                    key = cohort(job, task)
                    planned[key].append(task)
                    benchmarks.setdefault(key, row.get('benchmark'))
    result = []
    for key in sorted(set(groups) | set(planned)):
        metrics = classification_metrics(groups[key], planned[key])
        if metrics:
            result.append({'job_id': key[0], 'benchmark': benchmarks[key], **metrics})
    return result


def report_supplement(records):
    report = classification_report(records)
    if not report:
        return None, ''
    lines = ['## Content categorization', '',
             'Accuracy is exact label-set agreement on the first measured request per distinct task. '
             'Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. '
             'The figure in parentheses after the invalid count is the truncated part: invalid outputs that the server '
             'cut for length (finish reason `length`), as when a reply reaches the output cap `max_output_tokens`. '
             'Whether a higher cap would have made them valid is not known. '
             'Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. '
             'Timing uses all successful measured repetitions and excludes synthetic fixtures.', '',
             '[Per-class scores, confusion, coverage, and timing](categorization-summary.json)', '',
             '| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid (truncated) / error / missing |',
             '|---|---|---:|---:|---:|---:|---:|---:|---:|']
    for row in report:
        def value(key):
            return 'unavailable' if row[key] is None else f'{row[key]:.4g}'
        lines.append(f"| {row['job_id']} | {row['classification_mode']} | {row['unique_tasks']} | "
                     f"{value('accuracy')} | {value('macro_f1')} | {value('micro_f1')} | {row['accepted_tasks']} | "
                     f"{row['abstentions']} | {row['invalid_predictions']} ({row['truncated_predictions']}) / "
                     f"{row['errors']} / {row['missing_tasks']} |")
    return report, '\n'.join(lines) + '\n'
