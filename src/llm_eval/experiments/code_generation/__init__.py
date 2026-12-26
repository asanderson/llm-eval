"""Code generation on local servers, in five weight tiers of one hardware profile, with an isolated grading lane.

Modes: `fixture` replays the reference solutions through the shared content runner on any host. `generate` starts a
local server on a locked artifact whose weight bytes place it in one tier (small, medium and large inside VRAM;
xlarge offloaded to host RAM; 2xlarge read from disk while it runs), measures the suite and records where the model
was placed. `grade` runs the hidden tests of a completed attempt inside a container. Generated code never runs in the
harness process, and never on a host outside that container."""
import http.client
import json
from pathlib import Path
import subprocess

from llm_eval.adapters import endpoint_parts, ollama_load_options
from llm_eval.common import read_json, write_json
from llm_eval.core import hardware
from llm_eval.core.contracts import fields, identifier, integer
from llm_eval.experiments.content_common import _placeholder, execute_tasks, validate_settings
from . import grade as grading, placement as tiers
from .metrics import planned_tasks, report_supplement, score
from .workload import fixture_response, load_suite, messages

MANIFEST = {'id': 'code-generation', 'version': 1, 'modes': ['fixture', 'generate', 'grade'],
            'description': 'Function synthesis from a frozen task suite in five weight tiers: static checks in the run, hidden tests in an isolated container'}
GENERIC_RANKING = False
GRADE_FIELDS = {'identity', 'suite', 'output_manifest', 'synthetic', 'grade'}
PINS = ('model_revision', 'model_sha256', 'template_sha256', 'backend_version', 'quantization', 'placement_notes', 'served_model')


def validate(case, root, mode='fixture'):
    if mode not in MANIFEST['modes']:
        raise ValueError('mode must be fixture, generate or grade')
    if mode == 'grade':
        fields(case, GRADE_FIELDS, {'identity', 'suite', 'output_manifest'})
        fields(case['identity'], {'harness', 'model'}, {'harness', 'model'})
        for value in case['identity'].values():
            identifier(value)
        if case.get('synthetic', False) is not False:
            raise ValueError('grade mode runs real tests: synthetic must be false')
        if not isinstance(case['output_manifest'], str) or Path(case['output_manifest']).name != 'requests.jsonl':
            raise ValueError('output_manifest names the requests.jsonl of a completed generate or fixture attempt')
        if not isinstance(case['suite'], str) or not Path(case['suite']).is_file():
            raise ValueError('suite must name an existing file')
        grading.settings(case.get('grade', {}))
        load_suite(case['suite'])
        return
    if case.get('synthetic', False) != (mode == 'fixture'):
        raise ValueError('fixture mode requires synthetic=true; generate requires synthetic=false')
    validate_settings(case, mode, allowed_fields=('placement', 'grade', 'installation_state'),
                      required_fields=('placement',) if mode == 'generate' else ())
    suite = load_suite(case['suite'])
    if 'grade' in case:
        grading.settings(case['grade'])
        if not case.get('save_outputs', False):
            raise ValueError('a graded run needs save_outputs=true: the container tests the saved programs')
    if mode == 'fixture':
        if 'placement' in case or 'installation_state' in case:
            raise ValueError('a fixture run measures no server: it has no placement and no installation state')
        for task in suite['tasks']:
            if not score(fixture_response(task, suite['language']), task, suite['language'])['static_pass']:
                raise ValueError('Reference solutions must pass the static checks')
        return
    if not case.get('save_outputs', False):
        raise ValueError('generate mode needs save_outputs=true: grading, now or later, tests the saved programs')
    if 'installation_state' in case and (not isinstance(case['installation_state'], str) or not case['installation_state']):
        raise ValueError('installation_state must be a file path')
    tiers.check_placement(case, root)


def input_files(case, root, mode='fixture'):
    suite = load_suite(case['suite'])
    return [str(Path(case['suite']).resolve()),
            *sorted({task['_tests_path'] for task in suite['tasks']} | {task['_solution_path'] for task in suite['tasks']})]


def setup_platforms(parameters, mode):
    return [parameters['config']['platform']] if mode == 'generate' else []


def host_requirements(parameters, mode):
    """A measured run needs the GPU; grading, inside a job or later, needs Docker."""
    return {'gpu': mode == 'generate', 'docker': mode == 'grade' or 'grade' in parameters}


