"""Frozen local media and offline configuration validation."""
from pathlib import Path, PurePosixPath
import re

from llm_eval.adapters import endpoint_parts
from llm_eval.common import finite_number, read_json, sha256_file
from llm_eval.core.contracts import fields, identifier, integer
from .metrics import NORMALIZATION, normalize

MEDIA_SUFFIXES = {'.wav', '.flac', '.mp3', '.mp4', '.m4a', '.aac', '.ogg', '.webm', '.mov'}


def text(value, name, maximum=500):
    if not isinstance(value, str) or not value.strip() or len(value) > maximum or '\x00' in value:
        raise ValueError(name + ' must be a non-empty bounded string')
    return value


def hashed_file(path, expected):
    if not isinstance(path, str) or not Path(path).is_file():
        raise ValueError('Expected an existing local file')
    if not isinstance(expected, str) or not re.fullmatch('[a-f0-9]{64}', expected):
        raise ValueError('Expected a lowercase SHA256 hash')
    if sha256_file(path) != expected:
        raise ValueError('Input hash mismatch')
    return Path(path)


def media_path(directory, value):
    if (not isinstance(value, str) or not value.strip() or '\\' in value or ':' in value
            or PurePosixPath(value).is_absolute() or '..' in PurePosixPath(value).parts
            or PurePosixPath(value).as_posix() != value or value == '.'):
        raise ValueError('Media must use a relative POSIX path without parent traversal')
    path = Path(directory) / value
    if path.is_symlink() or not path.resolve().is_relative_to(Path(directory).resolve()):
        raise ValueError('Media must remain within the suite directory')
    if path.suffix.lower() not in MEDIA_SUFFIXES:
        raise ValueError('Unsupported local media extension')
    return path.resolve()


def load_suite(path):
    path = Path(path)
    suite = read_json(path)
    fields(suite, {'schema_version', 'id', 'synthetic', 'content_kind', 'normalization', 'provenance', 'tasks'},
           {'schema_version', 'id', 'synthetic', 'content_kind', 'normalization', 'provenance', 'tasks'})
    if type(suite['schema_version']) is not int or suite['schema_version'] != 1:
        raise ValueError('Transcription suite schema_version must be 1')
    identifier(suite['id'])
    if type(suite['synthetic']) is not bool:
        raise ValueError('Suite synthetic must be true or false')
    expected_kind = 'mock-response-protocol' if suite['synthetic'] else 'speech'
    if suite['content_kind'] != expected_kind:
        raise ValueError('Suite content_kind must agree with its synthetic label')
    if suite['normalization'] != NORMALIZATION:
        raise ValueError('Unsupported transcription normalization policy')
    text(suite['provenance'], 'provenance', 4000)
    if not isinstance(suite['tasks'], list) or not 1 <= len(suite['tasks']) <= 10000:
        raise ValueError('Suite needs between 1 and 10000 tasks')
    seen = set()
    for task in suite['tasks']:
        fields(task, {'id', 'category', 'media', 'sha256', 'duration_s', 'language', 'reference'},
               {'id', 'category', 'media', 'sha256', 'duration_s', 'language', 'reference'})
        identifier(task['id']); identifier(task['category'])
        if task['id'] in seen:
            raise ValueError('Duplicate transcription task id')
        seen.add(task['id'])
        if not isinstance(task['language'], str) or not re.fullmatch('[a-z]{2,3}(?:-[A-Za-z0-9]{2,8})*', task['language']):
            raise ValueError('language must be a language code such as en')
        finite_number(task['duration_s'], 'duration_s', .001, 3600)
        text(task['reference'], 'reference', 8000)
        normalized = normalize(task['reference'])
        if not normalized or len(normalized.replace(' ', '')) > 2000:
            raise ValueError('Reference needs 1 to 2000 normalized characters; split long recordings')
        media = media_path(path.parent, task['media'])
        hashed_file(str(media), task['sha256'])
        if media.stat().st_size > 1024 ** 3:
            raise ValueError('Media file exceeds 1 GiB; split the recording')
    return suite


