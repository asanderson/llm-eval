"""Case settings of an embedding retrieval job. Plans validate offline; unresolved pins are refused at run time."""
from __future__ import annotations

import json
from pathlib import Path
import re

from llm_eval.adapters import MAX_RESPONSE_BYTES, endpoint_parts
from llm_eval.common import finite_number
from llm_eval.core.contracts import fields, identifier, integer, no_credentials
from .vectors import FIXTURE_DIMENSIONS
from .workload import MAX_TEXT_CHARS

CASE_FIELDS = {'identity', 'suite', 'config', 'embedding', 'repeats', 'warmups', 'synthetic', 'require_gpu', 'published'}
CONFIG_REQUIRED = {'platform', 'protocol', 'endpoint', 'model_id', 'served_model', 'model_revision', 'model_sha256',
                   'backend_version', 'quantization', 'context_tokens', 'timeout_s', 'placement_notes'}
CONFIG_FIELDS = CONFIG_REQUIRED | {'backend_pid', 'api_key_env', 'request_options', 'hardware_profile', 'os_id',
                                  'hardware_attestation', 'ram_budget_gib', 'gpu_budget_gib'}
EMBEDDING_FIELDS = {'dimensions', 'output_dimensions', 'query_prefix', 'document_prefix', 'batch_size', 'max_input_chars'}
# Request fields the benchmark sets itself; request_options may not replace them.
CONTROLLED = {'model', 'input', 'encoding_format', 'truncate', 'dimensions', 'prompt', 'stream'}
OLLAMA_CONTROLLED = {'num_ctx', 'num_batch'}      # both follow config.context_tokens
PINS = ('model_revision', 'model_sha256', 'backend_version', 'quantization', 'placement_notes', 'served_model')
PROTOCOLS = ('ollama', 'openai')
REPLY_BYTES_PER_VALUE = 26        # a JSON float with sign, 17 digits, exponent and separator


def placeholder(value):
    return (isinstance(value, str) and
            (value.upper().startswith(('REPLACE', 'TODO', 'YOUR_')) or
             value.lower() in {'latest', 'main', 'unknown', 'unavailable', 'unpinned'}))


def embedding_settings(case):
    """The embedding settings of a validated case with every default filled in."""
    given = case.get('embedding', {})
    return {'dimensions': given.get('dimensions', FIXTURE_DIMENSIONS), 'output_dimensions': given.get('output_dimensions'),
            'query_prefix': given.get('query_prefix', ''), 'document_prefix': given.get('document_prefix', ''),
            'batch_size': given.get('batch_size', 16), 'max_input_chars': given.get('max_input_chars')}


def validate_settings(case):
    fields(case, CASE_FIELDS, {'identity', 'suite'})
    fields(case['identity'], {'harness', 'model'}, {'harness', 'model'})
    for value in case['identity'].values():
        identifier(value)
    if not isinstance(case['suite'], str) or not Path(case['suite']).is_file():
        raise ValueError('suite must name an existing file')
    for name in ('synthetic', 'require_gpu'):
        if type(case.get(name, False)) is not bool:
            raise ValueError(name + ' must be a boolean')
    synthetic = case.get('synthetic', False)
    integer(case.get('repeats', 3), 'repeats', 1, 100)
    integer(case.get('warmups', 1), 'warmups', 0, 10)
    embedding = fields(case.get('embedding', {}), EMBEDDING_FIELDS,
                       () if synthetic else {'dimensions', 'query_prefix', 'document_prefix'})
    settings = embedding_settings(case)
    integer(settings['dimensions'], 'embedding.dimensions', 1, 8192)
    if 'output_dimensions' in embedding:
        integer(embedding['output_dimensions'], 'embedding.output_dimensions', 1, settings['dimensions'])
    integer(settings['batch_size'], 'embedding.batch_size', 1, 256)
    if settings['batch_size'] * settings['dimensions'] * REPLY_BYTES_PER_VALUE > MAX_RESPONSE_BYTES:
        raise ValueError('embedding.batch_size times embedding.dimensions can exceed the 16 MiB reply limit; lower batch_size')
    for key in ('query_prefix', 'document_prefix'):
        if not isinstance(settings[key], str) or len(settings[key]) > 2000:
            raise ValueError('embedding.' + key + ' must be a string of at most 2000 characters')
    if 'max_input_chars' in embedding:
        integer(embedding['max_input_chars'], 'embedding.max_input_chars', 1, MAX_TEXT_CHARS)
    if 'published' in case:
        published = fields(case['published'], {'ndcg_at_10', 'citation'}, {'ndcg_at_10', 'citation'})
        finite_number(published['ndcg_at_10'], 'published.ndcg_at_10', 0, 1)
        if not isinstance(published['citation'], str) or not 0 < len(published['citation'].strip()) <= 500:
            raise ValueError('published.citation must say where the score comes from')
    config = case.get('config')
    if config is None:
        if not synthetic:
            raise ValueError('config is required for local model evaluation')
        return
    fields(config, CONFIG_FIELDS, CONFIG_REQUIRED)
    no_credentials(config)
    for key in CONFIG_REQUIRED - {'context_tokens', 'timeout_s'}:
        if not isinstance(config[key], str) or not config[key].strip():
            raise ValueError('config.' + key + ' must be a nonempty string')
    if config['protocol'] not in PROTOCOLS:
        raise ValueError('protocol must be ollama or openai')
    endpoint_parts(config['endpoint'])
    identifier(config['model_id'])
    label = case['identity']['model']
    if not synthetic:
        if case['identity']['harness'] != config['platform']:
            raise ValueError('identity.harness must match config.platform')
        if label != config['model_id'] and not label.startswith(config['model_id'] + '-'):
            raise ValueError('identity.model must match config.model_id, optionally with a suffix')
    integer(config['context_tokens'], 'context_tokens', 128, 2 ** 24)
    finite_number(config['timeout_s'], 'timeout_s', 1, 86400)
    if not placeholder(config['model_sha256']) and not re.fullmatch('[0-9a-fA-F]{64}', config['model_sha256']):
        raise ValueError('model_sha256 must be a SHA256 or an explicit REPLACE placeholder')
    if 'backend_pid' in config:
        integer(config['backend_pid'], 'backend_pid', 1, 2 ** 32)
    if 'api_key_env' in config and (not isinstance(config['api_key_env'], str) or
                                  not re.fullmatch('[A-Za-z_][A-Za-z0-9_]*', config['api_key_env'])):
        raise ValueError('api_key_env must name an environment variable')
    for key in ('ram_budget_gib', 'gpu_budget_gib'):
        if key in config:
            finite_number(config[key], key, 0)
    extra = config.get('request_options', {})
    if not isinstance(extra, dict) or CONTROLLED.intersection(extra):
        raise ValueError('request_options cannot override benchmark-controlled fields')
    if 'options' in extra and (config['protocol'] != 'ollama' or not isinstance(extra['options'], dict) or
                               OLLAMA_CONTROLLED.intersection(extra['options'])):
        raise ValueError('request_options.options is for the ollama protocol and cannot set num_ctx or num_batch')
    try:
        json.dumps(extra, allow_nan=False)
    except (TypeError, ValueError) as exc:
        raise ValueError('request_options must contain finite JSON values') from exc
