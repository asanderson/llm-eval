"""Strict entity-level scores on distinct texts; timing on every measured repetition."""
from collections import Counter, defaultdict
import math

from llm_eval.experiments.content_common import suite_lines, truncated
from llm_eval.report import quantile

TIMING_KEYS = ('elapsed_s', 'first_output_s', 'first_visible_s', 'output_tokens_per_wall_second',
               'backend_decode_tps', 'backend_prefill_tps', 'backend_load_s', 'prompt_tokens', 'completion_tokens')
COUNTS = ('true_positives', 'false_positives', 'false_negatives', 'text_true_positives', 'text_false_positives',
          'text_false_negatives', 'unknown_type_mentions', 'unsupported_mentions', 'predicted_mentions')


def _ratio(numerator, denominator):
    return numerator / denominator if denominator else None


def _f1(tp, fp, fn):
    return _ratio(2 * tp, 2 * tp + fp + fn)


def _counts(row):
    """The counts a row contributes: its own when the reply was accepted, otherwise none predicted."""
    if row.get('status') == 'ok':
        return ({key: row[key] for key in COUNTS},
                {item['type']: {key: item[key] for key in ('tp', 'fp', 'fn')} for item in row['by_type']})
    gold = row['gold_mentions']
    counts = {key: 0 for key in COUNTS}
    counts.update(false_negatives=gold, text_false_negatives=gold)
    return counts, {item['type']: {'tp': 0, 'fp': 0, 'fn': item['tp'] + item['fn']} for item in row['by_type']}


def ner_metrics(rows, planned_tasks=()):
    """Scores of one job. The first measured repetition of each planned text counts; a failed, invalid or missing
    reply predicts nothing, so its gold mentions stay false negatives."""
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
    totals, types = Counter(), defaultdict(Counter)
    for row in tasks:
        counts, by_type = _counts(row)
        totals.update(counts)
        for name, values in by_type.items():
            types[name].update(values)
    tp, fp, fn = totals['true_positives'], totals['false_positives'], totals['false_negatives']
    per_type = {}
    for name in sorted(types):
        values = types[name]
        per_type[name] = {'support': values['tp'] + values['fn'], 'predicted': values['tp'] + values['fp'],
                          'precision': _ratio(values['tp'], values['tp'] + values['fp']),
                          'recall': _ratio(values['tp'], values['tp'] + values['fn']),
                          'f1': _f1(values['tp'], values['fp'], values['fn'])}
    scored = [values['f1'] for values in per_type.values() if values['support'] or values['predicted']]
    timing = {}
    for key in TIMING_KEYS:
        values = [row[key] for row in measured if row.get('status') == 'ok' and not row.get('synthetic')
                  and type(row.get(key)) in {int, float} and math.isfinite(row[key])]
        timing[key] = {'requests': len(values), 'p50': quantile(values, .5), 'p95': quantile(values, .95)}
    exact = sum(row.get('status') == 'ok' and row.get('exact_match') is True for row in tasks)
    return {
        'synthetic': any(row.get('synthetic') for row in tasks),
        'texts': len(tasks), 'measured_requests': len(measured),
        'gold_mentions': tp + fn, 'predicted_mentions': totals['predicted_mentions'],
        'true_positives': tp, 'false_positives': fp, 'false_negatives': fn,
        'precision': _ratio(tp, tp + fp), 'recall': _ratio(tp, tp + fn), 'micro_f1': _f1(tp, fp, fn),
        'macro_f1': sum(scored) / len(scored) if scored else None, 'macro_types': len(scored),
        'text_only_f1': _f1(totals['text_true_positives'], totals['text_false_positives'],
                            totals['text_false_negatives']),
        'exact_texts': exact, 'exact_text_share': exact / len(tasks),
        'unknown_type_mentions': totals['unknown_type_mentions'],
        'unsupported_mentions': totals['unsupported_mentions'],
        'invalid_replies': sum(row.get('status') == 'invalid' for row in tasks),
        'truncated_replies': sum(truncated(row) for row in tasks),      # a part of the invalid replies
        'errors': sum(row.get('status') == 'error' for row in tasks),
        'missing_texts': sum(row.get('status') == 'missing' for row in tasks),
        'by_type': per_type,
        'by_category': {name: {'texts': sum(row['category'] == name for row in tasks),
                               'exact': sum(row['category'] == name and row.get('status') == 'ok'
                                            and row.get('exact_match') is True for row in tasks)}
                        for name in sorted({row['category'] for row in tasks})},
        'first_request_status': dict(sorted(Counter(row.get('status', 'missing') for row in tasks).items())),
        'request_status': dict(sorted(Counter(row.get('status', 'missing') for row in measured).items())),
        'timing_all_measured_repetitions': timing,
    }


