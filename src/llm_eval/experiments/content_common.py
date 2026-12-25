"""Local content evaluation transport and attempt accounting, shared by task plugins.

Plugins own input validation, prompts and scoring. This runner never interprets gold
answers, fetches models, launches a server, or treats fixture execution as inference.
"""
from __future__ import annotations

from contextlib import nullcontext
from html import escape
import json
from pathlib import Path
import re
import time

from llm_eval.adapters import SAMPLING_MODES, HTTPAdapter, drafts_off, endpoint_parts, sampling_fields
from llm_eval.common import digest, finite_number, sha256_file, write_json
from llm_eval.core.contracts import fields, identifier, integer, no_credentials
from llm_eval.telemetry import Sampler, host_snapshot


CASE_FIELDS = {'identity', 'suite', 'config', 'repeats', 'warmups', 'max_output_tokens',
               'seed', 'temperature', 'synthetic', 'save_outputs', 'sampling', 'vary'}
VARIED = ('seed',)      # what a variability lane may change between the measured trials of a task
MIN_TRIALS = 4
CONFIG_REQUIRED = {'platform', 'protocol', 'endpoint', 'model_id', 'served_model',
                   'model_revision', 'model_sha256', 'template_sha256', 'backend_version',
                   'quantization', 'context_tokens', 'timeout_s', 'placement_notes'}
CONFIG_FIELDS = CONFIG_REQUIRED | {'backend_pid', 'api_key_env', 'request_options', 'speculative_decoding',
                                  'hardware_profile', 'os_id', 'hardware_attestation',
                                  'ram_budget_gib', 'gpu_budget_gib'}
CONTROLLED = {'model', 'messages', 'stream', 'options', 'seed', 'temperature', 'max_tokens',
              'max_completion_tokens', 'stream_options', 'num_ctx', 'num_predict',
              'prompt', 'system', 'tools', 'tool_choice', 'functions', 'function_call'}
MEASUREMENTS = ('elapsed_s', 'first_output_s', 'first_visible_s', 'prompt_tokens',
                'completion_tokens', 'output_tokens_per_wall_second', 'backend_decode_tps',
                'backend_prefill_tps', 'backend_load_s', 'reasoning_chars', 'finish_reason')


def _placeholder(value):
    return (isinstance(value, str) and
            (value.upper().startswith(('REPLACE', 'TODO', 'YOUR_')) or
             value.lower() in {'latest', 'main', 'unknown', 'unavailable', 'unpinned'}))


