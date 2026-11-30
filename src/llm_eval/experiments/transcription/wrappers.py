"""Optional local ASR wrappers. Exactly one JSON response is written to stdout.

The evaluator owns audio preparation and the process deadline. Import-heavy model
dependencies are deliberately isolated here, outside the base package runtime.
"""
from __future__ import annotations

import argparse
import contextlib
import json
import os
import platform
import sys
import time

from llm_eval.adapters import endpoint_parts
from llm_eval.experiments.transcription import process
from llm_eval.experiments.transcription.suite import hashed_file


def whisper_transcribe(request):
    checkpoint = hashed_file(request['model_path'], request['model_sha256'])
    # Passing an existing checkpoint path, rather than a model alias, avoids Whisper's downloader.
    import whisper
    started = time.perf_counter()
    model = whisper.load_model(str(checkpoint), device=request['device'])
    loaded = time.perf_counter()
    audio = whisper.load_audio(request['audio_path'])
    if request['device'] == 'cuda':
        import torch
        torch.cuda.synchronize()
    started_inference = time.perf_counter()
    result = model.transcribe(audio, language=request['language'], task='transcribe', temperature=0,
                              fp16=request['precision'] == 'float16', condition_on_previous_text=False, verbose=False)
    if request['device'] == 'cuda':
        torch.cuda.synchronize()
    return {'text': result['text'], 'receipt': {'backend_version': str(whisper.__version__),
            'python_version': platform.python_version(), 'model_sha256': request['model_sha256'],
            'model_load_s': loaded - started, 'inference_s': time.perf_counter() - started_inference,
            'device': request['device'], 'precision': request['precision']}}


def ollama_transcribe(request):
    """IBM's documented audio CLI contract; no generic text-chat audio support is assumed."""
    endpoint_parts(request['endpoint'])
    executable = request.get('executable', 'ollama')
    env = os.environ.copy()
    env.update(OLLAMA_HOST=request['endpoint'], NO_COLOR='1', TERM='dumb')
    # `show` fails if the package is absent; prepare all model downloads before benchmarking.
    process.run([executable, 'show', request['served_model']], timeout_s=30, env=env, new_session=False)
    version = process.run([executable, '--version'], timeout_s=10, env=env, new_session=False).decode('utf-8').strip()
    prompt = ('The speech is in ' + request['language'] + '. Transcribe it exactly; do not translate. '
              'can you transcribe the speech into a written format?')
    transcript = process.run([executable, 'run', request['served_model'], request['audio_path'], prompt],
                             timeout_s=7200, env=env, new_session=False).decode('utf-8').strip()
    return {'text': transcript, 'receipt': {'backend_version': version, 'python_version': platform.python_version(),
            'served_model': request['served_model'], 'device': request['device'], 'precision': request['precision']}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--backend', choices=['fixture', 'whisper', 'ollama'], required=True)
    args = parser.parse_args()
    raw = sys.stdin.buffer.read(64 * 1024 + 1)
    if len(raw) > 64 * 1024:
        raise ValueError('Request too large')
    request = json.loads(raw)
    if request.get('schema_version') != 1:
        raise ValueError('Unsupported request schema')
    # Third-party libraries may print progress; stdout remains the JSON protocol.
    with contextlib.redirect_stdout(sys.stderr):
        if args.backend == 'fixture':
            from llm_eval.experiments.transcription.fixtures import response
            result = response(request['audio_path'])
        else:
            result = {'whisper': whisper_transcribe, 'ollama': ollama_transcribe}[args.backend](request)
    print(json.dumps(result, ensure_ascii=False, allow_nan=False))


if __name__ == '__main__':
    main()
