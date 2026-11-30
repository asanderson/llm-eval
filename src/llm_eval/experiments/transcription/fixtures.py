"""Reproduce tiny silent transport files and mock responses, never a speech corpus."""
import argparse
import hashlib
import io
from pathlib import Path
import wave

from llm_eval.common import write_json
from .metrics import NORMALIZATION

# Original text and explicitly fake hypotheses exercise exact-match and substitution paths.
CASES = [('one', 1600, 'the meeting starts at nine', 'the meeting starts at nine'),
         ('two', 3200, 'send the revised draft by friday', 'send the revised draft by monday')]


def pcm_fixture(frames):
    buffer = io.BytesIO()
    with wave.open(buffer, 'wb') as audio:
        audio.setparams((1, 2, 16000, 0, 'NONE', 'not compressed'))
        audio.writeframes(b'\x00\x00' * frames)
    return buffer.getvalue()


def response(path):
    actual = hashlib.sha256(Path(path).read_bytes()).hexdigest()
    for _, frames, _, hypothesis in CASES:
        if actual == hashlib.sha256(pcm_fixture(frames)).hexdigest():
            return {'text': hypothesis, 'receipt': {'backend_version': 'deterministic-mock-v1'}}
    raise ValueError('Unrecognized synthetic protocol input')


def create(directory):
    directory = Path(directory)
    (directory / 'media').mkdir(parents=True, exist_ok=True)
    tasks = []
    for name, frames, reference, _ in CASES:
        data = pcm_fixture(frames)
        filename = f'media/protocol-{name}.wav'
        (directory / filename).write_bytes(data)
        tasks.append({'id': 'protocol-' + name, 'category': 'mock-response', 'media': filename,
                      'sha256': hashlib.sha256(data).hexdigest(), 'duration_s': frames / 16000,
                      'language': 'en', 'reference': reference})
    write_json(directory / 'protocol-smoke.json', {
        'schema_version': 1, 'id': 'transcription-protocol-smoke-v1', 'synthetic': True,
        'content_kind': 'mock-response-protocol', 'normalization': NORMALIZATION,
        'provenance': 'Original llm-eval MIT protocol fixture. WAV files contain silence, not spoken reference text. '
                      'The mock adapter returns fixed responses keyed by audio hash. These check software plumbing only; '
                      'no speech accuracy, model speed or hardware performance is measured.', 'tasks': tasks})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    create(parser.parse_args().output)


if __name__ == '__main__':
    main()
