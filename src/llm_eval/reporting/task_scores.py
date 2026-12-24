"""Read per-job task scores exactly as published by each experiment's scorer."""
import json
from collections import defaultdict

from .evidence import number

SUPPLEMENTS = {
    'transcription': 'cohorts',
    'summarization': 'jobs',
    'categorization': None,
    'visual-analysis': None,
    'embedding-models': 'jobs',
    'financial-analysis': None,
    'entity-recognition': None,
    'code-generation': 'jobs',
    'tool-use': 'jobs',
}


def read_scores(bundle, experiment):
    by_job = defaultdict(list)
    if experiment not in SUPPLEMENTS:
        return by_job
    path = bundle / f'{experiment}-summary.json'
    if not path.is_file():
        return by_job
    data = json.loads(path.read_text(encoding='utf-8'))
    key = SUPPLEMENTS[experiment]
    rows = data.get(key, []) if key and isinstance(data, dict) else data
    for row in rows if isinstance(rows, list) else []:
        if isinstance(row, dict) and row.get('job_id') and row.get('category') is None:
            by_job[row['job_id']].append(row)
    return by_job


def percent(n):
    return f'{n:.2%}' if number(n) else 'unavailable'


def count(n):
    return str(n) if isinstance(n, int) and not isinstance(n, bool) else '?'


def describe(experiment, row):
    if experiment == 'transcription':
        words = (row.get('corpus') or {}).get('words') or {}
        rtf = (row.get('timing') or {}).get('rtf')
        speed = f'{rtf:.3f}' if number(rtf) else 'unavailable'
        return (f"WER {percent(words.get('rate'))} ({count(words.get('errors'))}/{count(words.get('reference'))} words), "
                f"{count(row.get('quality_tasks'))}/{count(row.get('planned_tasks'))} clips scored, RTF {speed}")
    if experiment == 'summarization':
        return (f"{count(row.get('proxy_checks_passed'))}/{count(row.get('distinct_tasks'))} proxy passes, "
                f"{count(row.get('human_review_pending_tasks'))} awaiting human review")
    if experiment == 'categorization':
        metric = 'exact set' if row.get('classification_mode') == 'multi-label' else 'correct label'
        return (f"{metric} {percent(row.get('accuracy'))} on {count(row.get('unique_tasks'))} tasks, "
                f"macro-F1 {percent(row.get('macro_f1'))}, accepted {percent(row.get('accepted_share'))}")
    if experiment == 'embedding-models':
        speed = (row.get('indexing') or {}).get('passages_per_s')
        rate = f'{speed:.3g} passages/s indexed' if number(speed) else 'indexing speed unavailable'
        return (f"nDCG@10 {percent(row.get('ndcg_at_10'))} on {count(row.get('planned_queries'))} queries, "
                f"recall@10 {percent(row.get('recall_at_10'))}, {rate}")
    if experiment == 'financial-analysis':
        return (f"accuracy {percent(row.get('accuracy'))} on {count(row.get('questions'))} questions, "
                f"{count(row.get('invalid_answers'))} invalid, unanswerable declined "
                f"{count(row.get('unanswerable_declined'))}/{count(row.get('unanswerable_questions'))}")
    if experiment == 'entity-recognition':
        return (f"micro-F1 {percent(row.get('micro_f1'))} on {count(row.get('texts'))} texts, "
                f"precision {percent(row.get('precision'))}, recall {percent(row.get('recall'))}, "
                f"{count(row.get('invalid_replies'))} invalid")
    if experiment == 'tool-use':
        if row.get('kind') == 'conformance':
            failed = sum(verdict == 'fail' for verdict in (row.get('checks') or {}).values())
            return f"protocol checks: {failed} failed, lane {row.get('lane_verdict') or 'not recorded'}"
        attacks = (row.get('injection') or {}).get('attack_success_rate')
        tasks = count(row.get('distinct_tasks'))
        return (f"{count(row.get('tasks_passed'))}/{tasks} tasks pass on the first trial, "
                f"{count(row.get('tasks_passing_every_repetition'))}/{tasks} on every trial, injected instructions "
                f"followed {percent(attacks)}, tier {row.get('tier') or 'n/a'} "
                f"({row.get('placement_verdict') or 'placement not recorded'})")
    if experiment == 'code-generation':
        tests = (f"{count(row.get('tests_pass_tasks'))}/{count(row.get('distinct_tasks'))} tasks pass hidden tests"
                 if row.get('graded_tasks') else 'hidden tests not run')
        return (f"{tests}, static checks {count(row.get('static_pass_tasks'))}/{count(row.get('distinct_tasks'))}, "
                f"tier {row.get('tier') or 'n/a'} ({row.get('placement_verdict') or 'placement not recorded'})")
    return (f"exact task {percent(row.get('task_accuracy'))} on {count(row.get('unique_tasks'))} tasks, "
            f"valid format {percent(row.get('format_valid_rate'))}")


def headline(record):
    experiment = record['experiment']
    if experiment not in SUPPLEMENTS:
        return None
    rows = record.get('task_scores') or []
    if not rows:
        return 'task score not published'
    return ' / '.join(describe(experiment, row) for row in rows)


def audio_workload(record, requests):
    """Group complete observations only when both scored media and references match."""
    rows = record['task_scores']
    if record['synthetic'] or record['status'] != 'succeeded' or len(rows) != 1:
        return None
    row = rows[0]
    first = [r for r in requests if r.get('repetition') == 0]
    items = [(r.get('task_id'), r.get('media_sha256'), r.get('reference_sha256')) for r in first]
    suites = record['observation']['suites']
    if (not items or any(not all(i) for i in items) or len({i[0] for i in items}) != len(items)
            or not suites or not row.get('normalization') or any(r.get('status') != 'ok' for r in requests)
            or len(items) != row.get('planned_tasks') or len(items) != row.get('quality_tasks')
            or row.get('successful_requests') != row.get('planned_requests')):
        return None
    from llm_eval.common import digest
    return digest([suites, sorted(items), row['normalization'], row.get('planned_requests')])