def validate_settings(case, mode, *, allowed_fields=(), required_fields=()):
    """Validate an offline-plan-safe case; unresolved example pins are rejected at run time."""
    fields(case, CASE_FIELDS | set(allowed_fields), {'identity', 'suite'} | set(required_fields))
    fields(case['identity'], {'harness', 'model'}, {'harness', 'model'})
    for value in case['identity'].values():
        identifier(value)
    if not isinstance(case['suite'], str) or not Path(case['suite']).is_file():
        raise ValueError('suite must name an existing file')
    for name in ('synthetic', 'save_outputs'):
        if type(case.get(name, False)) is not bool:
            raise ValueError(name + ' must be a boolean')
    integer(case.get('repeats', 3), 'repeats', 1, 1000)
    integer(case.get('warmups', 1), 'warmups', 0, 100)
    integer(case.get('max_output_tokens', 512), 'max_output_tokens', 1, 131072)
    integer(case.get('seed', 0), 'seed', 0, 2 ** 31 - 1)
    finite_number(case.get('temperature', 0), 'temperature', 0, 2)
    sampling = case.get('sampling', 'engine')
    if sampling not in SAMPLING_MODES:
        raise ValueError('sampling must be one of: ' + ', '.join(SAMPLING_MODES))
    if case.get('synthetic', False):      # a fixture sends nothing, but the mode's temperature rule still holds
        sampling_fields(sampling, None, case.get('temperature', 0))
    if 'vary' in case:      # a variability lane: the measured trials of a task differ in one declared thing
        if case['vary'] not in VARIED:
            raise ValueError('vary must be one of: ' + ', '.join(VARIED))
        if case.get('repeats', 3) < MIN_TRIALS:
            raise ValueError(f'A variability lane needs at least {MIN_TRIALS} measured trials (repeats)')
        if case.get('temperature', 0) <= 0:
            raise ValueError('vary seed needs a temperature above 0: at temperature 0 a seed changes nothing')
        integer(case.get('seed', 0) + case.get('repeats', 3) - 1, 'the seed of the last trial', 0, 2 ** 31 - 1)
    config = case.get('config')
    if config is None:
        if not case.get('synthetic', False):
            raise ValueError('config is required for local model evaluation')
        return
    fields(config, CONFIG_FIELDS, CONFIG_REQUIRED)
    no_credentials(config)
    for key in CONFIG_REQUIRED - {'context_tokens', 'timeout_s'}:
        if not isinstance(config[key], str) or not config[key].strip():
            raise ValueError('config.' + key + ' must be a nonempty string')
    if config['protocol'] not in {'ollama', 'openai'}:
        raise ValueError('protocol must be ollama or openai')
    endpoint_parts(config['endpoint'])
    if not case.get('synthetic', False) and case['identity']['harness'] != config['platform']:
        raise ValueError('identity.harness must match config.platform')
    identifier(config['model_id'])
    label = case['identity']['model']
    if not case.get('synthetic', False) and label != config['model_id'] and not label.startswith(config['model_id'] + '-'):
        raise ValueError('identity.model must match config.model_id, optionally with a quantization suffix')
    integer(config['context_tokens'], 'context_tokens', 128, 2 ** 24)
    if case.get('max_output_tokens', 512) >= config['context_tokens']:
        raise ValueError('max_output_tokens must leave room for input in context_tokens')
    finite_number(config['timeout_s'], 'timeout_s', 1, 86400)
    for key in ('model_sha256', 'template_sha256'):
        if not _placeholder(config[key]) and not re.fullmatch('[0-9a-fA-F]{64}', config[key]):
            raise ValueError(key + ' must be a SHA256 or an explicit REPLACE placeholder')
    if 'backend_pid' in config:
        integer(config['backend_pid'], 'backend_pid', 1, 2 ** 32)
    if 'api_key_env' in config and (not isinstance(config['api_key_env'], str) or
                                  not re.fullmatch('[A-Za-z_][A-Za-z0-9_]*', config['api_key_env'])):
        raise ValueError('api_key_env must name an environment variable')
    for key in ('ram_budget_gib', 'gpu_budget_gib'):
        if key in config:
            finite_number(config[key], key, 0)
    drafts_off(config)      # refuses a setting that only reads like `disabled`
    extra = config.get('request_options', {})
    if not isinstance(extra, dict) or CONTROLLED.intersection(extra):
        raise ValueError('request_options cannot override benchmark-controlled fields')
    try:
        json.dumps(extra, allow_nan=False)
    except (TypeError, ValueError) as exc:
        raise ValueError('request_options must contain finite JSON values') from exc
    if not case.get('synthetic', False):      # another platform, temperature above 0 or a greedy field in request_options: refused
        sampling_fields(sampling, config['platform'], case.get('temperature', 0), extra)


def sample_rows(rows, count, seed):
    """COUNT of the suite ROWS, in their order. The hash of SEED and a row's id decides, so that the choice is the same on every
    system and Python version, and does not depend on the order of the source."""
    if not 1 <= count <= len(rows):
        raise ValueError(f'A sample needs 1 to {len(rows)} items, not {count}')
    keep = {row['id'] for row in sorted(rows, key=lambda row: digest(f"{seed}:{row['id']}".encode('utf-8')))[:count]}
    return [row for row in rows if row['id'] in keep]


