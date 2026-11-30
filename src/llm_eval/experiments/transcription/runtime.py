"""Local transcription request execution and audio preparation."""
from __future__ import annotations

import datetime
import json
import os
from pathlib import Path
import shutil
import sys
import tempfile
import time
import wave

from llm_eval import __version__
from llm_eval.common import digest, sha256_file
from llm_eval.core.contracts import atomic_json, fields
from llm_eval.telemetry import Sampler, host_snapshot
from . import metrics, process, suite as corpus

BENCHMARK = 'local-transcription-v1'


def wav_info(path):
    with wave.open(str(path), 'rb') as audio:
        if audio.getcomptype() != 'NONE' or audio.getnchannels() != 1 or audio.getsampwidth() != 2 or audio.getframerate() != 16000:
            return None
        frames = audio.getnframes()
        if frames / 16000 > 3600:
            raise ValueError('Audio duration exceeds one hour; split the recording')
        # A header alone must not fabricate an audio duration.
        read = 0
        while chunk := audio.readframes(65536):
            read += len(chunk)
        if read != frames * 2 or not frames:
            raise ValueError('Empty or truncated PCM audio')
        return frames / 16000


def prepare_audio(source, destination, ffmpeg, timeout_s, on_started=None):
    started = time.perf_counter()
    try:
        duration = wav_info(source)
    except (wave.Error, EOFError):
        duration = None
    if duration is not None:
        return Path(source), duration, {'method': 'pcm-s16le-16000-mono-passthrough'}
    version = process.run([ffmpeg, '-version'], timeout_s=min(5, timeout_s), max_stdout=64 * 1024).decode('utf-8', errors='replace').splitlines()[0]
    process.run([ffmpeg, '-nostdin', '-hide_banner', '-loglevel', 'error', '-y', '-protocol_whitelist', 'file,pipe',
                 '-i', str(source), '-map', '0:a:0', '-vn', '-t', '3600.01', '-ac', '1', '-ar', '16000', '-c:a', 'pcm_s16le', str(destination)],
                timeout_s=timeout_s - (time.perf_counter() - started), on_started=on_started)
    duration = wav_info(destination)
    if duration is None or duration > 3600:
        raise ValueError('Prepared audio is not a supported bounded PCM clip')
    return Path(destination), duration, {'method': 'ffmpeg-pcm-s16le-16000-mono', 'ffmpeg_version': version}


def adapter_request(adapter, audio, language):
    # Explicit allowlist: adding a reference to a task can never add it to this payload.
    request = {'schema_version': 1, 'audio_path': str(audio), 'language': language,
               **{key: adapter[key] for key in ('model_id', 'model_revision', 'precision', 'device')}}
    if adapter['kind'] == 'whisper':
        request.update(model_path=adapter['model']['data'], model_sha256=adapter['model']['sha256'])
    if adapter['kind'] == 'ollama':
        request.update(endpoint=adapter.get('endpoint', 'http://127.0.0.1:11434'),
                       served_model=adapter['served_model'], executable=adapter.get('executable', 'ollama'))
    return request


def invoke(adapter, request, timeout_s, root, on_started=None):
    executable = adapter.get('python', sys.executable)
    if adapter['kind'] == 'command':
        argv = [executable, adapter['data'], *adapter.get('args', [])]
    else:
        argv = [executable, str(Path(__file__).with_name('wrappers.py')), '--backend', adapter['kind']]
    env = os.environ.copy()
    env['PYTHONPATH'] = str(Path(root) / 'src')
    # Model preparation belongs before the run. Compatible libraries must stay offline.
    env.update(HF_HUB_OFFLINE='1', TRANSFORMERS_OFFLINE='1', HF_DATASETS_OFFLINE='1')
    for key in ('GH_TOKEN', 'GITHUB_TOKEN', 'LLM_EVAL_PUBLISH_TOKEN'):
        env.pop(key, None)
    data = process.run(argv, json.dumps(request, allow_nan=False).encode(), timeout_s, env=env, on_started=on_started)
    response = json.loads(data.decode('utf-8'))
    fields(response, {'text', 'receipt'}, {'text'})
    if not isinstance(response['text'], str) or len(response['text']) > 20000:
        raise ValueError('Adapter text must be a bounded string')
    receipt = response.get('receipt', {})
    fields(receipt, {'backend_version', 'python_version', 'model_sha256', 'model_load_s', 'inference_s', 'device', 'precision', 'served_model'})
    for key, value in receipt.items():
        if key.endswith('_s'):
            if not metrics.number(value) or value < 0:
                raise ValueError('Invalid adapter timing receipt')
        elif not isinstance(value, str) or len(value) > 1000:
            raise ValueError('Invalid adapter identity receipt')
    return response


