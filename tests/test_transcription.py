"""Offline transcription checks: protocol fixtures are not speech measurements."""
import copy
import gzip
import json
import os
from pathlib import Path
import shutil
import struct
import subprocess
import sys
import tempfile
import time
from types import SimpleNamespace
import unittest
from unittest.mock import patch
import wave

from llm_eval.common import read_json, sha256_file, write_json
from llm_eval.experiments import transcription
from llm_eval.experiments.transcription import metrics

ROOT = Path(__file__).resolve().parents[1]


class TempCase(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.path = Path(directory.name).resolve()
        with wave.open(str(self.path / 'audio.wav'), 'wb') as audio:
            audio.setparams((1, 2, 16000, 0, 'NONE', 'not compressed'))
            audio.writeframes(b'\x00\x00' * 1600)
        self.suite = {'schema_version': 1, 'id': 'test', 'synthetic': True, 'content_kind': 'mock-response-protocol',
                      'normalization': metrics.NORMALIZATION, 'provenance': 'Original silent protocol bytes; no speech benchmark.',
                      'tasks': [{'id': 'one', 'category': 'protocol', 'media': 'audio.wav',
                                 'sha256': sha256_file(self.path / 'audio.wav'), 'duration_s': .1,
                                 'language': 'en', 'reference': 'a secret reference'}]}
        write_json(self.path / 'suite.json', self.suite)
        (self.path / 'adapter.py').write_text('import json, sys\nr = json.load(sys.stdin)\nprint(json.dumps({"text": "a transcript"}))\n', encoding='utf-8')
        self.case = {'suite': str(self.path / 'suite.json'), 'synthetic': True,
                     'identity': {'harness': 'fixture-command', 'model': 'fixture'},
                     'adapter': {'kind': 'command', 'data': str(self.path / 'adapter.py'), 'model_id': 'fixture',
                                 'model_revision': 'fixture-v1', 'backend_version': 'fixture-v1',
                                 'precision': 'not-applicable', 'device': 'cpu'},
                     'warmups': 1, 'repeats': 2, 'timeout_s': 5}

    def run_case(self):
        job = {'job_id': 'transcription-job', 'mode': 'transcribe', 'parameters': self.case}
        out = self.path / 'attempt'
        result = transcription.execute(job, out, ROOT)
        rows = [json.loads(line) for line in (out / 'requests.jsonl').read_text().splitlines()]
        return result, rows, out


class SuiteTests(TempCase):
    def test_planner_dependencies_include_media_and_wrapper(self):
        self.assertIsNone(transcription.validate(self.case, ROOT, 'transcribe'))
        files = transcription.input_files(self.case, ROOT, 'transcribe')
        self.assertIn(str(self.path / 'audio.wav'), files)
        self.assertIn(str(self.path / 'adapter.py'), files)
        self.assertEqual(transcription.host_requirements(self.case, 'transcribe'), {'gpu': False})
        self.assertEqual(transcription.setup_platforms(self.case, 'transcribe'), [])

    def test_hash_corruption_and_path_escape_are_refused(self):
        with (self.path / 'audio.wav').open('ab') as audio:
            audio.write(b'changed')
        with self.assertRaisesRegex(ValueError, 'hash'):
            transcription.validate(self.case, ROOT, 'transcribe')
        self.suite['tasks'][0]['media'] = '../audio.wav'
        write_json(self.path / 'suite.json', self.suite)
        with self.assertRaisesRegex(ValueError, 'relative'):
            transcription.validate(self.case, ROOT, 'transcribe')

    def test_synthetic_suite_cannot_be_relabeled_as_a_measured_run(self):
        self.case['synthetic'] = False
        with self.assertRaisesRegex(ValueError, 'synthetic'):
            transcription.validate(self.case, ROOT, 'transcribe')

    def test_bad_duration_and_empty_normalized_reference_are_refused(self):
        for key, value in [('duration_s', 0), ('duration_s', float('nan')), ('reference', '...')]:
            with self.subTest(key=key, value=value):
                suite = copy.deepcopy(self.suite)
                suite['tasks'][0][key] = value
                (self.path / 'suite.json').write_text(json.dumps(suite), encoding='utf-8')
                with self.assertRaises(ValueError):
                    transcription.validate(self.case, ROOT, 'transcribe')

    def test_preparation_copies_and_hashes_supplied_media_without_losing_reference(self):
        reference = self.path / 'reference.txt'
        reference.write_text('A recording that the user supplies.', encoding='utf-8')
        destination = self.path / 'prepared'
        result = subprocess.run([sys.executable, '-m', 'llm_eval.experiments.transcription.prepare',
                                 '--media', str(self.path / 'audio.wav'), '--reference', str(reference),
                                 '--output', str(destination), '--language', 'en', '--provenance', 'Operator test input'],
                                env={**os.environ, 'PYTHONPATH': str(ROOT / 'src')}, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        prepared = read_json(destination / 'suite.json')
        self.assertFalse(prepared['synthetic'])
        self.assertEqual(prepared['tasks'][0]['reference'], 'A recording that the user supplies.')
        self.assertEqual(prepared['tasks'][0]['duration_s'], .1)
        self.assertEqual(prepared['tasks'][0]['sha256'], sha256_file(destination / 'media/clip-001.wav'))
        # Existing operator files must not be overwritten by another preparation.
        rerun = subprocess.run(result.args, env={**os.environ, 'PYTHONPATH': str(ROOT / 'src')}, capture_output=True)
        self.assertNotEqual(rerun.returncode, 0)

    def test_wrong_gpu_and_ollama_model_flags_are_refused(self):
        self.case['require_gpu'] = False
        self.case['adapter']['device'] = 'cuda'
        with self.assertRaises(ValueError):
            transcription.validate(self.case, ROOT, 'transcribe')
        self.case['adapter'] = {'kind': 'ollama', 'model_id': 'granite-speech-5-2b', 'model_revision': 'test',
                                'backend_version': 'test', 'precision': 'q8_0', 'device': 'external', 'served_model': '--help'}
        with self.assertRaises(ValueError):
            transcription.validate(self.case, ROOT, 'transcribe')

    def test_live_report_identity_cannot_name_a_different_model(self):
        self.suite.update(synthetic=False, content_kind='speech')
        write_json(self.path / 'suite.json', self.suite)
        self.case['synthetic'] = False
        self.case['identity']['model'] = 'different-model'
        with self.assertRaisesRegex(ValueError, 'identity.model'):
            transcription.validate(self.case, ROOT, 'transcribe')
        self.case['identity']['model'] = 'fixture-float32'
        self.assertIsNone(transcription.validate(self.case, ROOT, 'transcribe'))

    def test_mutable_or_placeholder_live_revision_fails_before_adapter_invocation(self):
        self.suite.update(synthetic=False, content_kind='speech')
        write_json(self.path / 'suite.json', self.suite)
        self.case['synthetic'] = False
        for revision in ('main', 'latest', 'unknown', 'YOUR_EXACT_COMMIT'):
            with self.subTest(revision=revision):
                self.case['adapter']['model_revision'] = revision
                with patch('llm_eval.experiments.transcription.runtime.invoke', side_effect=AssertionError('should not invoke')):
                    with self.assertRaisesRegex(ValueError, 'exact model_revision'):
                        self.run_case()


class RuntimeTests(TempCase):
    def test_reference_never_enters_wrapper_payload_or_raw_metadata(self):
        capture = self.path / 'received.json'
        (self.path / 'adapter.py').write_text(
            'import json, sys\nfrom pathlib import Path\nr = json.load(sys.stdin)\n'
            'Path(sys.argv[1]).write_text(json.dumps(r), encoding="utf-8")\n'
            'print(json.dumps({"text": "a transcript"}))\n', encoding='utf-8')
        self.case['adapter']['args'] = [str(capture)]
        result, rows, out = self.run_case()
        payload = read_json(capture)
        self.assertEqual(set(payload), {'schema_version', 'audio_path', 'language', 'model_id', 'model_revision', 'precision', 'device'})
        self.assertNotIn('secret', capture.read_text())
        self.assertNotIn('suite', capture.read_text())
        self.assertNotEqual(payload['audio_path'], str(self.path / 'audio.wav'))
        self.assertEqual(result['status'], 'succeeded')
        self.assertEqual([r['warmup'] for r in rows], [True, False, False])
        self.assertEqual([r['repetition'] for r in rows], [-1, 0, 1])
        self.assertEqual(rows[1]['scores']['words']['errors'], 2)
        self.assertTrue(all(r['elapsed_s'] is None and r['prompt_tokens'] is None and r['completion_tokens'] is None for r in rows))
        self.assertNotIn('a secret reference', (out / 'metadata.json').read_text())
        self.assertNotIn('a secret reference', (out / 'requests.jsonl').read_text())
        self.assertTrue((out / 'telemetry.json').is_file())

    def test_invalid_response_is_retained_as_error_not_empty_transcript(self):
        (self.path / 'adapter.py').write_text('print("not JSON")\n', encoding='utf-8')
        result, rows, out = self.run_case()
        self.assertEqual(result['status'], 'failed')
        self.assertEqual(len(rows), 3)
        self.assertTrue(all(r['status'] == 'error' and r['scores'] is None for r in rows))
        self.assertEqual(read_json(out / 'metadata.json')['status'], 'completed_with_errors')

    def test_synthetic_adapter_receipt_does_not_advertise_model_timings(self):
        (self.path / 'adapter.py').write_text('import json\nprint(json.dumps({"text": "a transcript", "receipt": {"inference_s": 999}}))\n', encoding='utf-8')
        _, rows, _ = self.run_case()
        self.assertIsNone(rows[0]['backend_receipt']['inference_s'])

    def test_nonzero_exit_and_output_overflow_are_errors(self):
        for script, error in [('raise SystemExit(2)\n', 'AdapterFailed'),
                              ('print("x" * 2_000_000)\n', 'AdapterOutputLimit')]:
            with self.subTest(error=error):
                shutil.rmtree(self.path / 'attempt', ignore_errors=True)
                (self.path / 'adapter.py').write_text(script, encoding='utf-8')
                result, rows, _ = self.run_case()
                self.assertEqual(result['status'], 'failed')
                self.assertEqual(rows[0]['error_type'], error)

    def test_timeout_stops_invocation_and_records_failure(self):
        (self.path / 'adapter.py').write_text('import time\ntime.sleep(30)\n', encoding='utf-8')
        self.case.update(timeout_s=.15, warmups=0, repeats=1)
        started = time.monotonic()
        result, rows, _ = self.run_case()
        self.assertLess(time.monotonic() - started, 5)
        self.assertEqual((result['status'], rows[0]['error_type']), ('failed', 'AdapterTimeout'))

    def test_declared_duration_mismatch_does_not_get_scored(self):
        self.suite['tasks'][0]['duration_s'] = 10
        write_json(self.path / 'suite.json', self.suite)
        result, rows, _ = self.run_case()
        self.assertEqual(result['status'], 'failed')
        self.assertTrue(all(r['scores'] is None for r in rows))

    @unittest.skipUnless(shutil.which('ffmpeg'), 'FFmpeg is optional')
    def test_mp4_audio_is_decoded_before_wrapper_and_duration_is_measured(self):
        subprocess.run(['ffmpeg', '-nostdin', '-loglevel', 'error', '-y', '-i', str(self.path / 'audio.wav'),
                        '-c:a', 'aac', str(self.path / 'audio.mp4')], check=True)
        self.suite['tasks'][0].update(media='audio.mp4', sha256=sha256_file(self.path / 'audio.mp4'))
        write_json(self.path / 'suite.json', self.suite)
        result, rows, _ = self.run_case()
        self.assertEqual(result['status'], 'succeeded')
        self.assertEqual(rows[0]['preprocessing']['method'], 'ffmpeg-pcm-s16le-16000-mono')
        self.assertGreater(rows[0]['audio_duration_s'], 0)
        self.assertNotEqual(rows[0]['media_sha256'], rows[0]['prepared_audio_sha256'])

    def test_ffmpeg_decode_has_a_duration_bound_and_oversized_pcm_is_refused(self):
        from llm_eval.experiments.transcription.runtime import prepare_audio, wav_info
        source = self.path / 'compressed.mp4'
        source.write_bytes(b'converter-protocol-fixture')
        calls = []
        def converter(argv, **kwargs):
            calls.append(argv)
            if '-version' in argv:
                return b'ffmpeg fixture-version\n'
            shutil.copyfile(self.path / 'audio.wav', argv[-1])
            return b''
        with patch('llm_eval.experiments.transcription.runtime.process.run', side_effect=converter):
            prepare_audio(source, self.path / 'decoded.wav', 'fixture-ffmpeg', 5)
        decode = next(args for args in calls if '-i' in args)
        self.assertIn('-t', decode)
        limit = float(decode[decode.index('-t') + 1])
        self.assertGreater(limit, 3600)
        self.assertLessEqual(limit, 3600.1)
        header = bytearray((self.path / 'audio.wav').read_bytes()[:44])
        frames = 3601 * 16000
        header[4:8] = struct.pack('<I', 36 + frames * 2)
        header[40:44] = struct.pack('<I', frames * 2)
        (self.path / 'too-long.wav').write_bytes(header)
        with self.assertRaisesRegex(ValueError, 'one hour'):
            wav_info(self.path / 'too-long.wav')

    @unittest.skipIf(os.name == 'nt', 'POSIX process group check')
    def test_timeout_stops_descendants_as_well_as_wrapper(self):
        marker = self.path / 'orphan.txt'
        (self.path / 'adapter.py').write_text(
            'import subprocess, sys, time\n'
            'subprocess.Popen([sys.executable, "-c", "import time, pathlib; time.sleep(.7); pathlib.Path(" + repr(sys.argv[1]) + ").write_text(\\\"orphan\\\")"])\n'
            'time.sleep(30)\n', encoding='utf-8')
        self.case['adapter']['args'] = [str(marker)]
        self.case.update(timeout_s=.2, warmups=0, repeats=1)
        result, rows, _ = self.run_case()
        time.sleep(.8)
        self.assertEqual(rows[0]['error_type'], 'AdapterTimeout')
        self.assertFalse(marker.exists())

    @unittest.skipIf(os.name == 'nt', 'POSIX independent session check')
    def test_timeout_stops_grandchildren_with_independent_sessions(self):
        marker = self.path / 'detached-orphan.txt'
        child = self.path / 'child.py'
        child.write_text(
            'import subprocess, sys, time\n'
            'subprocess.Popen([sys.executable, "-c", "import time, pathlib, sys; time.sleep(1); pathlib.Path(sys.argv[1]).write_text(\\\"orphan\\\")", sys.argv[1]], start_new_session=True)\n'
            'time.sleep(30)\n', encoding='utf-8')
        (self.path / 'adapter.py').write_text(
            'import subprocess, sys, time\n'
            'subprocess.Popen([sys.executable, sys.argv[1], sys.argv[2]], start_new_session=True)\n'
            'time.sleep(30)\n', encoding='utf-8')
        self.case['adapter']['args'] = [str(child), str(marker)]
        self.case.update(timeout_s=.4, warmups=0, repeats=1)
        _, rows, _ = self.run_case()
        time.sleep(1.1)
        self.assertEqual(rows[0]['error_type'], 'AdapterTimeout')
        self.assertFalse(marker.exists())

    def test_descendant_is_stopped_when_wrapper_exits_first(self):
        marker = self.path / 'exit-first-orphan.txt'
        (self.path / 'adapter.py').write_text(
            'import json, subprocess, sys, time\n'
            'subprocess.Popen([sys.executable, "-c", "import time, pathlib, sys; time.sleep(1); pathlib.Path(sys.argv[1]).write_text(\\\"orphan\\\")", sys.argv[1]], '
            'stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)\n'
            'time.sleep(.2)\nprint(json.dumps({"text": "a transcript"}))\n', encoding='utf-8')
        self.case['adapter']['args'] = [str(marker)]
        self.case.update(warmups=0, repeats=1)
        result, _, _ = self.run_case()
        time.sleep(1.1)
        self.assertEqual(result['status'], 'succeeded')
        self.assertFalse(marker.exists())

    def test_deadline_covers_pipe_drain_after_wrapper_exit(self):
        from llm_eval.experiments.transcription import process
        (self.path / 'adapter.py').write_text(
            'import subprocess, sys\n'
            'subprocess.Popen([sys.executable, "-c", "import time; time.sleep(.35)"], start_new_session=True)\n'
            'print("{}")\n', encoding='utf-8')
        # Model the reproduced process-sampling race deterministically. The
        # subprocess, inherited output pipe and elapsed deadline are all real.
        with patch('psutil.Process.children', return_value=[]):
            with self.assertRaises(process.AdapterTimeout):
                process.run([sys.executable, str(self.path / 'adapter.py')], timeout_s=.1)


class WrapperTests(TempCase):
    def test_whisper_uses_existing_checkpoint_and_transcribes_without_reference_prompt(self):
        from llm_eval.experiments.transcription.wrappers import whisper_transcribe
        checkpoint = self.path / 'large-v3.pt'
        checkpoint.write_bytes(b'test-only-checkpoint')
        seen = {}
        def load_model(name, device):
            seen.update(model=name, device=device)
            def transcribe(audio, **kwargs):
                seen.update(audio=audio, options=kwargs)
                return {'text': 'spoken words', 'segments': [], 'language': 'en'}
            return SimpleNamespace(transcribe=transcribe)
        fake = SimpleNamespace(load_model=load_model, load_audio=lambda p: ['decoded', p], __version__='fixture-version')
        request = {'audio_path': str(self.path / 'audio.wav'), 'language': 'en', 'device': 'cpu',
                   'precision': 'float32', 'model_path': str(checkpoint), 'model_sha256': sha256_file(checkpoint)}
        with patch.dict(sys.modules, {'whisper': fake}):
            response = whisper_transcribe(request)
        self.assertEqual(response['text'], 'spoken words')
        self.assertEqual(seen['model'], str(checkpoint))
        self.assertEqual(seen['device'], 'cpu')
        self.assertEqual(seen['options'], {'language': 'en', 'task': 'transcribe', 'temperature': 0,
                                          'fp16': False, 'condition_on_previous_text': False, 'verbose': False})
        self.assertEqual(response['receipt']['model_sha256'], sha256_file(checkpoint))
        request['model_path'] = 'large-v3'
        with patch.dict(sys.modules, {'whisper': fake}), self.assertRaises(ValueError):
            whisper_transcribe(request)

    def test_ollama_wrapper_uses_local_audio_cli_and_refuses_remote_server(self):
        from llm_eval.experiments.transcription.wrappers import ollama_transcribe
        called = []
        def run(argv, **kwargs):
            called.append((argv, kwargs))
            return b'fixture-version' if '--version' in argv else b'spoken words'
        request = {'audio_path': str(self.path / 'audio.wav'), 'language': 'en', 'endpoint': 'http://127.0.0.1:11434',
                   'served_model': 'ibm/granite5-speech:2b-q8_0', 'precision': 'q8_0+f16-projector', 'device': 'external'}
        with patch('llm_eval.experiments.transcription.wrappers.process.run', side_effect=run):
            response = ollama_transcribe(request)
        self.assertEqual(response['text'], 'spoken words')
        invocation, settings = next((a, k) for a, k in called if 'run' in a)
        self.assertEqual(invocation[:4], ['ollama', 'run', 'ibm/granite5-speech:2b-q8_0', str(self.path / 'audio.wav')])
        self.assertEqual(settings['env']['OLLAMA_HOST'], 'http://127.0.0.1:11434')
        self.assertIn('transcribe', invocation[-1].lower())
        self.assertNotIn('reference', ' '.join(invocation))
        request['endpoint'] = 'http://192.0.2.1:11434'
        with self.assertRaises(ValueError):
            ollama_transcribe(request)


class CampaignTests(TempCase):
    def test_fixture_campaign_runs_worker_and_publishes_transcription_summary(self):
        from llm_eval.orchestration.planner import compile_campaign
        from llm_eval.orchestration.scheduler import initialize, run_campaign
        from llm_eval.reporting.publish import validate_bundle
        inventory = read_json(ROOT / 'configs/targets/local.example.json')
        inventory['targets']['raider']['lock_root'] = str(self.path / 'locks')
        write_json(self.path / 'inventory.json', inventory)
        campaign = read_json(ROOT / 'campaigns/transcription-smoke.json')
        campaign['inventory'] = 'inventory.json'
        write_json(self.path / 'campaign.json', campaign)
        plan = compile_campaign(self.path / 'campaign.json', ROOT)
        self.assertTrue(any(f['path'].endswith('protocol-one.wav') for f in plan['jobs'][0]['input_files']))
        directory = initialize(plan, self.path / 'campaigns')
        self.assertEqual(run_campaign(directory), 0)
        report = directory / 'experiments' / plan['experiments'][0]['experiment_run_id'] / 'report'
        spec, manifest, _ = validate_bundle(report)
        bundle = report / 'bundle' / spec['report_path']
        summary = read_json(bundle / 'transcription-summary.json')
        all_tasks = next(c for c in summary['cohorts'] if c['category'] is None)
        self.assertEqual((all_tasks['planned_tasks'], all_tasks['quality_tasks']), (2, 2))
        self.assertEqual(all_tasks['corpus']['words']['errors'], 1)
        self.assertEqual(all_tasks['corpus']['words']['reference'], 11)
        self.assertIsNone(all_tasks['timing']['rtf'])
        self.assertEqual(all_tasks['warmup_requests'], 2)
        self.assertEqual(all_tasks['measured_requests'], 4)
        raw = [json.loads(line) for line in gzip.decompress((bundle / 'raw/measurements.jsonl.gz').read_bytes()).decode().splitlines()]
        rows = [r['data'] for r in raw if r['record_type'] == 'request']
        self.assertEqual(len(rows), 6)
        self.assertTrue(manifest['synthetic'])
        self.assertTrue(all(r['completion_tokens'] is None for r in rows))
        self.assertTrue(all('output' not in r for r in rows))
        self.assertIn('Corpus WER', (bundle / 'README.md').read_text(encoding='utf-8'))

    def test_report_uses_latest_attempt_and_retains_error_coverage(self):
        records = [{'job_id': 'job', 'latest_attempt': True, 'record_type': 'metadata', 'source_file': 'metadata.json',
                    'data': {'benchmark': 'local-transcription-v1', 'planned_tasks': 2, 'repeats': 1, 'synthetic': True,
                             'tasks': [{'task_id': 'a', 'category': 'speech'}, {'task_id': 'b', 'category': 'speech'}]}},
                   {'job_id': 'job', 'latest_attempt': True, 'record_type': 'request', 'data': {
                       'benchmark': 'local-transcription-v1', 'task_id': 'a', 'category': 'speech', 'repetition': 0,
                       'warmup': False, 'synthetic': True, 'status': 'error', 'scores': None}},
                   {'job_id': 'job', 'latest_attempt': False, 'record_type': 'request', 'data': {
                       'benchmark': 'local-transcription-v1', 'task_id': 'b', 'category': 'speech', 'repetition': 0,
                       'warmup': False, 'synthetic': True, 'status': 'ok', 'scores': metrics.score('x', 'x')}}]
        value, markdown = transcription.report_supplement(records)
        total = next(c for c in value['cohorts'] if c['category'] is None)
        self.assertEqual((total['quality_tasks'], total['failed_quality_tasks'], total['missing_quality_tasks']), (0, 1, 1))
        self.assertIsNone(total['corpus']['words']['rate'])
        self.assertIn('Errors', markdown)


class MetricTests(unittest.TestCase):
    def test_normalization_and_characters_use_one_policy(self):
        self.assertEqual(metrics.normalize("  CAFÉ,\tＡＢＣ!  Don't—stop. "), "café abc don t stop")
        scored = metrics.score("THE cat.", "the bat")
        self.assertEqual(scored['words'], {'reference': 2, 'hypothesis': 2, 'substitutions': 1, 'deletions': 0, 'insertions': 0, 'errors': 1, 'rate': .5})
        self.assertEqual(scored['characters']['reference'], 6)
        self.assertEqual(scored['characters']['substitutions'], 1)
        self.assertAlmostEqual(scored['characters']['rate'], 1 / 6)

    def test_edit_counts_and_empty_reference_are_explicit(self):
        self.assertEqual(metrics.align('a b c'.split(), 'a x c d'.split()),
                         {'reference': 3, 'hypothesis': 4, 'substitutions': 1, 'deletions': 0, 'insertions': 1, 'errors': 2, 'rate': 2 / 3})
        self.assertEqual(metrics.align(['a', 'b'], [])['deletions'], 2)
        empty = metrics.align([], ['a', 'b'])
        self.assertEqual((empty['insertions'], empty['rate']), (2, None))
        self.assertEqual(metrics.align(['a'], ['a', 'b', 'c'])['rate'], 2)

    def test_corpus_weights_lengths_and_does_not_repick_a_failed_first_repeat(self):
        def row(task, ref, hyp, repetition=0, **changes):
            return {'task_id': task, 'category': 'speech', 'benchmark': 'local-transcription-v1',
                    'synthetic': False, 'warmup': False, 'repetition': repetition, 'status': 'ok',
                    'audio_duration_s': 2, 'elapsed_s': 1, 'scores': metrics.score(ref, hyp), **changes}
        rows = [row('short', 'one', 'wrong'), row('long', 'a b c d e f g h i', 'a b c d e f g h i'),
                row('short', 'one', 'one', 1), row('long', 'a b c d e f g h i', 'a b c d e f g h i', 1),
                row('short', 'one', 'one', -1, warmup=True),
                row('failed', 'x', 'x', status='error', scores=None, elapsed_s=3), row('failed', 'x', 'x', 1)]
        result = metrics.aggregate(rows, planned_tasks=4, repeats=2)
        self.assertEqual(result['corpus']['words']['reference'], 10)
        self.assertEqual(result['corpus']['words']['errors'], 1)
        self.assertEqual(result['corpus']['words']['rate'], .1)
        self.assertEqual((result['quality_tasks'], result['failed_quality_tasks'], result['missing_quality_tasks']), (2, 1, 1))
        self.assertEqual((result['warmup_requests'], result['measured_requests'], result['successful_requests'], result['missing_requests']), (1, 6, 5, 2))
        self.assertEqual(result['timing']['audio_duration_s_total'], 10)
        self.assertEqual(result['timing']['rtf'], .5)

    def test_synthetic_and_absent_timings_remain_null(self):
        row = {'task_id': 'x', 'warmup': False, 'repetition': 0, 'status': 'ok', 'synthetic': True,
               'scores': metrics.score('hello', 'hello'), 'elapsed_s': None, 'audio_duration_s': 1}
        summary = metrics.aggregate([row], planned_tasks=1, repeats=1)
        self.assertIsNone(summary['timing']['rtf'])
        self.assertIsNone(summary['timing']['wall_s_total'])


if __name__ == '__main__':
    unittest.main()