def suite_lines(report):
    """Markdown lines that name each test set in REPORT, rows with a `suite` record (id, license, origin). License and origin
    are the operator's words: they stay on one line and make no heading, tag or link."""
    def plain(value):
        return escape(' '.join(str(value).split()), quote=False).replace('[', '\\[').replace(']', '\\]')
    sources = sorted({tuple(row['suite'][key] for key in ('id', 'license', 'origin')) for row in report if row.get('suite')})
    return [line for name, license_text, origin in sources
            for line in ('', f'Test set `{name}`, license {plain(license_text)}: {plain(origin)}')]


def truncated(row):
    """True for an invalid reply that the server cut for length (finish reason `length`), as when it reaches the output cap.
    The reply ended before it met its output contract; whether a higher cap would have given a valid answer is not known."""
    return row.get('status') == 'invalid' and row.get('finish_reason') == 'length'


def trial_outcomes(rows):
    """How the tasks of a variability lane ended over their measured trials, or None when no row belongs to a lane. A task
    passes a trial when the request succeeded and its quality check passed. A task with fewer trials than the others is
    incomplete and cannot pass every trial. Repetitions outside a lane are replicates of one answer and are not counted."""
    trials = {}
    for row in rows:
        if not row.get('warmup') and 'trial_seed' in row:
            trials.setdefault(row['task_id'], []).append(row.get('status') == 'ok' and row.get('quality_pass') is True)
    if not trials:
        return None
    most = max(map(len, trials.values()))
    return {'varied': 'seed', 'trials_per_task': most, 'tasks': len(trials),
            'pass_every_trial': sum(len(passed) == most and all(passed) for passed in trials.values()),
            'pass_any_trial': sum(any(passed) for passed in trials.values()),
            'mixed_tasks': sum(any(passed) and not all(passed) for passed in trials.values()),
            'incomplete_tasks': sum(len(passed) < most for passed in trials.values())}


