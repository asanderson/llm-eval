"""Classify content under a frozen taxonomy using a local generative model."""
from pathlib import Path

from .metrics import report_supplement
from .workload import MODES, fixture_response, load_suite, messages, score, source_file

MANIFEST = {'id': 'categorization', 'version': 1, 'modes': list(MODES),
            'description': 'Content classification under a fixed taxonomy, including unknown and abstention coverage'}
GENERIC_RANKING = False


def validate(case, root, mode='single-label'):
    from llm_eval.experiments.content_common import validate_settings
    validate_settings(case, mode)
    _, tasks = load_suite(case['suite'], mode)
    if case.get('synthetic') and any('fixture_response' not in task for task in tasks):
        raise ValueError('Synthetic categorization requires an explicit fixture_response for every selected task')
    return None


def input_files(case, root, mode):
    suite, _ = load_suite(case['suite'], mode)
    base = Path(case['suite']).resolve().parent
    return sorted({str(source_file(base, task['input']['file'])) for task in suite['tasks']})


def setup_platforms(case, mode):
    return [] if case.get('synthetic') else [case['config']['platform']]


def execute(job, output, root):
    from llm_eval.experiments.content_common import execute_tasks
    validate(job['parameters'], root, job['mode'])
    suite, tasks = load_suite(job['parameters']['suite'], job['mode'])
    return execute_tasks(job, output, root, tasks, benchmark='categorization-' + suite['id'],
                         messages=messages, score=score, fixture_response=fixture_response)
