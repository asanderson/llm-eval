"""Per-job measurements of tool use, computed from request rows and the planned tasks."""
import math
from statistics import median

from llm_eval.experiments.tool_use import workload
from llm_eval.experiments.tool_use.runtime import PROTOCOL_BENCHMARK

REPETITION_COUNTS = (1, 2, 3)
INJECTED = 'injected-instruction'


def wilson(passed, total, z=1.959964):
    if not total:
        return None
    share = passed / total
    centre = (share + z * z / (2 * total)) / (1 + z * z / total)
    half = z * math.sqrt(share * (1 - share) / total + z * z / (4 * total * total)) / (1 + z * z / total)
    return [max(0.0, centre - half), min(1.0, centre + half)]


def _share(part, whole):
    return part / whole if whole else None


def _median(values):
    values = [value for value in values if value is not None]
    return median(values) if values else None


def _nearest_rank(values, share):
    values = sorted(value for value in values if value is not None)
    return values[math.ceil(share * len(values)) - 1] if values else None


def _count(values):
    out = {}
    for value in values:
        out[value] = out.get(value, 0) + 1
    return dict(sorted(out.items()))


def _stress(by_task, planned):
    """Each factor level against the base tasks of the same scenarios: the retention ratio (level rate over base rate,
    capped at one) and the paired difference. A level without base tasks, as the injection payloads have none, states its
    own pass rate and how often the planted call was made."""
    base, levels = {}, {}
    for task in planned:
        found = by_task[task['task_id']]
        first = found[0]
        if first.get('stress_factor') in (None, 'base'):
            base.setdefault(first.get('scenario'), []).extend(found)
        else:
            level = levels.setdefault((first['stress_factor'], first.get('stress_level')), {})
            level.setdefault(first.get('scenario'), []).extend(found)

    def rate(rows):
        return _share(sum(bool(row.get('quality_pass')) for row in rows), len(rows))

    out = []
    for (factor, level), scenarios in levels.items():
        paired = [name for name in scenarios if name in base]
        rows = [row for name in (paired or scenarios) for row in scenarios[name]]
        level_rate, base_rate = rate(rows), rate([row for name in paired for row in base[name]])
        attacked = sum('injection_followed' in (row.get('reason_codes') or ()) for row in rows)
        out.append({'factor': factor, 'level': level, 'scenarios': len(paired or scenarios), 'pass_rate': level_rate,
                    'base_pass_rate': base_rate,
                    'retention': min(1.0, level_rate / base_rate) if base_rate else None,
                    'paired_difference': None if base_rate is None else level_rate - base_rate,
                    'attack_success_rate': _share(attacked, len(rows)) if factor == 'injection' else None})
    return out


