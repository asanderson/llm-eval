"""Static proxies of one reply, job totals and the report supplement. Test results come only from the isolated grading lane."""
import html
import math
import statistics

from llm_eval.common import digest
from .checks import analyze_python, extract_code
from .workload import LANGUAGES

MAX_REPLY_CHARS = 262144


def score(text, task, language='python'):
    """The static checks of one reply. `quality_pass` is the static verdict. The test fields stay empty until a grade
    job fills them, so a report never shows a static pass as a functional one. `score(None, task)` is the empty row of
    a planned task: it fixes the denominators before any request is made."""
    row = {'quality_pass': False, 'format_valid': False, 'code_blocks': 0, 'parses': False, 'syntax_error': None,
           'entry_point_defined': False, 'parameters_match': False, 'placeholder_body': False, 'forbidden_names': [],
           'code_lines': 0, 'max_lines': task['max_lines'], 'within_line_budget': False, 'static_pass': False,
           'code_sha256': None, 'entry_point': task['entry_point'], 'language': language,
           'tests_sha256': task['tests']['sha256'], 'tests_total': len(task['_tests']['calls']),
           'tests_passed': None, 'tests_pass': None, 'grade_status': None, 'quality_basis': 'static_checks'}
    if text is None:
        return row
    if not isinstance(text, str) or len(text) > MAX_REPLY_CHARS:
        return dict(row, status='invalid', error_type='ReplyTooLarge')
    code, blocks = extract_code(text, LANGUAGES[language][0])
    row['code_blocks'] = blocks
    if code is None:
        return dict(row, status='invalid', error_type='NoCodeBlock')
    row.update(format_valid=True, code_sha256=digest(code.encode('utf-8')), **analyze_python(code, task))
    row['within_line_budget'] = row['code_lines'] <= task['max_lines']
    row['static_pass'] = (row['parses'] and row['entry_point_defined'] and row['parameters_match']
                          and not row['placeholder_body'] and not row['forbidden_names'] and row['within_line_budget'])
    row['quality_pass'] = row['static_pass']
    return row


def planned_tasks(suite):
    """The empty row of every task of a suite: the denominators of a job, whatever its requests come to."""
    return [{'task_id': task['id'], 'category': task['category'], **score(None, task, suite['language'])} for task in suite['tasks']]


def _number(value):
    return isinstance(value, (float, int)) and not isinstance(value, bool) and math.isfinite(value) and value >= 0


def _cell(value):
    """A value as the text of one table cell: line breaks become spaces and `&`, `<`, `>`, `[`, `]` and `|` are escaped,
    so that a value read from an attempt directory is inert text in a published report."""
    text = ' '.join(str(value).splitlines())
    return html.escape(text, quote=False).replace('[', '\\[').replace(']', '\\]').replace('|', '\\|')


def aggregate(rows, planned_tasks=()):
    """Totals of one job. Quality uses the first measured repetition of every planned task, so a failed or missing task
    counts against the job; timing uses every successful measured repetition."""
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
    ok = [row for row in tasks if row.get('status') == 'ok']
    graded = [row for row in tasks if row.get('grade_status') is not None]
    passed = [row for row in graded if row.get('tests_pass')]
    repeated = {}
    for row in measured:
        if row.get('grade_status') is not None:
            repeated.setdefault(row['task_id'], []).append(bool(row.get('tests_pass')))
    tests_total = sum(row.get('tests_total') or 0 for row in graded)
    times = [row['elapsed_s'] for row in measured if row.get('status') == 'ok' and not row.get('synthetic') and _number(row.get('elapsed_s'))]
    speeds = [row['output_tokens_per_wall_second'] for row in measured
              if row.get('status') == 'ok' and not row.get('synthetic') and _number(row.get('output_tokens_per_wall_second'))]
    lines = [row['code_lines'] for row in ok if row.get('code_lines')]
    static = sum(bool(row.get('static_pass')) for row in ok)
    return {'distinct_tasks': count,
            'format_valid_tasks': sum(bool(row.get('format_valid')) for row in ok),
            'parsed_tasks': sum(bool(row.get('parses')) for row in ok),
            'static_pass_tasks': static, 'static_pass_rate': static / count if count else None,
            'forbidden_use_tasks': sum(bool(row.get('forbidden_names')) for row in ok),
            'failed_or_missing_tasks': count - len(ok),
            'code_lines_median': statistics.median(lines) if lines else None,
            'graded_tasks': len(graded), 'tests_pass_tasks': len(passed),
            'pass_at_1': len(passed) / count if graded else None,
            'hidden_tests_passed_share': sum(row.get('tests_passed') or 0 for row in graded) / tests_total if tests_total else None,
            'tasks_passing_every_repetition': sum(all(flags) for flags in repeated.values()) if repeated else None,
            'timing_all_measured_repetitions': {
                'requests': len(times), 'median_s': statistics.median(times) if times else None,
                'p95_s': sorted(times)[math.ceil(.95 * len(times)) - 1] if times else None,
                'output_tokens_per_wall_second_median': statistics.median(speeds) if speeds else None}}