def ner_report(records):
    """One entry per job and fixture flag, from the latest attempt of each job."""
    groups, planned, benchmarks, suites = defaultdict(list), defaultdict(list), {}, {}
    for record in records:
        if not record['latest_attempt']:
            continue
        row, job = record['data'], record['job_id']
        if record['record_type'] == 'request' and 'gold_mentions' in row:
            key = (job, bool(row.get('synthetic')))
            groups[key].append(row)
            benchmarks[key] = row.get('benchmark')
        elif record['record_type'] == 'metadata' and record.get('source_file') == 'metadata.json':
            suites[job, bool(row.get('synthetic', False))] = row.get('suite')
            for task in row.get('planned_tasks', []):
                if 'gold_mentions' in task:
                    key = (job, bool(row.get('synthetic', False)))
                    planned[key].append({'synthetic': row.get('synthetic', False), **task})
                    benchmarks.setdefault(key, row.get('benchmark'))
    result = []
    for key in sorted(set(groups) | set(planned)):
        metrics = ner_metrics(groups[key], planned[key])
        if metrics:
            result.append({'job_id': key[0], 'benchmark': benchmarks[key], 'suite': suites.get(key), **metrics})
    return result


def report_supplement(records):
    report = ner_report(records)
    if not report:
        return None, ''

    def share(value):
        return 'unavailable' if value is None else f'{value:.4g}'

    lines = ['## Entity mentions', '',
             'Scores count the first measured reply to each distinct text. A predicted mention is correct only when '
             'its text, after whitespace is collapsed, and its type equal a gold mention; each gold mention matches '
             'at most once. Invalid replies, errors and missing texts predict nothing, so their gold mentions stay '
             'false negatives. The figure in parentheses after the invalid count is the truncated part: invalid replies '
             'that the server cut for length (finish reason `length`), as when a reply reaches the output cap '
             '`max_output_tokens`. Whether a higher cap would have made them valid is not known. '
             'Macro-F1 averages the declared types that have gold or predicted mentions. Timing uses '
             'every successful measured repetition and excludes fixtures.', '',
             '[Scores by type, exact texts by category, counts and timing](entity-recognition-summary.json)', '',
             '| Job | Test set | Texts | Micro-F1 | Precision | Recall | Macro-F1 | Text-only F1 | Exact texts | '
             'Unsupported / unknown type | Invalid (truncated) / error / missing |',
             '|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|']
    for row in report:
        name = (row['benchmark'] or '-').removeprefix('entity-recognition-')
        lines.append(f"| {row['job_id']} | {name} | {row['texts']} | {share(row['micro_f1'])} | {share(row['precision'])} | "
                     f"{share(row['recall'])} | {share(row['macro_f1'])} | {share(row['text_only_f1'])} | "
                     f"{row['exact_texts']}/{row['texts']} | "
                     f"{row['unsupported_mentions']} / {row['unknown_type_mentions']} | "
                     f"{row['invalid_replies']} ({row['truncated_replies']}) / {row['errors']} / {row['missing_texts']} |")
    return report, '\n'.join(lines + suite_lines(report)) + '\n'