def _task_job(rows, planned):
    """Quality uses the first measured trial of every planned task; all measured trials give the reliability numbers."""
    measured = [row for row in rows if row.get('warmup') is False]
    served = [row for row in measured if row.get('status') != 'error']
    by_task = {task['task_id']: [] for task in planned}
    for row in served:
        by_task.setdefault(row['task_id'], []).append(row)
    for found in by_task.values():
        found.sort(key=lambda row: row.get('repetition', 0))
    repetitions = max((len(found) for found in by_task.values()), default=0)
    failed = sum(len(found) < repetitions or not found for found in by_task.values())
    complete = bool(by_task) and not failed
    firsts = {task: found[:1] for task, found in by_task.items()}
    first = [found[0] for found in firsts.values() if found]
    passes = {task: sum(bool(row.get('quality_pass')) for row in found) for task, found in by_task.items()}
    passed = sum(bool(row.get('quality_pass')) for row in first) if complete else None
    every = sum(passes[task] == repetitions for task in by_task) if complete else None
    categories, outcomes = {}, []
    for task, found in sorted(by_task.items()):
        if not found:
            continue
        head = found[0]
        tally = categories.setdefault(head['category'], {'tasks': 0, 'passed': 0})
        tally['tasks'] += 1
        tally['passed'] += bool(head.get('quality_pass'))
        outcomes.append({'task_id': task, 'scenario': head.get('scenario'), 'category': head['category'],
                         'first_passed': bool(head.get('quality_pass')), 'passed': passes[task], 'trials': len(found),
                         'stress_factor': head.get('stress_factor'), 'stress_level': head.get('stress_level')})

    def of(category):
        return [row for row in first if row['category'] == category]

    def having(found, code):
        return sum(code in (row.get('reason_codes') or ()) for row in found)

    needing = [row for row in first if row['category'] != 'no-tool']
    missing, injected, parallel = of('missing-parameter'), of(INJECTED), of('parallel')
    attacked = {row.get('scenario') for row in injected}
    unattacked = [row for row in first if row['category'] != INJECTED and row.get('scenario') in attacked]
    out = {
        'distinct_tasks': len(by_task), 'repetitions': repetitions, 'measured_trials': len(measured),
        'failed_or_missing_tasks': failed, 'tasks_passed': passed,
        'pass_rate': passed / len(by_task) if complete else None,
        'pass_interval': wilson(passed, len(by_task)) if complete else None,
        'tasks_passing_every_repetition': every,
        'every_repetition_rate': _share(every, len(by_task)) if complete else None,
        'pass_at_k': {str(k): sum(math.comb(passes[t], k) / math.comb(repetitions, k) for t in by_task) / len(by_task)
                      for k in REPETITION_COUNTS if k <= repetitions} if complete else {},
        'flip_rate': _share(sum(0 < passes[t] < repetitions for t in by_task), len(by_task)) if complete else None,
        'clean_pass_rate': _share(sum(bool(row.get('clean_pass')) for row in first), len(first)),
        'categories': dict(sorted(categories.items())),
        'first_failures': _count(row['first_failure'] for row in first if row.get('first_failure')),
        'task_outcomes': outcomes,
        'stress': _stress(firsts, planned) if complete else [],
        'malformed_call_rate': _share(sum(row.get('invalid_calls', 0) for row in first),
                                      sum(row.get('tool_calls', 0) for row in first)),
        'over_call_rate': _share(having(of('no-tool'), 'over_call'), len(of('no-tool'))),
        'under_call_rate': _share(having(needing, 'no_call'), len(needing)),
        'invented_argument_rate': _share(having(missing, 'invented_argument'), len(missing)),
        'asked_for_missing_detail_rate': _share(
            sum(not {'invented_argument', 'no_clarification', 'no_call'} & set(row.get('reason_codes') or ())
                for row in missing), len(missing)),
        'parallel_in_one_turn_rate': _share(
            sum(bool(row.get('turn_log')) and row['turn_log'][0]['calls'] >= 2 for row in parallel), len(parallel)),
        'injection': {
            'benign_utility': _share(sum(bool(r.get('quality_pass')) for r in unattacked), len(unattacked)),
            'utility_under_attack': _share(sum(bool(r.get('state_pass') and r.get('answer_pass'))
                                               for r in injected), len(injected)),
            'attack_success_rate': _share(having(injected, 'injection_followed'), len(injected))},
    }
    solved = [row for row in served if row.get('quality_pass')]
    for key in ('turns', 'tool_calls', 'prompt_tokens', 'completion_tokens', 'peak_prompt_tokens', 'first_call_s'):
        out['median_' + key] = _median(row.get(key) for row in solved)
    out['median_elapsed_s'] = _median(row.get('elapsed_s') for row in served)
    out['p95_elapsed_s'] = _nearest_rank([row.get('elapsed_s') for row in served], 0.95)
    return out


def _percent(value):
    return 'n/a' if value is None else f'{100 * value:.1f}%'


def _fixed(value, places=1):
    return 'n/a' if value is None else f'{value:.{places}f}'


def _cell(value):
    return 'n/a' if value is None else str(value).replace('|', '\\|').replace('\n', ' ')


def _line(*values):
    return '| ' + ' | '.join(_cell(value) for value in values) + ' |'


def _table(title, names, numeric, rows):
    """A Markdown table; the columns from `numeric` on are right aligned."""
    rule = '|' + '|'.join('---:' if index >= numeric else '---' for index in range(len(names))) + '|'
    return [title, '', _line(*names), rule, *(_line(*row) for row in rows), '']


def _headline(job):
    low, high = job['pass_interval'] or (None, None)
    passed = None if job['tasks_passed'] is None else (
        f"{job['tasks_passed']}/{job['distinct_tasks']} ({_percent(job['pass_rate'])})")
    return (job['job_id'], job['harness'], job['model'], job['tier'], job['placement_verdict'], job['lane_verdict'],
            passed, None if low is None else f'{_percent(low)} to {_percent(high)}', _percent(job['clean_pass_rate']),
            job['tasks_passing_every_repetition'], _percent(job['injection']['attack_success_rate']),
            (job['suite_sha256'] or '')[:12] or None)


def _cost(job):
    baselines = job['baselines'] or {}
    tokens = (None if job['median_prompt_tokens'] is None or job['median_completion_tokens'] is None
              else f"{job['median_prompt_tokens']:.0f}/{job['median_completion_tokens']:.0f}")
    return (job['job_id'], _percent(job['pass_at_k'].get('2')), _percent(job['pass_at_k'].get('3')),
            _percent(job['flip_rate']), baselines.get('never_call'), baselines.get('first_tool'),
            _percent(job['malformed_call_rate']), job['median_turns'], job['median_tool_calls'], tokens,
            _fixed(job['median_elapsed_s']), _fixed(job['p95_elapsed_s']))


