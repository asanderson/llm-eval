"""The isolated grading lane: hidden tests run against saved generations inside a locked-down container.

Nothing here executes generated code in the harness process. Each program runs in its own container without network,
with a read-only root, no capabilities, one CPU and small memory and process limits; it sees only its own file and its
tests, both mounted read-only. The harness reads back at most a fixed number of bytes and accepts one JSON line of
counts whose every field has the expected form."""
import csv
import io
import json
import math
import os
from pathlib import Path
import re
import subprocess
import tempfile
import threading
import uuid

from llm_eval.common import digest, read_json, sha256_file, write_json
from llm_eval.core.contracts import fields, integer
from . import placement as tiers
from .checks import extract_code
from .metrics import planned_tasks
from .workload import LANGUAGES

IMAGE = 'llm-eval-code-grader'
LIMITS = ('--network', 'none', '--read-only', '--cap-drop', 'ALL', '--security-opt', 'no-new-privileges',
          '--pids-limit', '64', '--memory', '1g', '--memory-swap', '1g', '--cpus', '1', '--log-driver', 'none',
          '--tmpfs=/tmp:rw,nosuid,nodev,noexec,size=16m')
GRADER_USER = '10001:10001'      # the image's unprivileged user, used when the harness itself runs as root
OUTPUT_LIMIT = 2 ** 20           # bytes of container output the harness reads; the result line is a few hundred
KILLED = 137                     # the exit status of a container whose process was killed, as it is at the memory limit
STARTED = '{"started": true}'    # the line the container's script writes before it loads the program
RESULT_KEYS = {'total', 'passed', 'failures', 'load_error'}
NAME = r'[A-Za-z_][A-Za-z0-9_]{0,63}'
FAILURE = re.compile('wrong_result|no_exception|timeout|exception:' + NAME)
STATUSES = ('passed', 'failed', 'load_error', 'timeout', 'crashed', 'not_run', 'grader_error')


def settings(value):
    """The `grade` block of a case: the image to run and the time limit of one call of a program."""
    block = fields(value, {'image', 'timeout_s'})
    image = block.get('image', IMAGE)
    if not isinstance(image, str) or not image.strip() or any(c.isspace() for c in image) or image.startswith('-'):
        raise ValueError('grade.image must be a docker image reference')
    return {'image': image, 'timeout_s': integer(block.get('timeout_s', 10), 'grade.timeout_s', 1, 600)}


def image_id(image, invoke=subprocess.run):
    """The immutable ID of the local grading image. A tag can move; the ID that ran is what an attempt records."""
    try:
        done = invoke(['docker', 'image', 'inspect', '--format', '{{.Id}}', image], capture_output=True, text=True, check=False, timeout=60)
    except (OSError, subprocess.SubprocessError) as exc:
        raise ValueError('docker is not available for the grading lane: ' + type(exc).__name__) from exc
    found = done.stdout.strip() if done.returncode == 0 else ''
    if not re.fullmatch(r'sha256:[0-9a-f]{64}', found):
        raise ValueError('Cannot resolve the grading image ' + image + ': build it from containers/code-generation and check that Docker is running')
    return found


def mount(source, target):
    """A read-only bind mount as the value of docker's --mount, which is one CSV record: a path with a comma is quoted."""
    record = io.StringIO()
    csv.writer(record, lineterminator='').writerow(['type=bind', f'source={Path(source).resolve()}', f'target={target}', 'readonly'])
    return record.getvalue()


