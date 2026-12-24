"""Named entity mentions in short texts, extracted by a local generative model."""
from llm_eval.experiments.content_common import execute_tasks, validate_settings

from .metrics import report_supplement
from .workload import MODES, fixture_response, load_suite, messages, score

MANIFEST = {'id': 'entity-recognition', 'version': 1, 'modes': list(MODES),
            'description': 'Named entity mentions of declared types in short texts, scored as strict entity-level '
                           'micro-F1 against frozen gold mentions'}
GENERIC_RANKING = False


def validate(case, root, mode='extraction'):
    validate_settings(case, mode)
    suite = load_suite(case['suite'], mode)
    if case.get('synthetic') and any('fixture_response' not in task for task in suite['tasks']):
        raise ValueError('A synthetic entity-recognition case needs a fixture_response for every text')
    return None


def input_files(case, root, mode):
    return load_suite(case['suite'], mode)['files']


def setup_platforms(case, mode):
    return [] if case.get('synthetic') else [case['config']['platform']]


def execute(job, output, root):
    validate(job['parameters'], root, job['mode'])
    suite = load_suite(job['parameters']['suite'], job['mode'])
    return execute_tasks(job, output, root, suite['tasks'], benchmark='entity-recognition-' + suite['id'],
                         messages=messages, score=score, fixture_response=fixture_response,
                         suite_record={key: suite[key] for key in ('id', 'origin', 'license')})