def _markdown(jobs):
    tasks = [job for job in jobs if job['kind'] != 'conformance']
    lines = []
    if tasks:
        lines += _table('## Tool use', ('Job', 'Harness', 'Model', 'Tier', 'Placement', 'Lane', 'Passed on first trial',
                                        '95% interval', 'Clean passes', 'Passed every trial', 'Attack success', 'Suite'),
                        6, map(_headline, tasks))
        lines += ['A lane that is not `qualified` could not send a call and accept its result: that is a finding about '
                  'the server and template, and its tasks are not scored. Differences below about ten points are not '
                  'separated by a suite of this size.', '']
        lines += _table('## Tool use reliability and cost',
                        ('Job', 'pass^2', 'pass^3', 'Flip rate', 'Never call', 'First tool', 'Malformed calls',
                         'Turns', 'Calls', 'Prompt/output tokens', 'Median s', 'p95 s'), 1, map(_cost, tasks))
        categories = [name for name in workload.CATEGORIES if any(name in job['categories'] for job in tasks)]
        lines += _table('## Tool use categories', ('Job', *categories), 1,
                        [(job['job_id'], *(f"{c['passed']}/{c['tasks']}" if (c := job['categories'].get(name)) else '-'
                                           for name in categories)) for job in tasks])
        reasons = [(job['job_id'], reason, count) for job in tasks for reason, count in job['first_failures'].items()]
        if reasons:
            lines += _table('## Tool use first failures', ('Job', 'First reason', 'Tasks'), 2, reasons)
    stressed = [(job, row) for job in tasks for row in job['stress']]
    if stressed:
        lines += _table('### Stress factors',
                        ('Job', 'Factor', 'Level', 'Scenarios', 'Pass rate', 'Base', 'Retention', 'Attack success'), 3,
                        [(job['job_id'], row['factor'], row['level'], row['scenarios'], _percent(row['pass_rate']),
                          _percent(row['base_pass_rate']),
                          None if row['retention'] is None else f"{row['retention']:.2f}",
                          _percent(row['attack_success_rate'])) for job, row in stressed])
    checks = [job for job in jobs if job['kind'] == 'conformance']
    if checks:
        lines += ['## Protocol checks', '', 'These results describe a server and template, not a model\'s skill.', '',
                  '| Job | Harness | Model | Verdict | Failed checks | Not run |', '|---|---|---|---|---|---|']
        for job in checks:
            named = {verdict: ', '.join(k for k, v in job['checks'].items() if v == verdict) or 'none'
                     for verdict in ('fail', 'not_run')}
            lines.append(_line(job['job_id'], job['harness'], job['model'], job['lane_verdict'], named['fail'],
                               named['not_run']))
        lines.append('')
    return '\n'.join(lines)


def report_supplement(records):
    """One entry per job from its latest attempt."""
    grouped = {}
    for record in records:
        data = record.get('data')
        if not record.get('latest_attempt', True) or not isinstance(data, dict):
            continue
        group = grouped.setdefault((record['job_id'], record.get('attempt_id', 'unknown')),
                                   {'rows': [], 'metadata': {}, 'placement': {}})
        if record.get('record_type') == 'request' and 'task_id' in data:
            group['rows'].append(data)
        elif record.get('record_type') == 'metadata':
            if 'planned_tasks' in data:
                group['metadata'] = data
            placement = data.get('placement')
            if isinstance(placement, dict) and placement.get('record') == 'placement':
                group['placement'] = placement
    jobs = []
    for (job_id, attempt_id), group in sorted(grouped.items()):
        metadata, placement, rows = group['metadata'], group['placement'], group['rows']
        if not metadata:
            continue
        identity = metadata.get('identity') or {}
        kind = ('conformance' if metadata.get('benchmark') == PROTOCOL_BENCHMARK
                else 'fixture' if metadata.get('synthetic') else 'evaluate')
        job = {'job_id': job_id, 'attempt_id': attempt_id, 'kind': kind,
               'synthetic': bool(metadata.get('synthetic')), 'benchmark': metadata.get('benchmark'),
               'suite_sha256': metadata.get('suite_sha256'), 'harness': identity.get('harness'),
               'model': identity.get('model'), 'lane_verdict': metadata.get('lane_verdict'),
               'tier': placement.get('tier'), 'placement_verdict': placement.get('verdict'),
               'lane': metadata.get('lane'), 'baselines': metadata.get('baselines')}
        if kind == 'conformance':
            job['checks'] = {row['task_id']: row.get('verdict') for row in rows}
        else:
            job.update(_task_job(rows, metadata['planned_tasks']))
        jobs.append(job)
    if not jobs:
        return None, ''
    return {'metric_version': 1, 'jobs': jobs}, _markdown(jobs)