def run_capped(argv, timeout, limit=OUTPUT_LIMIT):
    """Run a command and return (exit status, at most `limit` bytes of its output as text). Reading stops at the limit,
    so a process that keeps writing blocks on its pipe until the time limit ends it. Its error stream is discarded."""
    process = subprocess.Popen(argv, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    chunks = []

    def read():
        size = 0
        while size < limit:
            chunk = process.stdout.read1(min(65536, limit - size))
            if not chunk:
                break
            chunks.append(chunk)
            size += len(chunk)
    reader = threading.Thread(target=read, daemon=True)
    reader.start()
    try:
        status = process.wait(timeout=timeout)
    except BaseException:
        process.kill()
        process.wait()
        raise
    finally:
        reader.join(timeout=5)
        process.stdout.close()
    return status, b''.join(chunks).decode('utf-8', errors='replace')


def lifetime_s(per_call_timeout_s, calls):
    """The seconds one container may live: every call and the load at their limit, and a minute to start."""
    return per_call_timeout_s * (calls + 1) + 60


def started(text):
    """Whether the container's script wrote its start line. From then on only the program can end the script without
    a result, so a container that started and returned none failed through its program, not through the lane."""
    return next((line.strip() for line in text.split('\n') if line.strip()), '') == STARTED


def parse_result(text, calls):
    """The counts of the container's last line, or None unless the line is exactly the object the script writes for
    this number of calls. Failure kinds and error names are checked too: they come from inside the container, a
    program can choose the name of an exception class, and they are written into rows that reports publish."""
    lines = [line for line in text.split('\n') if line.strip()]
    try:
        data = json.loads(lines[-1]) if lines else None
    except (ValueError, RecursionError):
        return None
    if not isinstance(data, dict) or set(data) != RESULT_KEYS:
        return None
    total, passed, failures, error = data['total'], data['passed'], data['failures'], data['load_error']
    if type(total) is not int or total != calls or type(passed) is not int or not 0 <= passed <= calls or not isinstance(failures, list):
        return None
    if error is not None and (not isinstance(error, str) or not re.fullmatch(NAME, error) or passed or failures):
        return None
    if error is None and len(failures) != calls - passed:
        return None
    seen = set()
    for failure in failures:
        if (not isinstance(failure, dict) or set(failure) != {'index', 'kind'} or type(failure['index']) is not int
                or not 0 <= failure['index'] < calls or failure['index'] in seen or not isinstance(failure['kind'], str)
                or not FAILURE.fullmatch(failure['kind'])):
            return None
        seen.add(failure['index'])
    return data


def docker_runner(image_ref, invoke=run_capped, cleanup=subprocess.run):
    """A runner that grades one program in a fresh container. Each call of the program has its own time limit inside
    the container; the whole container has a wall-clock limit, after which it is removed and the program counts as hung.
    The kernel enforces the same number of seconds as processor time, so a busy program ends even when the harness is
    gone. A container that was killed, or whose script started the program and then returned no result, counts against
    the program; a container that never started the program does not: that is a fault of the lane.
    The container is removed by name whenever the run does not end by itself, also when the job is interrupted."""
    uid = os.getuid() if hasattr(os, 'getuid') else None
    user = f'{uid}:{os.getgid()}' if uid else GRADER_USER      # never root inside the container

    def run(solution_path, tests_path, entry_point, per_call_timeout_s, calls):
        name = 'llm-eval-grade-' + uuid.uuid4().hex
        budget = lifetime_s(per_call_timeout_s, calls)
        argv = ['docker', 'run', '--rm', '--name', name, *LIMITS, '--ulimit', f'cpu={budget}:{budget}', '--user', user,
                '--mount', mount(solution_path, '/work/solution.py'), '--mount', mount(tests_path, '/work/tests.json'),
                image_ref, '/work/solution.py', '/work/tests.json', entry_point, str(per_call_timeout_s)]
        try:
            status, text = invoke(argv, budget)
        except BaseException as exc:
            try:
                cleanup(['docker', 'rm', '-f', name], capture_output=True, text=True, check=False, timeout=60)
            except (OSError, subprocess.SubprocessError):
                pass
            if isinstance(exc, subprocess.TimeoutExpired):
                return {'kind': 'timeout'}
            raise
        data = parse_result(text, calls)
        if data is None:
            return {'kind': 'crashed' if status == KILLED or started(text) else 'no_result', 'exit_code': status}
        return {'kind': 'result', **data}
    return run


def grade_rows(rows, suite, runner, per_call_timeout_s, workdir):
    """A copy of `rows` in which every measured row carries its test result. Warmups are returned unchanged. A program
    that failed the static checks, or a row without a saved reply, is never run: its tests count as not passed."""
    tasks = {task['id']: task for task in suite['tasks']}
    tags = LANGUAGES[suite['language']][0]
    graded = []
    for row in rows:
        out = dict(row)
        graded.append(out)
        if row.get('warmup'):
            continue
        task = tasks.get(row.get('task_id'))
        out.update(grade_status='not_run', tests_total=len(task['_tests']['calls']) if task else None, tests_passed=0,
                   tests_pass=False, test_failures=[], load_error=None, quality_pass=False, quality_basis='hidden_tests')
        if task is None or row.get('status') != 'ok' or not row.get('static_pass') or not isinstance(row.get('output'), str):
            continue
        code, _ = extract_code(row['output'], tags)
        if code is None or digest(code.encode('utf-8')) != row.get('code_sha256'):
            out['grade_status'] = 'grader_error'      # the saved reply is not the program the static checks read
            continue
        with tempfile.TemporaryDirectory(dir=workdir) as temp:
            os.chmod(temp, 0o755)
            solution = Path(temp) / 'solution.py'
            solution.write_bytes(code.encode('utf-8'))      # the bytes that were hashed: no line-end translation
            os.chmod(solution, 0o644)
            result = runner(solution, Path(task['_tests_path']), task['entry_point'], per_call_timeout_s, len(task['_tests']['calls']))
        if result['kind'] == 'result':
            status = 'load_error' if result['load_error'] else 'passed' if result['passed'] == result['total'] else 'failed'
            out.update(grade_status=status, tests_passed=result['passed'], tests_pass=status == 'passed',
                       quality_pass=status == 'passed', load_error=result['load_error'], test_failures=result['failures'])
        else:      # a hung or killed program failed its tests; a container without a result is a fault of the lane
            out['grade_status'] = result['kind'] if result['kind'] in ('timeout', 'crashed') else 'grader_error'
    return graded


def write_rows(path, rows):
    """Write rows as JSON lines, replacing the file in one step. Non-ASCII characters are escaped: a saved reply can hold
    a line separator such as U+2028, which a reader with str.splitlines() takes for the end of a row."""
    path = Path(path)
    temporary = path.with_name(path.name + '.writing')
    with temporary.open('w', encoding='utf-8', newline='\n') as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=True, allow_nan=False) + '\n')
    os.replace(temporary, path)