def _run(job, output, root, suite):
    """The shared request loop on the suite. Its rows are then written again with non-ASCII characters escaped: a saved
    reply can hold a line separator such as U+2028, which a reader with str.splitlines() takes for the end of a row."""
    language = suite['language']
    result = execute_tasks(job, output, root, suite['tasks'], benchmark=suite['id'],
                           messages=lambda task, case: messages(task, case, language),
                           score=lambda text, task: score(text, task, language),
                           fixture_response=lambda task: fixture_response(task, language))
    rows = Path(output) / 'requests.jsonl'
    grading.write_rows(rows, grading.read_rows(rows))
    return result


def _unserved(job, output, suite, placement):
    """The attempt of a job whose server did not run the suite: the planned tasks stay in the denominators."""
    case = job['parameters']
    output.mkdir(parents=True, exist_ok=True)
    planned = planned_tasks(suite)
    write_json(output / 'metadata.json', {
        'experiment_id': job['experiment_id'], 'benchmark': suite['id'], 'synthetic': False, 'identity': case['identity'],
        'config': case['config'],
        'experiment_settings': {key: case[key] for key in ('placement', 'grade', 'installation_state') if key in case},
        'distinct_tasks': len(planned), 'planned_tasks': planned, 'completed_measured_requests': 0, 'failed_requests': 0})
    (output / 'requests.jsonl').write_text('', encoding='utf-8')
    write_json(output / 'telemetry.json', [])
    return {'status': 'failed', 'reason': placement['reason'], 'requests': 0, 'failed_requests': 0, 'synthetic': False,
            'placement': placement}


def _reading(sampler):
    """Take one more sample when the sensors answer. Returns the number of samples taken so far."""
    try:
        sampler.sample()
    except (OSError, RuntimeError):
        pass
    return len(sampler.samples)


def _ollama_load(config, timeout_s):
    """Ask a managed Ollama server to load the model, and say whether it did. Ollama loads a model on its first request;
    the other harnesses load it before they report ready. Without this the load would be part of the first request."""
    parts = endpoint_parts(config['endpoint'])
    body = json.dumps({'model': config['served_model'], 'messages': [], 'stream': False,
                       'options': ollama_load_options(config)}).encode('utf-8')
    connection = http.client.HTTPConnection(parts.hostname, parts.port or 80, timeout=timeout_s)
    try:
        connection.request('POST', '/api/chat', body, {'Content-Type': 'application/json'})
        response = connection.getresponse()
        reply = json.loads(response.read(1024 * 1024))
        return response.status == 200 and isinstance(reply, dict) and reply.get('done') is True and not reply.get('error')
    except (OSError, http.client.HTTPException, ValueError):
        return False
    finally:
        connection.close()


def _grader(case):
    """The grade block, the image ID and a runner, resolved before anything expensive starts; None for an ungraded case."""
    if 'grade' not in case:
        return None
    block = grading.settings(case['grade'])
    image_ref = grading.image_id(block['image'])
    return block, image_ref, grading.docker_runner(image_ref)


def _graded(result, output, suite, grader):
    """Run the hidden tests of a finished attempt in the container and fold the outcome into its result."""
    if grader is None or not (Path(output) / 'requests.jsonl').is_file():
        return result
    summary = grading.grade_in_place(output, suite, *grader)
    result['grading'] = summary
    if summary['grader_errors']:
        result.update(status='failed', reason='grader_error')
    return result


