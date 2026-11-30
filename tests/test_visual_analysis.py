"""Visual tasks retain their images, temporal order, and failed-request denominators."""
import base64
import binascii
import copy
import gzip
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import struct
import sys
import tempfile
import threading
import tracemalloc
import unittest
import zlib
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from unittest.mock import patch

from llm_eval.common import read_json, write_json
from llm_eval.experiments import get_experiment, registered
from llm_eval.orchestration.planner import compile_campaign

ROOT = Path(__file__).resolve().parents[1]
WORKLOAD = ROOT / 'experiments/visual-analysis/workloads/original-v1.json'
EXAMPLES = ROOT / 'configs/examples/visual-analysis'


def png_chunk(kind, data):
    return (struct.pack('>I', len(data)) + kind + data +
            struct.pack('>I', binascii.crc32(kind + data) & 0xffffffff))


def png_header(width=1, height=1, depth=8, color=2, compression=0, filtering=0, interlace=0):
    return png_chunk(b'IHDR', struct.pack('>IIBBBBB', width, height, depth, color, compression, filtering, interlace))


class VisualTests(unittest.TestCase):
    def setUp(self):
        self.assertTrue(registered('visual-analysis'), 'visual-analysis plugin is not registered')
        self.plugin = get_experiment('visual-analysis')
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.directory = Path(self.temporary.name)

    def suite_copy(self):
        dest = self.directory / 'workloads'
        shutil.copytree(WORKLOAD.parent, dest)
        return dest / WORKLOAD.name

    def case(self, suite=WORKLOAD):
        return {'suite': str(suite), 'identity': {'harness': 'fixture', 'model': 'original-fixture'},
                'synthetic': True, 'repeats': 2, 'warmups': 1, 'max_output_tokens': 128}

    def test_original_assets_are_valid_and_all_dependencies_are_pinned(self):
        suite = self.plugin.load_suite(WORKLOAD)
        self.assertEqual({t['category'] for t in suite['tasks']},
                         {'counting', 'spatial', 'chart', 'ocr', 'sequence'})
        self.assertEqual(suite['provenance']['origin'], 'original-generated')
        pins = self.plugin.input_files(self.case(), ROOT, 'fixture')
        for task in suite['tasks']:
            for frame in task['frames']:
                path = WORKLOAD.parent / frame['file']
                self.assertIn(str(path.resolve()), pins)
                self.assertEqual(hashlib.sha256(path.read_bytes()).hexdigest(), frame['sha256'])
        self.assertEqual(len(pins), len(set(pins)))

    def test_generator_reproduces_committed_original_assets(self):
        output = self.directory / 'generated'
        result = subprocess.run([sys.executable, str(ROOT / 'scripts/generate_visual_fixtures.py'),
                                 '--output', str(output)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        for path in WORKLOAD.parent.rglob('*'):
            if path.is_file():
                self.assertEqual(path.read_bytes(), (output / path.relative_to(WORKLOAD.parent)).read_bytes())

    def test_modified_image_fails_validation(self):
        suite_path = self.suite_copy()
        suite = read_json(suite_path)
        image = suite_path.parent / suite['tasks'][0]['frames'][0]['file']
        image.write_bytes(image.read_bytes() + b'changed')
        with self.assertRaisesRegex(ValueError, 'asset|Asset|hash|bytes'):
            self.plugin.load_suite(suite_path)

    def test_asset_path_cannot_escape_or_be_symlink(self):
        suite_path = self.suite_copy()
        original = read_json(suite_path)
        for spelling in ('../outside.png', '/absolute.png', 'C:\\asset.png', 'assets\\scene.png'):
            suite = copy.deepcopy(original)
            suite['tasks'][0]['frames'][0]['file'] = spelling
            write_json(suite_path, suite)
            with self.subTest(path=spelling), self.assertRaises(ValueError):
                self.plugin.load_suite(suite_path)
        write_json(suite_path, original)
        image = suite_path.parent / original['tasks'][0]['frames'][0]['file']
        outside = self.directory / 'outside.png'
        outside.write_bytes(image.read_bytes())
        image.unlink()
        try:
            image.symlink_to(outside)
        except OSError:
            self.skipTest('Symlinks unavailable on this host')
        with self.assertRaises(ValueError):
            self.plugin.load_suite(suite_path)

    def test_declared_png_dimensions_and_mime_are_checked(self):
        suite_path = self.suite_copy()
        original = read_json(suite_path)
        for field, value in [('width', 1), ('mime', 'image/jpeg'), ('bytes', 1)]:
            suite = copy.deepcopy(original)
            suite['tasks'][0]['frames'][0][field] = value
            write_json(suite_path, suite)
            with self.subTest(field=field), self.assertRaises(ValueError):
                self.plugin.load_suite(suite_path)

    def checked_png(self, chunks, width=1, height=1):
        from llm_eval.experiments.visual_analysis.workload import image_bytes
        raw = b'\x89PNG\r\n\x1a\n' + b''.join(chunks)
        (self.directory / 'input.png').write_bytes(raw)
        frame = {'file': 'input.png', 'sha256': hashlib.sha256(raw).hexdigest(), 'bytes': len(raw),
                 'mime': 'image/png', 'width': width, 'height': height, 'timestamp_ms': 0}
        return image_bytes(self.directory, frame)

    def test_png_rejects_duplicate_and_late_headers(self):
        data = png_chunk(b'IDAT', zlib.compress(b'\x00\x11\x22\x33'))
        end = png_chunk(b'IEND', b'')
        for chunks in ([png_header(), png_header(5000, 5000), data, end],
                       [png_header(), data, png_header(5000, 5000), end],
                       [png_header(), png_header(), data, end],
                       [data, png_header(), end]):
            with self.subTest(chunks=[c[4:8] for c in chunks]), self.assertRaisesRegex(ValueError, 'PNG'):
                self.checked_png(chunks)

    def test_png_rejects_unsupported_encoding_fields(self):
        for change in ({'color': 255}, {'color': 0}, {'color': 3}, {'color': 4}, {'depth': 16},
                       {'depth': 1}, {'compression': 1}, {'filtering': 1}, {'interlace': 1}):
            chunks = [png_header(**change), png_chunk(b'IDAT', zlib.compress(b'\x00\x11\x22\x33')),
                      png_chunk(b'IEND', b'')]
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, 'PNG'):
                self.checked_png(chunks)

    def test_png_rejects_invalid_compression_and_scanline_data(self):
        valid = zlib.compress(b'\x00\x11\x22\x33')
        cases = {'empty-idat': b'', 'not-zlib': b'not zlib', 'empty-image': zlib.compress(b''),
                 'short-row': zlib.compress(b'\x00\x11\x22'), 'long-row': zlib.compress(b'\x00\x11\x22\x33\x44'),
                 'invalid-filter': zlib.compress(b'\x05\x11\x22\x33'), 'truncated-stream': valid[:-1],
                 'trailing-stream-data': valid + b'extra', 'second-stream': valid + valid}
        for name, compressed in cases.items():
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, 'PNG'):
                self.checked_png([png_header(), png_chunk(b'IDAT', compressed), png_chunk(b'IEND', b'')])

    def test_png_decompression_stops_at_declared_image_size(self):
        chunks = [png_header(), png_chunk(b'IDAT', zlib.compress(b'\x00' * (8 * 1024 * 1024))),
                  png_chunk(b'IEND', b'')]
        tracemalloc.start()
        try:
            with self.assertRaisesRegex(ValueError, 'PNG'):
                self.checked_png(chunks)
            _, peak = tracemalloc.get_traced_memory()
        finally:
            tracemalloc.stop()
        self.assertLess(peak, 1024 * 1024, 'A 1-pixel PNG must not inflate an 8 MiB payload before rejecting it')

    def test_png_subset_rejects_extra_chunks_and_bad_ordering(self):
        compressed = zlib.compress(b'\x00\x11\x22\x33')
        first = png_chunk(b'IDAT', compressed[:3])
        last = png_chunk(b'IDAT', compressed[3:])
        end = png_chunk(b'IEND', b'')
        for chunks in ([png_header(), end],
                       [png_header(), first, png_chunk(b'tEXt', b'key\x00value'), last, end],
                       [png_header(), png_chunk(b'PLTE', b'\x00\x00\x00'), first, last, end],
                       [png_header(), png_chunk(b'acTL', struct.pack('>II', 1, 0)), first, last, end],
                       [png_header(), first, last, end, end]):
            with self.subTest(chunks=[c[4:8] for c in chunks]), self.assertRaisesRegex(ValueError, 'PNG'):
                self.checked_png(chunks)

    def test_png_subset_accepts_rgb_rgba_filters_and_split_idat(self):
        for color, pixels in ((2, b'\x11\x22\x33'), (6, b'\x11\x22\x33\xff')):
            # All five PNG filter byte values are valid; values need not be unfiltered
            # to verify the exact bounded scanline length and encoding contract.
            compressed = zlib.compress(b''.join(bytes([kind]) + pixels for kind in range(5)))
            chunks = [png_header(height=5, color=color), png_chunk(b'IDAT', compressed[:1]),
                      png_chunk(b'IDAT', b''), png_chunk(b'IDAT', compressed[1:]), png_chunk(b'IEND', b'')]
            with self.subTest(color=color):
                self.assertEqual(self.checked_png(chunks, height=5), b'\x89PNG\r\n\x1a\n' + b''.join(chunks))

    def test_sequence_requires_strict_timestamp_order(self):
        suite_path = self.suite_copy()
        original = read_json(suite_path)
        for value in (0, -1, True, 1.5):
            suite = copy.deepcopy(original)
            sequence = next(t for t in suite['tasks'] if t['kind'] == 'sequence')
            sequence['frames'][1]['timestamp_ms'] = value
            write_json(suite_path, suite)
            with self.subTest(value=value), self.assertRaises(ValueError):
                self.plugin.load_suite(suite_path)

    def test_duplicate_task_and_gold_with_empty_fields_are_rejected(self):
        suite_path = self.suite_copy()
        original = read_json(suite_path)
        for mutation in ('duplicate', 'empty-gold', 'wrong-kind'):
            suite = copy.deepcopy(original)
            if mutation == 'duplicate':
                suite['tasks'].append(suite['tasks'][0])
            elif mutation == 'empty-gold':
                suite['tasks'][0]['expected'] = {}
            else:
                suite['tasks'][0]['kind'] = 'video'
            write_json(suite_path, suite)
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                self.plugin.load_suite(suite_path)

    def test_strict_scoring_preserves_denominators(self):
        task = {'id': 'example', 'category': 'counting', 'kind': 'image', 'frames': [],
                'expected': {'red': 3, 'blue': 2}}
        for text, valid, correct, exact in [
            ('{"red":3,"blue":2}', True, 2, True),
            ('{"red":3,"blue":1}', True, 1, False),
            ('{"red":3}', False, 1, False),
            ('{"red":3,"blue":2,"extra":0}', False, 2, False),
            ('{"red":true,"blue":2}', False, 1, False),
            ('{"red":3.0,"blue":2}', False, 1, False),
            ('{"red":0,"red":3,"blue":2}', False, 0, False),
            ('{"red":NaN,"blue":2}', False, 0, False),
            ('```json\n{"red":3,"blue":2}\n```', False, 0, False),
            (None, False, 0, False),
        ]:
            row = self.plugin.score(text, task)
            with self.subTest(text=text):
                self.assertEqual(row['visual_format_valid'], valid)
                self.assertEqual(row['visual_correct_fields'], correct)
                self.assertEqual(row['visual_expected_fields'], 2)
                self.assertEqual(row['quality_pass'], exact)
                self.assertEqual(row['quality'], correct / 2)

    def test_ollama_messages_carry_image_bytes_without_gold(self):
        task = self.plugin.load_suite(WORKLOAD)['tasks'][0]
        case = self.case()
        case['config'] = {'protocol': 'ollama'}
        messages = self.plugin.messages(task, case)
        user = messages[-1]
        self.assertEqual(user['role'], 'user')
        self.assertIsInstance(user['content'], str)
        self.assertEqual(base64.b64decode(user['images'][0]),
                         (WORKLOAD.parent / task['frames'][0]['file']).read_bytes())
        self.assertNotIn(json.dumps(task['expected']), json.dumps(messages))

    def test_lmstudio_sequence_preserves_interleaved_timestamps(self):
        task = next(t for t in self.plugin.load_suite(WORKLOAD)['tasks'] if t['kind'] == 'sequence')
        case = self.case()
        case['config'] = {'protocol': 'openai'}
        content = self.plugin.messages(task, case)[-1]['content']
        images = [part for part in content if part['type'] == 'image_url']
        self.assertEqual(len(images), 3)
        for frame, part in zip(task['frames'], images):
            self.assertTrue(part['image_url']['url'].startswith('data:image/png;base64,'))
            self.assertEqual(base64.b64decode(part['image_url']['url'].split(',', 1)[1]),
                             (WORKLOAD.parent / frame['file']).read_bytes())
        labels = [p['text'] for p in content if p['type'] == 'text']
        self.assertIn('Frame 1 at 0 ms', labels)
        self.assertIn('Frame 2 at 1000 ms', labels)
        self.assertIn('Frame 3 at 2000 ms', labels)

    def test_report_counts_failed_first_repetition_and_excludes_warmups(self):
        from llm_eval.experiments.visual_analysis.metrics import visual_metrics
        rows = [
            {'task_id': 'a', 'category': 'counting', 'repetition': 0, 'warmup': True,
             'status': 'ok', 'quality_pass': True, 'visual_correct_fields': 2, 'visual_expected_fields': 2,
             'visual_format_valid': True, 'elapsed_s': 999},
            {'task_id': 'a', 'category': 'counting', 'repetition': 1, 'warmup': False,
             'status': 'error', 'quality_pass': False, 'visual_correct_fields': 0, 'visual_expected_fields': 2,
             'visual_format_valid': False, 'elapsed_s': 8},
            {'task_id': 'a', 'category': 'counting', 'repetition': 2, 'warmup': False,
             'status': 'ok', 'quality_pass': True, 'visual_correct_fields': 2, 'visual_expected_fields': 2,
             'visual_format_valid': True, 'elapsed_s': 2},
            {'task_id': 'b', 'category': 'ocr', 'repetition': 1, 'warmup': False,
             'status': 'ok', 'quality_pass': True, 'visual_correct_fields': 1, 'visual_expected_fields': 1,
             'visual_format_valid': True, 'elapsed_s': 4},
        ]
        metric = visual_metrics(rows)
        self.assertEqual(metric['unique_tasks'], 2)
        self.assertEqual(metric['measured_requests'], 3)
        self.assertEqual(metric['task_accuracy'], .5)
        self.assertEqual(metric['field_accuracy'], 1 / 3)
        self.assertEqual(metric['format_valid_rate'], .5)
        self.assertEqual(metric['request_status'], {'error': 1, 'ok': 2})
        self.assertEqual(metric['timing_all_measured_repetitions']['elapsed_s']['p50'], 3)
        self.assertEqual(metric['timing_all_measured_repetitions']['elapsed_s']['requests'], 2)

    def test_report_uses_only_latest_attempt(self):
        from llm_eval.experiments.visual_analysis.metrics import report_supplement
        correct = {'task_id': 'a', 'category': 'ocr', 'benchmark': 'visual', 'status': 'ok',
                   'quality_pass': True, 'visual_correct_fields': 1, 'visual_expected_fields': 1,
                   'visual_format_valid': True, 'repetition': 0, 'warmup': False}
        bad = {**correct, 'quality_pass': False, 'visual_correct_fields': 0}
        rows = [{'job_id': 'job', 'record_type': 'request', 'latest_attempt': False, 'data': correct},
                {'job_id': 'job', 'record_type': 'request', 'latest_attempt': True, 'data': bad}]
        data, markdown = report_supplement(rows)
        self.assertEqual(data[0]['task_accuracy'], 0)
        self.assertEqual(data[0]['unique_tasks'], 1)
        self.assertIn('visual-analysis-summary.json', markdown)

    def test_report_keeps_planned_tasks_with_no_measured_request(self):
        from llm_eval.experiments.visual_analysis.metrics import report_supplement
        complete = {'task_id': 'a', 'category': 'ocr', 'benchmark': 'visual', 'status': 'ok',
                    'quality_pass': True, 'visual_correct_fields': 1, 'visual_expected_fields': 1,
                    'visual_format_valid': True, 'repetition': 0, 'warmup': False, 'synthetic': True}
        missing = {'task_id': 'b', 'category': 'counting', 'quality_pass': False,
                   'visual_correct_fields': 0, 'visual_expected_fields': 2, 'visual_format_valid': False}
        records = [
            {'job_id': 'job', 'record_type': 'metadata', 'source_file': 'metadata.json', 'latest_attempt': True,
             'data': {'benchmark': 'visual', 'synthetic': True, 'measured_requests': 4,
                      'planned_tasks': [complete, missing]}},
            {'job_id': 'job', 'record_type': 'request', 'latest_attempt': True, 'data': complete},
        ]
        data, _ = report_supplement(records)
        self.assertEqual(data[0]['unique_tasks'], 2)
        self.assertEqual(data[0]['missing_tasks'], 1)
        self.assertEqual(data[0]['task_accuracy'], .5)
        self.assertEqual(data[0]['field_accuracy'], 1 / 3)
        self.assertEqual(data[0]['first_request_status'], {'ok': 1, 'missing': 1})
        self.assertEqual(data[0]['planned_measured_requests'], 4)
        self.assertEqual(data[0]['measured_requests'], 1)
        empty, _ = report_supplement(records[:1])
        self.assertEqual(empty[0]['unique_tasks'], 2)
        self.assertEqual(empty[0]['task_accuracy'], 0)
        self.assertTrue(empty[0]['synthetic'])

    def test_fixture_execution_keeps_backend_measurements_unavailable(self):
        job = {'job_id': 'fixture', 'experiment_id': 'visual-analysis', 'mode': 'fixture', 'parameters': self.case()}
        result = self.plugin.execute(job, self.directory / 'attempt', ROOT)
        self.assertEqual(result['status'], 'succeeded')
        rows = [json.loads(line) for line in (self.directory / 'attempt/requests.jsonl').read_text().splitlines()]
        self.assertEqual(len(rows), 15)
        self.assertEqual(sum(r['warmup'] for r in rows), 5)
        self.assertTrue(all(r['synthetic'] and r['quality_pass'] for r in rows))
        for row in rows:
            for key in ('elapsed_s', 'first_output_s', 'prompt_tokens', 'completion_tokens', 'output_tokens_per_wall_second'):
                self.assertIsNone(row.get(key))
            self.assertNotIn('output', row)
            self.assertTrue(row['visual_frames'])
        raw = (self.directory / 'attempt/requests.jsonl').read_text()
        self.assertNotIn('base64,', raw)
        self.assertNotIn('iVBORw0K', raw)

    def test_invalid_mode_or_fixture_label_is_refused(self):
        for mode, synthetic in [('fixture', False), ('evaluate', True), ('video', True)]:
            case = self.case()
            case['synthetic'] = synthetic
            with self.subTest(mode=mode), self.assertRaises(ValueError):
                self.plugin.validate(case, ROOT, mode)

    def test_measured_visual_case_requires_encoder_provenance(self):
        path = EXAMPLES / 'raider-ubuntu/campaign.json'
        self.assertTrue(path.exists(), 'visual campaign example is missing')
        case = compile_campaign(path, ROOT)['jobs'][0]['parameters']
        del case['vision']
        with self.assertRaisesRegex(ValueError, 'vision|encoder'):
            self.plugin.validate(case, ROOT, 'evaluate')

    def test_every_example_plans_with_asset_pins_and_publication_disabled(self):
        paths = [EXAMPLES / 'fixture-campaign.json',
                 *(EXAMPLES / f'raider-{os}' / filename for os in ('windows', 'wsl', 'ubuntu')
                   for filename in ('campaign.json', 'lmstudio-campaign.json'))]
        for path in paths:
            self.assertTrue(path.exists(), 'visual campaign example is missing')
            plan = compile_campaign(path, ROOT)
            with self.subTest(path=path):
                self.assertEqual(plan['reporting']['publish']['mode'], 'none')
                self.assertEqual(plan['execution']['max_parallel_jobs'], 1)
                for job in plan['jobs']:
                    media = [f for f in job['input_files'] if f['path'].endswith('.png')]
                    self.assertEqual(len(media), 7)
                    self.assertEqual(job['resources'], ['raider'])
                    self.assertEqual(self.plugin.setup_platforms(job['parameters'], job['mode']), [])

    def test_placeholder_live_case_stops_before_request(self):
        path = EXAMPLES / 'raider-ubuntu/campaign.json'
        self.assertTrue(path.exists(), 'visual campaign example is missing')
        job = compile_campaign(path, ROOT)['jobs'][0]
        with self.assertRaises(ValueError):
            self.plugin.execute(job, self.directory / 'attempt', ROOT)
        request_file = self.directory / 'attempt/requests.jsonl'
        self.assertTrue(not request_file.exists() or request_file.read_text() == '')

    def test_fixture_campaign_worker_builds_sanitized_report(self):
        from llm_eval.orchestration.scheduler import initialize, run_campaign
        from llm_eval.reporting.publish import validate_bundle
        source = EXAMPLES / 'fixture-campaign.json'
        self.assertTrue(source.exists(), 'visual fixture campaign is missing')
        campaign = read_json(source)
        inventory = read_json(EXAMPLES / campaign['inventory'])
        inventory['targets']['raider']['lock_root'] = str(self.directory / 'worker-locks')
        write_json(self.directory / 'inventory.json', inventory)
        campaign['inventory'] = 'inventory.json'
        write_json(self.directory / 'campaign.json', campaign)
        plan = compile_campaign(self.directory / 'campaign.json', ROOT)
        with patch('llm_eval.orchestration.resources.lock_root', return_value=self.directory / 'coordinator-locks'):
            directory = initialize(plan, self.directory / 'runs')
            self.assertEqual(run_campaign(directory), 0)
        state = read_json(directory / 'campaign.json')
        receipt = next(iter(state['reports'].values()))
        self.assertEqual(receipt['status'], 'generated')
        report = directory / receipt['report']
        spec, manifest, _ = validate_bundle(report)
        dest = report / 'bundle' / spec['report_path']
        detail = read_json(dest / 'visual-analysis-summary.json')[0]
        self.assertEqual(detail['unique_tasks'], 5)
        self.assertEqual(detail['task_accuracy'], 1)
        self.assertTrue(detail['synthetic'])
        self.assertIsNone(detail['timing_all_measured_repetitions']['elapsed_s']['p50'])
        self.assertTrue(manifest['synthetic'])
        self.assertTrue(any(name.endswith('visual-analysis-summary.json') for name in manifest['files']))
        raw = gzip.decompress((dest / 'raw/measurements.jsonl.gz').read_bytes()).decode()
        self.assertNotIn('data:image/png', raw)
        self.assertNotIn('iVBORw0K', raw)
        self.assertIn('visual_frames', raw)

    def test_live_loopback_protocols_send_real_image_payloads_and_record_errors(self):
        suite_path = self.suite_copy()
        suite = read_json(suite_path)
        suite['tasks'] = [suite['tasks'][0]]
        write_json(suite_path, suite)

        class Handler(BaseHTTPRequestHandler):
            protocol_version = 'HTTP/1.1'

            def log_message(self, *args):
                pass

            def do_POST(self):
                payload = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
                self.server.payloads.append(payload)
                if len(self.server.payloads) == 2:
                    self.send_response(503)
                    self.send_header('Content-Length', '0')
                    self.end_headers()
                    return
                self.send_response(200)
                self.send_header('Content-Type', 'text/event-stream')
                self.send_header('Connection', 'close')
                self.end_headers()
                answer = '{"red_circles":3,"blue_squares":2}'
                if self.server.protocol == 'ollama':
                    events = [{'message': {'content': answer}}, {'done': True, 'done_reason': 'stop',
                              'prompt_eval_count': 40, 'eval_count': 12}]
                    body = ''.join(json.dumps(e) + '\n' for e in events)
                else:
                    events = [{'choices': [{'delta': {'content': answer}}]},
                              {'choices': [{'delta': {}, 'finish_reason': 'stop'}],
                               'usage': {'prompt_tokens': 40, 'completion_tokens': 12}}]
                    body = ''.join('data: ' + json.dumps(e) + '\n\n' for e in events) + 'data: [DONE]\n\n'
                self.wfile.write(body.encode())
                self.close_connection = True

        for protocol, platform in [('ollama', 'ollama'), ('openai', 'lmstudio')]:
            with self.subTest(protocol=protocol):
                server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
                server.payloads, server.protocol = [], protocol
                thread = threading.Thread(target=server.serve_forever, daemon=True)
                thread.start()
                try:
                    case = self.case(suite_path)
                    case.update(synthetic=False, warmups=0,
                                identity={'harness': platform, 'model': 'fixture-vision'})
                    case['vision'] = {'encoder': 'integrated', 'projector_sha256': None,
                                      'preprocessing_notes': 'Protocol fixture; PNG bytes sent unchanged'}
                    case['config'] = {'platform': platform, 'protocol': protocol,
                        'endpoint': f'http://127.0.0.1:{server.server_port}/' + ('api/chat' if protocol == 'ollama' else 'v1/chat/completions'),
                        'model_id': 'fixture-vision', 'served_model': 'fixture-vision', 'model_revision': 'a' * 40,
                        'model_sha256': 'b' * 64, 'template_sha256': 'c' * 64, 'backend_version': 'protocol-test',
                        'quantization': 'Q4_K_M', 'context_tokens': 4096, 'timeout_s': 5,
                        'placement_notes': 'Protocol fixture server only; no GPU measurement'}
                    job = {'job_id': protocol, 'experiment_id': 'visual-analysis', 'mode': 'evaluate', 'parameters': case}
                    output = self.directory / protocol
                    result = self.plugin.execute(job, output, ROOT)
                    self.assertEqual(result['status'], 'failed')
                    rows = [json.loads(line) for line in (output / 'requests.jsonl').read_text().splitlines()]
                    self.assertEqual([row['status'] for row in rows], ['ok', 'error'])
                    self.assertEqual(rows[0]['completion_tokens'], 12)
                    self.assertGreater(rows[0]['elapsed_s'], 0)
                    self.assertEqual(rows[1]['visual_correct_fields'], 0)
                    self.assertEqual(rows[1]['visual_expected_fields'], 2)
                    self.assertFalse(rows[1]['quality_pass'])
                    user = server.payloads[0]['messages'][-1]
                    encoded = user['images'][0] if protocol == 'ollama' else user['content'][-1]['image_url']['url'].split(',', 1)[1]
                    self.assertEqual(base64.b64decode(encoded),
                                     (suite_path.parent / suite['tasks'][0]['frames'][0]['file']).read_bytes())
                finally:
                    server.shutdown()
                    server.server_close()
                    thread.join()


if __name__ == '__main__':
    unittest.main()