def read_rows(path):
    with Path(path).open(encoding='utf-8', newline='') as handle:
        return [json.loads(line) for line in handle.read().split('\n') if line.strip()]


def _summary(block, image_ref, graded):
    measured = [row for row in graded if not row.get('warmup')]
    return {'image': block['image'], 'image_id': image_ref, 'per_call_timeout_s': block['timeout_s'],
            'container_limits': [*LIMITS, '--ulimit', 'cpu=per_call_timeout_s*(calls+1)+60'], 'graded_rows': sum(row['grade_status'] != 'not_run' for row in measured),
            'not_run_rows': sum(row['grade_status'] == 'not_run' for row in measured),
            'grader_errors': sum(row['grade_status'] == 'grader_error' for row in measured)}


def grade_in_place(output, suite, block, image_ref, runner):
    """Grade the attempt in `output` after its requests are complete: every measured row of requests.jsonl gains its
    test result and metadata.json gains the grading record. Returns that record."""
    output = Path(output)
    graded = grade_rows(read_rows(output / 'requests.jsonl'), suite, runner, block['timeout_s'], output)
    write_rows(output / 'requests.jsonl', graded)
    summary = _summary(block, image_ref, graded)
    metadata = read_json(output / 'metadata.json')
    metadata['grading'] = summary
    write_json(output / 'metadata.json', metadata)
    return summary