def _generate(job, output, root):
    """A measured run: check everything that is cheap, verify the locked artifact, start the server on it, run the
    suite, record where the model was, and grade after the server has stopped."""
    from llm_eval import artifacts, launch, telemetry      # looked up at call time, so a test can replace them
    from llm_eval.experiments.hardware_fit import evidence, measured
    case = job['parameters']
    config, spec = case['config'], case['placement']
    if any(_placeholder(config[key]) for key in PINS) or _placeholder(spec['launch']['model_file']):
        raise ValueError('Replace example provenance placeholders before model evaluation')
    lock = tiers.check_placement(case, root)
    if lock is None:
        raise ValueError('placement.artifact_lock must exist at run time: lock the artifact with `python -m llm_eval lock` first')
    suite = load_suite(case['suite'])
    grader = _grader(case)      # a missing image or docker stops the job here, before the model is loaded
    state_path = Path(case.get('installation_state') or Path(root) / '.platforms' / config['os_id'] / config['platform'] / 'state.json')
    if not state_path.is_file():
        raise ValueError(f"No installation state for {config['platform']} on {config['os_id']}: run `llm-eval setup --campaign` first")
    state = read_json(state_path)
    profile = job.get('hardware_profile') or hardware.profile(config, root)
    bounds = dict(hardware.limits(config, root), reserve_mib=profile['gpu'].get('initial_reserve_gib', 0) * 1024)
    output = Path(output)
    device = evidence.device(telemetry.gpu_snapshot(), profile['gpu']['name'], spec['launch'].get('gpu', 0)) or {}
    baseline = device.get('used_mib')
    if spec['tier'] in tiers.IN_VRAM:      # as in hardware fit: no server is started for a run that cannot end inside VRAM
        refusal = ('gpu_memory_unobserved' if device.get('total_mib') is None or baseline is None else
                   'artifact_exceeds_free_vram' if evidence.exceeds_free_vram(lock['weight_bytes'], device['total_mib'],
                                                                              bounds['reserve_mib'], baseline) else None)
        if refusal:
            return _unserved(job, output, suite, tiers.refused(case, lock, bounds, device, baseline, refusal))
    artifacts.verify_artifact(spec['artifact_root'], lock, spec['tier'] not in tiers.IN_VRAM, profile['gpu']['vram_gib'])
    server = dict(config, artifact_root=spec['artifact_root'], artifact_lock=spec['artifact_lock'], launch=spec['launch'],
                  load_timeout_s=spec.get('load_timeout_s', 900))
    sampler = telemetry.Sampler()      # entered before the backend, so the model load is sampled too
    ps, result, error, started, window = {'size': None, 'size_vram': None}, None, None, False, None
    try:
        with sampler:
            with launch.managed_backend(server, state, output / 'backend'):
                started = True
                if config['platform'] == 'ollama' and not _ollama_load(config, server['load_timeout_s']):
                    error = 'ModelLoadRefused'
                else:
                    ready = _reading(sampler)      # the model is loaded: what is read from the drive from here on is the run's
                    measured_job = dict(job, parameters=dict(case, config=dict(config, backend_pid=server['backend_pid']))) \
                        if server.get('backend_pid') else job
                    result = _run(measured_job, output, root, suite)
                    if config['platform'] == 'ollama':
                        ps = evidence.served_model_memory(measured.ollama_ps(endpoint_parts(config['endpoint']).port or 80), config['served_model'])
                    window = (ready, _reading(sampler))      # the last reading while the backend still holds the model
    except (RuntimeError, TimeoutError, subprocess.SubprocessError) as exc:
        if started:
            raise
        error = type(exc).__name__      # the server exited, or did not become ready in time: a result of the tier, not a fault of the case
    log_path = output / 'backend/backend.log'
    log_text = log_path.read_text(encoding='utf-8', errors='replace') if log_path.is_file() else ''
    samples = sampler.samples
    write_json(output / 'placement/telemetry.json', samples)      # what the record is computed from, load included
    if error:      # no request was made: the server never became ready, or it refused to load the model
        fallback = 'model_load_failed' if started else 'backend_start_failed'
        return _unserved(job, output, suite, tiers.unstarted(case, lock, bounds, device, baseline, samples, log_text, error, fallback))
    if all(row.get('status') == 'error' for row in grading.read_rows(output / 'requests.jsonl')):
        # The server was ready and then answered no request: there is no run to place, whatever the counters show.
        placement = tiers.unstarted(case, lock, bounds, device, baseline, samples, log_text, None, 'no_served_requests')
    else:
        placement = tiers.record(case, lock, bounds, device, baseline, samples, log_text, ps, window)
    result['placement'] = placement
    if not placement['conforms']:
        result.update(status='failed', reason=placement['reason'])
    return _graded(result, output, suite, grader)      # after the backend stopped: grading never shares the measured window


def _grade(job, output, root):
    case = job['parameters']
    suite = load_suite(case['suite'])
    block = grading.settings(case.get('grade', {}))
    image_ref = grading.image_id(block['image'])
    return grading.grade_attempt(case, suite, output, block, image_ref, grading.docker_runner(image_ref))


def execute(job, output, root):
    validate(job['parameters'], root, job['mode'])
    if job['mode'] == 'grade':
        return _grade(job, output, root)
    if job['mode'] == 'generate':
        return _generate(job, output, root)
    case = job['parameters']
    suite = load_suite(case['suite'])
    grader = _grader(case)
    return _graded(_run(job, output, root, suite), output, suite, grader)
