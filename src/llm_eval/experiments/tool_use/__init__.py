"""Tool use: scripted tasks on simulated tools, scored on state, answer and side effects.

`fixture` replays scripted model turns. `evaluate` and `conformance` start the
locked model on a managed server, as code generation does, and record where the
model was. Nothing a model returns is executed.
"""
import http.client
import json
import os
import subprocess
from pathlib import Path

from llm_eval.adapters import endpoint_parts, ollama_load_options, sampling_fields
from llm_eval.common import read_json, write_json
from llm_eval.core import hardware
from llm_eval.core.contracts import integer
from llm_eval.experiments.code_generation import placement as tiers
from llm_eval.experiments.content_common import _placeholder, validate_settings

from . import client as chat
from . import lanes, loop, runtime, scoring, workload
from .metrics import report_supplement

MANIFEST = {'id': 'tool-use', 'version': 1, 'modes': ['fixture', 'evaluate', 'conformance'],
            'description': 'Tool calling on simulated tools: task success on the final state and answer, '
                           'with server protocol checks reported apart'}
GENERIC_RANKING = False
PINS = ('model_revision', 'model_sha256', 'template_sha256', 'backend_version', 'quantization',
        'placement_notes', 'served_model')
# Ollama reads these from its environment and changes the rendered prompt or the context without saying so.
OLLAMA_OVERRIDES = ('OLLAMA_GO_TEMPLATE', 'OLLAMA_CONTEXT_LENGTH')


def validate(case, root, mode='fixture'):
    if mode not in MANIFEST['modes']:
        raise ValueError('mode must be fixture, evaluate or conformance')
    if case.get('synthetic', False) != (mode == 'fixture'):
        raise ValueError('fixture mode requires synthetic=true; evaluate and conformance require synthetic=false')
    validate_settings(case, mode, allowed_fields=('placement', 'installation_state', 'trial_timeout_s'),
                      required_fields=() if mode == 'fixture' else ('placement',))
    if 'trial_timeout_s' in case:
        integer(case['trial_timeout_s'], 'trial_timeout_s', 1, 86400)
    suite, gold = workload.load(case['suite'])
    if mode == 'fixture':
        if 'placement' in case or 'installation_state' in case:
            raise ValueError('a fixture run measures no server: it has no placement and no installation state')
        for task in suite['tasks']:
            expected = gold[task['id']]
            trial = loop.run_trial(task, expected, loop.ReplayClient(expected['turns']),
                                   system_prompt=suite['system_prompt'], max_tokens=256, seed=0, temperature=0,
                                   context_tokens=10 ** 9, trial_timeout_s=600)
            if not scoring.score(task, expected, trial)['passed']:
                raise ValueError(f"the reference trajectory of {task['id']} does not pass the scorer")
        return
    refused = chat.refused_options(case['config'].get('request_options'))
    if refused:
        raise ValueError(f'request_options cannot override benchmark-controlled fields: {refused}')
    if 'installation_state' in case and (not isinstance(case['installation_state'], str)
                                         or not case['installation_state']):
        raise ValueError('installation_state must be a file path')
    lanes.check_placement(case, root)


def input_files(case, root, mode='fixture'):
    return [str(Path(case['suite']).resolve()), str(workload.gold_path(case['suite']).resolve())]


def setup_platforms(parameters, mode):
    return [] if mode == 'fixture' else [parameters['config']['platform']]


def host_requirements(parameters, mode):
    return {'gpu': mode != 'fixture', 'docker': False}


def _client(case):
    config = case['config']
    sampling = sampling_fields(case.get('sampling', 'engine'), config['platform'], case.get('temperature', 0))
    return chat.ChatClient(dict(config, **({'sampling': sampling} if sampling else {})))


def _talk(job, output, root):
    """What the job asks of the server that is now running."""
    attempt = runtime.run_suite if job['mode'] == 'evaluate' else runtime.run_conformance
    return attempt(job, output, root, client=_client(job['parameters']))


def _reading(sampler):
    """Take one more sample when the sensors answer. Returns the number of samples taken so far."""
    try:
        sampler.sample()
    except (OSError, RuntimeError):
        pass
    return len(sampler.samples)


def _ollama_load(config, timeout_s):
    """Ollama loads a model on its first request; load it before the measured window."""
    parts = endpoint_parts(config['endpoint'])
    body = json.dumps({'model': config['served_model'], 'messages': [], 'stream': False,
                       'options': ollama_load_options(config)}).encode('utf-8')
    connection = http.client.HTTPConnection(parts.hostname, parts.port or 80, timeout=timeout_s)
    try:
        connection.request('POST', '/api/chat', body, {'Content-Type': 'application/json'})
        response = connection.getresponse()
        reply = json.loads(response.read(1024 * 1024))
        return response.status == 200 and isinstance(reply, dict) and reply.get('done') is True \
            and not reply.get('error')
    except (OSError, http.client.HTTPException, ValueError):
        return False
    finally:
        connection.close()


