"""Freeze one operator-supplied speech recording and its reference into a local suite.

This helper does not establish that a recording contains speech or that the
reference is correct; the operator supplies and reviews both before a real run.
"""
import argparse
from pathlib import Path
import shutil
import tempfile

from llm_eval.common import sha256_file, write_json
from .metrics import NORMALIZATION
from .runtime import prepare_audio
from .suite import MEDIA_SUFFIXES, load_suite, text


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--media', type=Path, required=True)
    parser.add_argument('--reference', type=Path, required=True, help='UTF-8 text file containing the reviewed transcript')
    parser.add_argument('--output', type=Path, required=True, help='A new directory; existing directories are refused')
    parser.add_argument('--language', required=True)
    parser.add_argument('--provenance', required=True, help='Recording author/source, license or permitted use, and reference preparation')
    parser.add_argument('--ffmpeg', default='ffmpeg')
    args = parser.parse_args()
    if not args.media.is_file() or args.media.suffix.lower() not in MEDIA_SUFFIXES:
        parser.error('media must be a supported local recording')
    if args.media.stat().st_size > 1024 ** 3:
        parser.error('split media files larger than 1 GiB')
    reference = args.reference.read_text(encoding='utf-8').strip()
    text(reference, 'reference', 8000)
    text(args.provenance, 'provenance', 4000)
    args.output.mkdir(parents=True, exist_ok=False)
    (args.output / 'media').mkdir()
    relative = 'media/clip-001' + args.media.suffix.lower()
    destination = args.output / relative
    shutil.copyfile(args.media, destination)
    with tempfile.TemporaryDirectory(prefix='prepare-', dir=args.output) as directory:
        _, duration, _ = prepare_audio(destination, Path(directory) / 'audio.wav', args.ffmpeg, timeout_s=300)
    write_json(args.output / 'suite.json', {
        'schema_version': 1, 'id': 'local-speech-v1', 'synthetic': False, 'content_kind': 'speech',
        'normalization': NORMALIZATION, 'provenance': args.provenance,
        'tasks': [{'id': 'clip-001', 'category': 'supplied-speech', 'media': relative,
                   'sha256': sha256_file(destination), 'duration_s': duration, 'language': args.language, 'reference': reference}]})
    load_suite(args.output / 'suite.json')
    print(args.output / 'suite.json')


if __name__ == '__main__':
    main()
