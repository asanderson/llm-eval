"""Local visual analysis over frozen original images and timestamped frame sequences."""
import json
from pathlib import Path
import re

from llm_eval.core.contracts import fields

from .metrics import report_supplement, score
from .workload import asset_path, load_suite, messages

MANIFEST = {'id': 'visual-analysis', 'version': 1, 'modes': ['fixture', 'evaluate'],
            'description': 'Image and ordered-frame analysis with frozen media, strict task scoring and local inference'}
GENERIC_RANKING = False


def validate(case, root, mode='fixture'):
    from llm_eval.experiments.content_common import validate_settings
    if mode not in MANIFEST['modes']:
        raise ValueError('Unknown visual-analysis mode')
    validate_settings(case, mode, allowed_fields=('vision',))
    if mode == 'fixture' and not case.get('synthetic'):
        raise ValueError('Visual fixture mode requires synthetic: true')
    if mode == 'evaluate' and case.get('synthetic'):
        raise ValueError('Visual evaluate mode requires synthetic: false')
    if mode == 'evaluate' or 'vision' in case:
        vision = case.get('vision')
        if not isinstance(vision, dict):
            raise ValueError('Measured visual inference requires vision encoder provenance')
        fields(vision, {'encoder', 'projector_sha256', 'preprocessing_notes'},
               {'encoder', 'projector_sha256', 'preprocessing_notes'})
        if vision['encoder'] not in {'integrated', 'separate'}:
            raise ValueError('Vision encoder must be integrated or separate')
        projector = vision['projector_sha256']
        if vision['encoder'] == 'integrated' and projector is not None:
            raise ValueError('Integrated vision encoder is covered by model_sha256; projector_sha256 must be null')
        if vision['encoder'] == 'separate' and (not isinstance(projector, str) or
                not (projector.startswith('REPLACE_') or re.fullmatch(r'[a-f0-9]{64}', projector))):
            raise ValueError('Separate vision encoder requires projector_sha256')
        if not isinstance(vision['preprocessing_notes'], str) or not vision['preprocessing_notes'].strip():
            raise ValueError('Record vision preprocessing_notes')
    load_suite(case['suite'])
    return None


def input_files(parameters, root, mode):
    suite = load_suite(parameters['suite'])
    directory = Path(parameters['suite']).parent
    return sorted({str(asset_path(directory, frame['file']).resolve())
                   for task in suite['tasks'] for frame in task['frames']})


def setup_platforms(parameters, mode):
    # Externally prepared servers: the experiment never installs or launches a runtime.
    return []


def fixture_response(task):
    return json.dumps(task['expected'], ensure_ascii=False)


def execute(job, output, root):
    from llm_eval.experiments.content_common import execute_tasks
    validate(job['parameters'], root, job['mode'])
    if not job['parameters'].get('synthetic'):
        vision = job['parameters']['vision']
        if any(isinstance(value, str) and any(marker in value.upper() for marker in ('REPLACE', 'TODO'))
               for value in vision.values()):
            raise ValueError('Record exact vision encoder and preprocessing provenance before evaluation')
    suite = load_suite(job['parameters']['suite'])
    return execute_tasks(job, output, root, suite['tasks'], benchmark=suite['benchmark'],
                         messages=messages, score=score, fixture_response=fixture_response)