def _graded_facts(job, source, result):
    """What the new attempt states about the graded one. The attempt directory is an input, and these values reach a
    published table, so each is taken only in the form this plugin writes it; anything else is left out."""
    placement = result.get('placement') if isinstance(result.get('placement'), dict) else {}
    parameters = job.get('parameters') if isinstance(job.get('parameters'), dict) else {}
    declared = parameters.get('placement') if isinstance(parameters.get('placement'), dict) else {}
    tier = next((value for value in (placement.get('tier'), declared.get('tier')) if isinstance(value, str) and value in tiers.TIERS), None)
    verdict, weight, measurement = placement.get('verdict'), placement.get('weight_gib'), source.get('measurement_sha256')
    return {'tier': tier, 'lane': tiers.LANES.get(tier),
            'placement_verdict': verdict if isinstance(verdict, str) and verdict in tiers.VERDICTS else None,
            'weight_gib': weight if type(weight) in (int, float) and math.isfinite(weight) and weight >= 0 else None,
            'graded_measurement_sha256': measurement if isinstance(measurement, str) and re.fullmatch('[0-9a-f]{64}', measurement) else None}


def grade_attempt(case, suite, output, block, image_ref, runner):
    """Late grading: write a new attempt that holds the rows of a completed generate attempt with their test results.
    The new attempt is reported under the identity of its case, so that identity must be the graded attempt's own."""
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    manifest = Path(case['output_manifest'])
    if not manifest.is_file():
        raise ValueError('output_manifest does not exist: name the requests.jsonl of a completed attempt')
    job = read_json(manifest.parent / 'job.json')
    if not isinstance(job, dict) or job.get('experiment_id') != 'code-generation' or job.get('mode') != 'generate':
        raise ValueError('output_manifest must belong to a code-generation generate attempt; a fixture is graded by its own grade block')
    if not isinstance(job.get('job_id'), str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9._-]{0,199}', job['job_id']):
        raise ValueError('The job.json beside output_manifest holds no usable job_id')
    source = read_json(manifest.parent / 'metadata.json')
    if not isinstance(source, dict):
        raise ValueError('The metadata.json beside output_manifest must be an object')
    if source.get('suite_sha256') != sha256_file(case['suite']):
        raise ValueError('The attempt was generated from another suite than the one this grade case names')
    if source.get('identity') != case['identity'] or source.get('synthetic'):
        raise ValueError('identity must be that of the graded attempt: ' + json.dumps(source.get('identity'), sort_keys=True))
    result = read_json(manifest.parent / 'result.json') if (manifest.parent / 'result.json').is_file() else {}
    rows = read_rows(manifest)
    known = [task['id'] for task in suite['tasks']]
    if any(not isinstance(row, dict) or row.get('task_id') not in known for row in rows):
        raise ValueError('The attempt holds rows that are not requests of this suite')
    if not any(isinstance(row.get('output'), str) for row in rows):
        raise ValueError('The attempt holds no saved outputs: generate with save_outputs=true')
    graded = [{key: value for key, value in row.items() if key != 'output'}
              for row in grade_rows(rows, suite, runner, block['timeout_s'], output)]
    write_rows(output / 'requests.jsonl', graded)
    summary = _summary(block, image_ref, graded)
    write_json(output / 'metadata.json', {
        'experiment_id': 'code-generation', 'benchmark': suite['id'], 'synthetic': False,
        'identity': case['identity'],
        'experiment_settings': {
            'graded_job_id': job['job_id'], 'graded_attempt_id': manifest.parent.name,
            'graded_requests_sha256': sha256_file(manifest), **_graded_facts(job, source, result if isinstance(result, dict) else {})},
        'suite_sha256': source.get('suite_sha256'), 'distinct_tasks': len(suite['tasks']),
        'planned_tasks': planned_tasks(suite), 'grading': summary,
        'provenance_kind': 'hidden tests run in an isolated container against the saved outputs of the graded attempt'})
    write_json(output / 'telemetry.json', [])
    return {'status': 'failed' if summary['grader_errors'] else 'succeeded', 'grading': summary, 'synthetic': False}