def execute(job, output, root):
    case = job['parameters']
    corpus.validate(case, root, job['mode'])
    suite = corpus.load_suite(case['suite'])
    adapter, synthetic = case['adapter'], case['synthetic']
    if not synthetic:
        for key in ('backend_version', 'model_revision', 'precision'):
            value = adapter[key].strip()
            if (value.lower() in {'main', 'master', 'latest', 'unknown', 'unspecified', 'default'} or
                    any(marker in value.upper() for marker in ('REPLACE', 'TODO', 'UNRECORDED', 'YOUR_'))):
                raise ValueError('Record exact ' + key + ' before a measured transcription run')
    out = Path(output)
    out.mkdir(parents=True, exist_ok=True)
    metadata = {'schema_version': 1, 'harness_version': __version__, 'benchmark': BENCHMARK,
                'created_utc': datetime.datetime.now(datetime.timezone.utc).isoformat(), 'status': 'running',
                'synthetic': synthetic, 'content_kind': suite['content_kind'], 'suite_sha256': sha256_file(case['suite']),
                'config_sha256': digest(case), 'identity': case['identity'], 'adapter': adapter,
                'normalization': metrics.NORMALIZATION, 'unicode_version': metrics.unicodedata.unidata_version,
                'suite_provenance': suite['provenance'], 'host': host_snapshot(),
                'planned_tasks': len(suite['tasks']), 'repeats': case['repeats'], 'warmups': case['warmups'],
                'tasks': [{'task_id': t['id'], 'category': t['category']} for t in suite['tasks']],
                'timing_scope': 'Each request includes audio preparation, wrapper startup, model loading and transcription; scoring and telemetry setup are excluded. No resident-model throughput is inferred.',
                'telemetry_scope': 'Host/system sampling plus the current invocation process tree; sampled peaks may miss short invocations.',
                'provenance_note': 'External runtime/model versions and precision are operator attestations; hashes alone do not prove what a serving process loaded.'}
    atomic_json(out / 'metadata.json', metadata)
    rows = []
    sampler = Sampler(interval=case.get('telemetry_interval_s', 1))
    def observed(pid):
        sampler.pid = pid
    try:
        with sampler, (out / 'requests.jsonl').open('w', encoding='utf-8') as handle:
            for task in suite['tasks']:
                source = corpus.media_path(Path(case['suite']).parent, task['media'])
                for repetition in range(-case['warmups'], case['repeats']):
                    row = {'task_id': task['id'], 'category': task['category'], 'benchmark': BENCHMARK,
                           'warmup': repetition < 0, 'repetition': repetition, 'synthetic': synthetic, 'status': 'ok',
                           'media_sha256': task['sha256'], 'reference_sha256': digest(task['reference']),
                           'prompt_sha256': digest({'media': task['sha256'], 'language': task['language'], 'adapter': adapter}),
                           'language': task['language'], 'declared_duration_s': task['duration_s'], 'audio_duration_s': None,
                           'scores': None, 'quality_check_applicable': False, 'quality_pass': None,
                           'prompt_tokens': None, 'completion_tokens': None, 'output_tokens_per_wall_second': None,
                           'elapsed_s': None, 'client_request_wall_s': None, 'preprocessing_s': None, 'adapter_s': None, 'rtf': None}
                    begin = time.perf_counter()
                    try:
                        with tempfile.TemporaryDirectory(prefix='audio-', dir=out) as directory:
                            # The bytes handed to a wrapper are isolated from the reference-bearing corpus.
                            # Hash the copy we consume, so a changing source cannot silently alter the request.
                            frozen = Path(directory) / ('source' + source.suffix.lower())
                            shutil.copyfile(source, frozen)
                            corpus.hashed_file(str(frozen), task['sha256'])
                            audio, duration, preparation = prepare_audio(frozen, Path(directory) / 'audio.wav', case.get('ffmpeg', 'ffmpeg'),
                                                                        case['timeout_s'] - (time.perf_counter() - begin), observed)
                            row.update(audio_duration_s=duration, prepared_audio_sha256=sha256_file(audio), preprocessing=preparation)
                            if abs(duration - task['duration_s']) > max(.1, task['duration_s'] * .01):
                                raise ValueError('Decoded audio duration does not match the frozen suite')
                            preprocessed = time.perf_counter()
                            response = invoke(adapter, adapter_request(adapter, audio, task['language']),
                                              case['timeout_s'] - (preprocessed - begin), root, observed)
                            finished = time.perf_counter()
                        if not synthetic:
                            row.update(elapsed_s=finished - begin, client_request_wall_s=finished - begin,
                                       preprocessing_s=preprocessed - begin, adapter_s=finished - preprocessed,
                                       rtf=(finished - begin) / duration)
                        hypothesis = response['text']
                        receipt = {key: None if synthetic and key.endswith('_s') else value for key, value in response.get('receipt', {}).items()}
                        row.update(scores=metrics.score(task['reference'], hypothesis), output_sha256=digest(hypothesis),
                                   output_chars=len(hypothesis), backend_receipt=receipt)
                        if case.get('save_outputs', False):
                            row['output'] = hypothesis
                    except Exception as exc:
                        row.update(status='error', error_type=type(exc).__name__, scores=None)
                        if not synthetic and row['elapsed_s'] is None:
                            row['elapsed_s'] = time.perf_counter() - begin
                    rows.append(row)
                    handle.write(json.dumps(row, allow_nan=False) + '\n'); handle.flush()
        metadata['status'] = 'completed' if all(r['status'] == 'ok' for r in rows) else 'completed_with_errors'
    except BaseException as exc:
        metadata.update(status='cancelled' if isinstance(exc, KeyboardInterrupt) else 'failed', error_type=type(exc).__name__)
        raise
    finally:
        metadata['telemetry'] = sampler.summary()
        metadata['measured_requests'] = sum(not r['warmup'] for r in rows)
        atomic_json(out / 'telemetry.json', sampler.samples)
        atomic_json(out / 'metadata.json', metadata)
    return {'status': 'succeeded' if metadata['status'] == 'completed' else 'failed', 'result_path': '.', 'benchmark': BENCHMARK}