def execute_tasks(job, output, root, tasks, *, benchmark, messages, score, fixture_response, suite_record=None):
    """Write every attempt, including failures, plus a pre-request task denominator.

    score(None, task) supplies empty-result metrics for failed or absent tasks. A
    scorer may return status='invalid'; that status fails the execution attempt.
    Incorrect but well-formed answers are completed requests with failed quality.
    `suite_record` (id, origin and license of the suite) goes into the metadata beside the suite's hash, because a
    report drops the suite's path. It is no part of the measurement fingerprint, which the hash already covers.
    """
    case = job['parameters']
    # Plugin validation checks its additional fields before entering this runner.
    validate_settings(case, job.get('mode'), allowed_fields=set(case) - CASE_FIELDS)
    synthetic = case.get('synthetic', False)
    config = case.get('config', {})
    if not synthetic and any(_placeholder(config[key]) for key in
                             ('model_revision', 'model_sha256', 'template_sha256',
                              'backend_version', 'quantization', 'placement_notes', 'served_model')):
        raise ValueError('Replace example provenance placeholders before model evaluation')
    if not tasks or len({task['id'] for task in tasks}) != len(tasks):
        raise ValueError('tasks must be nonempty with unique IDs')
    repeats, warmups = case.get('repeats', 3), case.get('warmups', 1)
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    planned = [{'task_id': task['id'], 'category': task['category'], **score(None, task)} for task in tasks]
    suite_hash = sha256_file(case['suite'])
    measurement = {key: case.get(key, default) for key, default in
                   (('repeats', 3), ('warmups', 1), ('max_output_tokens', 512),
                    ('seed', 0), ('temperature', 0), ('synthetic', False))}
    if case.get('sampling', 'engine') != 'engine':      # absent for `engine`: earlier fingerprints stay as they were
        measurement['sampling'] = case['sampling']
    if 'vary' in case:      # absent outside a variability lane, for the same reason
        measurement['vary'] = case['vary']
    experiment_settings = {key: value for key, value in case.items() if key not in CASE_FIELDS}
    fingerprint = digest({'config': config, 'measurement': measurement, 'suite_sha256': suite_hash,
                          'experiment_settings': experiment_settings})
    metadata = {'experiment_id': job['experiment_id'], 'benchmark': benchmark, 'synthetic': synthetic,
                'identity': case['identity'], 'config': config, 'measurement': measurement,
                'experiment_settings': experiment_settings,
                **({'suite': suite_record} if suite_record else {}),
                'suite_sha256': suite_hash, 'measurement_sha256': fingerprint,
                'distinct_tasks': len(tasks), 'measured_requests': len(tasks) * repeats,
                'planned_tasks': planned, 'completed_measured_requests': 0, 'failed_requests': 0,
                'host': None if synthetic else host_snapshot(), 'telemetry': None,
                'provenance_kind': 'user-declared; model/server identity is not independently attested'}
    write_json(output / 'metadata.json', metadata)
    sampling = {} if synthetic else sampling_fields(measurement.get('sampling', 'engine'), config['platform'], measurement['temperature'])
    adapter = None if synthetic else HTTPAdapter(dict(config, refuse_tool_calls=True, **({'sampling': sampling} if sampling else {})))
    sampler = None if synthetic else Sampler(config.get('backend_pid'))
    failed = completed = 0
    with (sampler if sampler else nullcontext()), (output / 'requests.jsonl').open('w', encoding='utf-8') as handle:
        for task, empty in zip(tasks, planned):
            for index in range(warmups + repeats):
                warmup = index < warmups
                row = {**empty, 'benchmark': benchmark, 'synthetic': synthetic,
                       'warmup': warmup, 'repetition': index if warmup else index - warmups,
                       'status': 'ok', 'quality_check_applicable': True,
                       'suite_sha256': suite_hash, 'measurement_sha256': fingerprint,
                       **{key: None for key in MEASUREMENTS},
                       'token_count_source': 'not_measured' if synthetic else 'unavailable'}
                # In a variability lane measured trial r runs with seed + r; a warmup runs with the seed itself.
                seed = measurement['seed'] + (0 if warmup or 'vary' not in measurement else index - warmups)
                if 'vary' in measurement:
                    row['trial_seed'] = seed
                start = time.perf_counter()
                try:
                    prompt = messages(task, case)
                    row['prompt_sha256'] = digest(prompt)
                    if synthetic:
                        text = fixture_response(task)
                    else:
                        result = adapter.generate(prompt, measurement['max_output_tokens'], seed, measurement['temperature'])
                        text = result['text']
                        row.update({key: result.get(key) for key in (*MEASUREMENTS, 'token_count_source')})
                    if not isinstance(text, str):
                        raise ValueError('Expected a textual model response')
                    row['output_sha256'] = digest(text.encode('utf-8'))
                    row.update(score(text, task))
                    if not synthetic:
                        prompt_count, completion_count = row.get('prompt_tokens'), row.get('completion_tokens')
                        if prompt_count is not None and prompt_count + (completion_count or 0) > config['context_tokens']:
                            row.update(status='invalid', error_type='ContextBudgetExceeded', quality_pass=False)
                        elif completion_count is not None and completion_count > measurement['max_output_tokens']:
                            row.update(status='invalid', error_type='OutputBudgetExceeded', quality_pass=False)
                    if case.get('save_outputs', False):
                        row['output'] = text
                except Exception as exc:
                    row.update(status='error', error_type=type(exc).__name__, quality_pass=False)
                    if not synthetic:
                        row['elapsed_s'] = time.perf_counter() - start
                failed += row['status'] != 'ok'
                completed += not warmup
                handle.write(json.dumps(row, ensure_ascii=False, allow_nan=False) + '\n')
                handle.flush()
    telemetry = sampler.summary() if sampler else None
    # The generic exporter consumes this file as a list of individual samples.
    write_json(output / 'telemetry.json', sampler.samples if sampler else [])
    metadata.update(completed_measured_requests=completed, failed_requests=failed, telemetry=telemetry)
    write_json(output / 'metadata.json', metadata)
    return {'status': 'failed' if failed else 'succeeded', 'requests': len(tasks) * (warmups + repeats),
            'failed_requests': failed, 'synthetic': synthetic}