def validate(case, root, mode='transcribe'):
    if mode != 'transcribe':
        raise ValueError('Unsupported transcription mode')
    fields(case, {'suite', 'synthetic', 'identity', 'adapter', 'repeats', 'warmups', 'timeout_s', 'telemetry_interval_s',
                  'save_outputs', 'ffmpeg', 'require_gpu'}, {'suite', 'synthetic', 'identity', 'adapter', 'repeats', 'warmups', 'timeout_s'})
    if type(case['synthetic']) is not bool:
        raise ValueError('synthetic must be true or false')
    if not isinstance(case['suite'], str) or not Path(case['suite']).is_file():
        raise ValueError('suite must name an existing local corpus')
    suite = load_suite(case['suite'])
    if suite['synthetic'] != case['synthetic']:
        raise ValueError('Case synthetic must match the suite synthetic label')
    fields(case['identity'], {'harness', 'model'}, {'harness', 'model'})
    for value in case['identity'].values():
        identifier(value)
    integer(case['repeats'], 'repeats', 1, 100)
    integer(case['warmups'], 'warmups', 0, 20)
    finite_number(case['timeout_s'], 'timeout_s', .05, 7200)
    finite_number(case.get('telemetry_interval_s', 1), 'telemetry_interval_s', .25, 30)
    for key in ('save_outputs', 'require_gpu'):
        if key in case and type(case[key]) is not bool:
            raise ValueError(key + ' must be true or false')
    if 'ffmpeg' in case:
        text(case['ffmpeg'], 'ffmpeg executable', 2000)
    adapter = case['adapter']
    fields(adapter, {'kind', 'python', 'data', 'args', 'model_id', 'model_revision', 'backend_version', 'precision',
                     'device', 'model', 'endpoint', 'served_model', 'executable'},
           {'kind', 'model_id', 'model_revision', 'backend_version', 'precision', 'device'})
    if adapter['kind'] not in {'fixture', 'whisper', 'ollama', 'command'}:
        raise ValueError('Unsupported transcription adapter kind')
    if adapter['device'] not in {'cpu', 'cuda', 'external'}:
        raise ValueError('device must be cpu, cuda or external')
    if adapter['device'] == 'cuda' and case.get('require_gpu') is False:
        raise ValueError('A CUDA adapter cannot disable the GPU host requirement')
    for key in ('model_id', 'model_revision', 'backend_version', 'precision'):
        text(adapter[key], key)
    if not case['synthetic'] and not (case['identity']['model'] == adapter['model_id'] or
                                      case['identity']['model'].startswith(adapter['model_id'] + '-')):
        raise ValueError('identity.model must equal adapter.model_id or add a precision suffix')
    if 'python' in adapter:
        text(adapter['python'], 'python executable', 2000)
    args = adapter.get('args', [])
    if not isinstance(args, list) or len(args) > 32 or any(not isinstance(a, str) or '\x00' in a or len(a) > 2000 for a in args):
        raise ValueError('args must be a bounded list of literal arguments')
    if adapter['kind'] == 'fixture' and not case['synthetic']:
        raise ValueError('Fixture adapter requires a synthetic suite')
    if adapter['kind'] == 'command':
        if not isinstance(adapter.get('data'), str) or not Path(adapter['data']).is_file():
            raise ValueError('Command adapter data must name an existing Python wrapper')
    elif args or 'data' in adapter:
        raise ValueError('Only a command adapter accepts data and args')
    if adapter['kind'] == 'whisper':
        if adapter['device'] not in {'cpu', 'cuda'}:
            raise ValueError('Whisper needs an explicit cpu or cuda device')
        if adapter['precision'] not in {'float16', 'float32'} or (adapter['device'] == 'cpu' and adapter['precision'] != 'float32'):
            raise ValueError('Whisper CPU uses float32; CUDA uses float16 or float32')
        fields(adapter.get('model'), {'data', 'sha256'}, {'data', 'sha256'})
        hashed_file(adapter['model']['data'], adapter['model']['sha256'])
    elif 'model' in adapter:
        raise ValueError('model file is specific to the Whisper adapter')
    if adapter['kind'] == 'ollama':
        parts = endpoint_parts(adapter.get('endpoint', 'http://127.0.0.1:11434'))
        if parts.path not in {'', '/'}:
            raise ValueError('Ollama endpoint is the server origin, without an API path')
        served = text(adapter.get('served_model'), 'served_model')
        if not re.fullmatch('[A-Za-z0-9][A-Za-z0-9._/:-]*', served):
            raise ValueError('served_model must be a model name, not command flags or whitespace')
        text(adapter.get('executable', 'ollama'), 'Ollama executable', 2000)
    elif any(k in adapter for k in ('endpoint', 'served_model', 'executable')):
        raise ValueError('endpoint, served_model and executable are specific to Ollama')
    return None


def input_files(case, root, mode):
    suite = load_suite(case['suite'])
    directory = Path(case['suite']).parent
    files = [str(Path(case['suite']).resolve()), *(str(media_path(directory, t['media'])) for t in suite['tasks'])]
    adapter = case['adapter']
    if adapter['kind'] == 'command':
        files.append(str(Path(adapter['data']).resolve()))
    if adapter.get('model'):
        files.append(str(Path(adapter['model']['data']).resolve()))
    return sorted(set(files))