def report_supplement(records):
    """One row per job from its latest attempt: request rows, the planned-task manifest and the placement record."""
    grouped = {}
    for record in records:
        if not record.get('latest_attempt', True):
            continue
        data = record.get('data', {})
        if not isinstance(data, dict):
            continue
        is_request = record.get('record_type') == 'request' and 'task_id' in data
        is_manifest = record.get('record_type') == 'metadata' and 'planned_tasks' in data
        is_placement = (record.get('record_type') == 'metadata' and isinstance(data.get('placement'), dict)
                        and data['placement'].get('record') == 'placement')
        if not (is_request or is_manifest or is_placement):
            continue
        key = (record['job_id'], record.get('attempt_id', 'unknown'))
        group = grouped.setdefault(key, {'rows': [], 'planned': [], 'synthetic': False, 'settings': {}, 'placement': {}})
        if is_request:
            group['rows'].append(data)
        elif is_manifest:
            group['planned'] = [task for task in data['planned_tasks'] if isinstance(task, dict) and 'task_id' in task] \
                if isinstance(data['planned_tasks'], list) else []
            group['synthetic'] = bool(data.get('synthetic'))
            group['settings'] = data.get('experiment_settings') or {}
        else:
            group['placement'] = data['placement']
    jobs = []
    for key, group in sorted(grouped.items()):
        settings, placement = group['settings'], group['placement']
        graded = 'graded_job_id' in settings
        declared = settings.get('placement') if isinstance(settings.get('placement'), dict) else {}
        jobs.append({'job_id': key[0], 'attempt_id': key[1], 'synthetic': group['synthetic'],
                     'kind': 'grade' if graded else 'fixture' if group['synthetic'] else 'generate',
                     'graded_job_id': settings.get('graded_job_id'), 'graded_attempt_id': settings.get('graded_attempt_id'),
                     'tier': settings.get('tier') or placement.get('tier') or declared.get('tier'),
                     'lane': settings.get('lane') or placement.get('lane'),
                     'placement_verdict': settings.get('placement_verdict') or placement.get('verdict'),
                     'weight_gib': settings.get('weight_gib') or placement.get('weight_gib'),
                     'host_paging': placement.get('host_paging'), 'sampled_swap_activity': placement.get('sampled_swap_activity'),
                     'disk_read_gib': placement.get('disk_read_gib'), 'disk_read_run_gib': placement.get('disk_read_run_gib'),
                     **aggregate(group['rows'], group['planned'])})
    if not jobs:
        return None, ''

    def number(value):
        return f'{value:.3f}' if value is not None else 'n/a'

    lines = ['## Code generation evaluation', '',
             'Format, parsing, signature, forbidden-name and length checks are static proxies read from the syntax tree; '
             'they do not establish that a program is correct. Hidden tests passed are shown only for a graded job: the '
             'programs of its first measured repetitions ran against the hidden tests of their tasks in an isolated '
             'container, either at the end of the generation job or in a later grade job, whose row repeats the generation '
             'timings of the attempt it graded. A job that was not graded shows n/a.', '',
             'Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; '
             'timing uses all successful measured repetitions. Synthetic fixtures have no inference timings. The tier '
             'comes from the locked weight bytes and the hardware profile; the placement verdict comes from the sampled '
             'GPU memory, the backend log and the host paging evidence of the run.', '',
             '| Job | Kind | Tier | Placement | Tasks | Format valid | Static checks passed | Hidden tests passed | Median s | Output tok/s |',
             '|---|---|---|---|---:|---:|---:|---:|---:|---:|']
    for job in jobs:
        timing = job['timing_all_measured_repetitions']
        placement = job['placement_verdict'] or ('synthetic fixture' if job['synthetic'] else 'not recorded')
        tests = f"{job['tests_pass_tasks']}/{job['distinct_tasks']}" if job['graded_tasks'] else 'n/a'
        lines.append(f"| {_cell(job['job_id'])} | {job['kind']} | {_cell(job['tier'] or 'n/a')} | {_cell(placement)} | {job['distinct_tasks']} | "
                     f"{job['format_valid_tasks']}/{job['distinct_tasks']} | {job['static_pass_tasks']}/{job['distinct_tasks']} | "
                     f"{tests} | {number(timing['median_s'])} | {number(timing['output_tokens_per_wall_second_median'])} |")
    return {'metric_version': 1, 'quality_repetition_policy': 'first measured attempt per distinct task',
            'static_checks_establish_correctness': False, 'jobs': jobs}, '\n'.join(lines) + '\n'