def _rows(output):
    path = Path(output) / 'requests.jsonl'
    return [json.loads(line) for line in path.read_text(encoding='utf-8').splitlines()] if path.is_file() else []


def _managed(job, output, root):
    """Check what is cheap, verify the locked artifact, start the server on it, run, record the placement."""
    from llm_eval import artifacts, launch, telemetry      # looked up at call time, so a test can replace them
    from llm_eval.experiments.hardware_fit import evidence, measured
    case = job['parameters']
    config, spec = case['config'], case['placement']
    if any(_placeholder(config[key]) for key in PINS) or _placeholder(spec['launch']['model_file']):
        raise ValueError('Replace example provenance placeholders before model evaluation')
    if config['platform'] == 'ollama':
        for name in OLLAMA_OVERRIDES:
            if os.environ.get(name):
                raise ValueError(f'unset {name}: it changes how Ollama renders or sizes the prompt')
    lock = lanes.check_placement(case, root)
    if lock is None:
        raise ValueError('placement.artifact_lock must exist at run time: lock the artifact with '
                         '`python -m llm_eval lock` first')
    suite, _ = workload.load(case['suite'])
    state_path = Path(case.get('installation_state')
                      or Path(root) / '.platforms' / config['os_id'] / config['platform'] / 'state.json')
    if not state_path.is_file():
        raise ValueError(f"No installation state for {config['platform']} on {config['os_id']}: "
                         'run `llm-eval setup --campaign` first')
    state = read_json(state_path)
    profile = job.get('hardware_profile') or hardware.profile(config, root)
    bounds = dict(hardware.limits(config, root), reserve_mib=profile['gpu'].get('initial_reserve_gib', 0) * 1024)
    output = Path(output)
    device = evidence.device(telemetry.gpu_snapshot(), profile['gpu']['name'], spec['launch'].get('gpu', 0)) or {}
    baseline = device.get('used_mib')
    if spec['tier'] in tiers.IN_VRAM:      # no server is started for a run that cannot end inside VRAM
        refusal = ('gpu_memory_unobserved' if device.get('total_mib') is None or baseline is None else
                   'artifact_exceeds_free_vram' if evidence.exceeds_free_vram(
                       lock['weight_bytes'], device['total_mib'], bounds['reserve_mib'], baseline) else None)
        if refusal:
            return runtime.unserved(job, output, suite,
                                    tiers.refused(case, lock, bounds, device, baseline, refusal))
    artifacts.verify_artifact(spec['artifact_root'], lock, spec['tier'] not in tiers.IN_VRAM,
                              profile['gpu']['vram_gib'])
    server = dict(config, artifact_root=spec['artifact_root'], artifact_lock=spec['artifact_lock'],
                  launch=spec['launch'], load_timeout_s=spec.get('load_timeout_s', 900))
    sampler = telemetry.Sampler()      # entered before the backend, so the model load is sampled too
    ps, result, error, started, window = {'size': None, 'size_vram': None}, None, None, False, None
    try:
        with sampler:
            with launch.managed_backend(server, state, output / 'backend'):
                started = True
                if config['platform'] == 'ollama' and not _ollama_load(config, server['load_timeout_s']):
                    error = 'ModelLoadRefused'
                else:
                    ready = _reading(sampler)
                    running = dict(job, parameters=dict(case, config=dict(config, backend_pid=server['backend_pid']))) \
                        if server.get('backend_pid') else job
                    result = _talk(running, output, root)
                    if config['platform'] == 'ollama':
                        ps = evidence.served_model_memory(
                            measured.ollama_ps(endpoint_parts(config['endpoint']).port or 80),
                            config['served_model'])
                    window = (ready, _reading(sampler))
    except (RuntimeError, TimeoutError, subprocess.SubprocessError) as exc:
        if started:
            raise
        error = type(exc).__name__      # the server exited or never became ready: a result, not a fault of the case
    log_path = output / 'backend/backend.log'
    log_text = log_path.read_text(encoding='utf-8', errors='replace') if log_path.is_file() else ''
    samples = sampler.samples
    write_json(output / 'placement/telemetry.json', samples)
    if error:
        fallback = 'model_load_failed' if started else 'backend_start_failed'
        return runtime.unserved(job, output, suite, tiers.unstarted(case, lock, bounds, device, baseline,
                                                                    samples, log_text, error, fallback))
    rows = _rows(output)
    if rows and all(row.get('status') == 'error' for row in rows):
        placement = tiers.unstarted(case, lock, bounds, device, baseline, samples, log_text, None,
                                    'no_served_requests')
    else:
        placement = tiers.record(case, lock, bounds, device, baseline, samples, log_text, ps, window)
    result['placement'] = placement
    if not placement['conforms']:
        result['status'] = 'failed'
        result.setdefault('reason', placement['reason'])
    return result


def execute(job, output, root):
    validate(job['parameters'], root, job['mode'])
    if job['mode'] == 'fixture':
        return runtime.run_suite(job, output, root)
    return _managed(job, output, root)
