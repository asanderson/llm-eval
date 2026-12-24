"""The plugin contract, and a managed run against a scripted loopback server in place of a model."""
import contextlib
import json
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from unittest.mock import patch

from llm_eval.common import write_json
from llm_eval.experiments import tool_use as plugin
from llm_eval.experiments.code_generation import placement as tiers
from llm_eval.experiments.tool_use import workload

ROOT = Path(__file__).resolve().parents[1]
SUITE = ROOT / 'experiments/tool-use/workloads/original-v1.json'
GPU_NAME = 'NVIDIA GeForce RTX 5090 Laptop GPU'
GIB = 1024 ** 3
LOG = 'load_tensors: offloaded 41/41 layers to GPU\n'


def lock_of(gib):
    size = int(gib * GIB)
    return {'schema_version': 1, 'source_repo': 'example/model-GGUF', 'source_revision': 'a' * 40, 'precision': 'Q4_K_M',
            'weight_bytes': size, 'files': [{'path': 'model.gguf', 'bytes': size, 'sha256': f'{1:064x}', 'weight': True}]}


class Server(BaseHTTPRequestHandler):
    """Streams OpenAI replies: the preflight call, then the reference trajectory of the task it is shown."""

    turns = {}

    def log_message(self, *args):
        pass

    def do_GET(self):
        self.reply(404, b'')

    def reply(self, status, body, kind='application/json'):
        self.send_response(status)
        self.send_header('Content-Type', kind)
        self.send_header('Content-Length', str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        payload = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        messages = payload['messages']
        user = next(m['content'] for m in messages if m['role'] == 'user')
        if user in self.turns:
            turn = self.turns[user][sum(m['role'] == 'assistant' for m in messages)]
        elif messages[-1]['role'] == 'tool':
            turn = {'answer': 'There are 420.'}
        else:
            turn = {'calls': [{'name': 'get_part', 'arguments': {'part_number': 'P-1001'}}]}
        calls = [{'index': n, 'id': f'c{len(messages)}_{n}', 'type': 'function',
                  'function': {'name': c['name'], 'arguments': json.dumps(c['arguments'])}}
                 for n, c in enumerate(turn.get('calls', ()))]
        delta = {'tool_calls': calls} if calls else {'content': turn['answer']}
        chunks = [{'choices': [{'delta': delta, 'finish_reason': 'tool_calls' if calls else 'stop'}]},
                  {'choices': [], 'usage': {'prompt_tokens': 50, 'completion_tokens': 5}}]
        body = ''.join(f'data: {json.dumps(chunk)}\n\n' for chunk in chunks) + 'data: [DONE]\n\n'
        self.reply(200, body.encode(), 'text/event-stream')


class ContractTest(unittest.TestCase):
    def setUp(self):
        self.fixture = json.loads((ROOT / 'experiments/tool-use/cases/fixture.json').read_text(encoding='utf-8'))
        self.case = dict(self.fixture['parameters'], suite=str(SUITE))

    def test_fixture_validates_and_states_its_inputs(self):
        plugin.validate(self.case, ROOT, 'fixture')
        self.assertEqual([Path(p).name for p in plugin.input_files(self.case, ROOT)],
                         ['original-v1.json', 'gold.json'])
        self.assertEqual(plugin.setup_platforms(self.case, 'fixture'), [])
        self.assertEqual(plugin.host_requirements(self.case, 'evaluate'), {'gpu': True, 'docker': False})
        self.assertFalse(plugin.GENERIC_RANKING)

    def test_the_stress_fixture_passes_every_reference_trajectory(self):
        # A fixture measures no model: a task that fails here fails because of the fixture's own settings.
        stress = json.loads((ROOT / 'experiments/tool-use/cases/fixture-stress.json').read_text(encoding='utf-8'))
        case = dict(stress['parameters'], suite=str(SUITE.parent / 'stress-v1.json'))
        with tempfile.TemporaryDirectory() as output:
            result = plugin.execute({'job_id': 'job-1', 'experiment_id': 'tool-use', 'mode': 'fixture',
                                     'parameters': case}, Path(output), ROOT)
            rows = [json.loads(line) for line in
                    (Path(output) / 'requests.jsonl').read_text(encoding='utf-8').splitlines()]
        self.assertEqual(result['status'], 'succeeded')
        self.assertEqual(len(rows), 132)
        self.assertEqual([(row['task_id'], row['reason_codes']) for row in rows if not row['quality_pass']], [])

    def test_modes_and_synthetic_must_agree(self):
        for case, mode in ((self.case, 'evaluate'), ({**self.case, 'synthetic': False}, 'fixture'),
                           (self.case, 'generate'), ({**self.case, 'placement': {}}, 'fixture'),
                           ({**self.case, 'trial_timeout_s': 0}, 'fixture')):
            with self.assertRaises(ValueError):
                plugin.validate(case, ROOT, mode)


class ManagedTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)
        suite, gold = workload.load(SUITE)
        handler = type('PerTest', (Server,), {'turns': {t['message']: gold[t['id']]['turns'] for t in suite['tasks']}})
        self.server = ThreadingHTTPServer(('127.0.0.1', 0), handler)
        thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        thread.start()
        self.addCleanup(thread.join)
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        write_json(self.dir / 'state.json', {'plan': {'platform': 'llama.cpp', 'os_id': 'ubuntu-26.04-native'},
                                              'python': sys.executable})
        write_json(self.dir / 'model.lock.json', lock_of(4.4))

    def case(self, **changes):
        lock = json.loads((self.dir / 'model.lock.json').read_text(encoding='utf-8'))
        case = {'identity': {'harness': 'llama.cpp', 'model': 'fixture-tools'}, 'suite': str(SUITE),
                'synthetic': False, 'repeats': 1, 'warmups': 0, 'max_output_tokens': 512,
                'config': {'platform': 'llama.cpp', 'protocol': 'openai',
                           'endpoint': f'http://127.0.0.1:{self.server.server_port}/v1/chat/completions',
                           'model_id': 'fixture-tools', 'served_model': 'fixture-tools', 'model_revision': 'a' * 40,
                           'model_sha256': tiers.artifact_identity(lock), 'template_sha256': 'c' * 64,
                           'backend_version': 'protocol-test', 'quantization': 'Q4_K_M', 'context_tokens': 8192,
                           'timeout_s': 5, 'os_id': 'ubuntu-26.04-native', 'hardware_profile': 'msi-raider-18-hx-ai',
                           'placement_notes': 'Protocol fixture server; scripted GPU readings'},
                'installation_state': str(self.dir / 'state.json'),
                'placement': {'tier': 'small', 'artifact_root': str(self.dir / 'model'),
                              'artifact_lock': str(self.dir / 'model.lock.json'),
                              'launch': {'model_file': 'model.gguf', 'gpu_layers': 999}}}
        case.update(changes)
        return case

    def run_case(self, case, mode='evaluate', used=(1000.0, 6200.0), failure=None):
        loaded = []

        def snapshot():
            return [{'index': '0', 'name': GPU_NAME, 'driver_version': '1', 'total_mib': 24463.0,
                     'used_mib': used[1] if loaded else used[0], 'utilization_pct': 0.0, 'power_w': None,
                     'temperature_c': None, 'sm_clock_mhz': None}]

        @contextlib.contextmanager
        def backend(config, state, workdir):
            workdir.mkdir(parents=True)
            (workdir / 'backend.log').write_text(LOG, encoding='utf-8')
            if failure:
                raise failure
            config['backend_pid'] = 4242
            loaded.append(True)
            try:
                yield
            finally:
                loaded.clear()
        job = {'job_id': 'job-1', 'experiment_id': 'tool-use', 'mode': mode, 'parameters': case}
        self.out = self.dir / mode
        with patch('llm_eval.telemetry.gpu_snapshot', side_effect=snapshot), \
                patch('llm_eval.launch.managed_backend', side_effect=backend), \
                patch('llm_eval.artifacts.verify_artifact', return_value=1):
            return plugin.execute(job, self.out, ROOT)

    def read(self, name):
        text = (self.out / name).read_text(encoding='utf-8')
        return [json.loads(line) for line in text.splitlines()] if name.endswith('jsonl') else json.loads(text)

    def test_evaluate_runs_the_suite_and_records_placement_and_lane(self):
        result = self.run_case(self.case())
        self.assertEqual((result['status'], result.get('reason'), result['requests']), ('succeeded', None, 48))
        self.assertEqual(result['placement']['verdict'], 'in_vram')
        self.assertTrue(all(row['quality_pass'] for row in self.read('requests.jsonl')))
        metadata = self.read('metadata.json')
        self.assertEqual((metadata['lane_verdict'], metadata['lane']['server']), ('qualified', {'unavailable': True}))
        self.assertEqual(metadata['preflight'], {'C1': 'pass', 'C2': 'pass', 'C5': 'pass'})

    def test_conformance_records_every_check(self):
        result = self.run_case(self.case(), mode='conformance')
        self.assertEqual((result['status'], result['requests']), ('succeeded', 22))
        rows = self.read('requests.jsonl')
        self.assertEqual([row['task_id'] for row in rows][:2], ['C1', 'C2'])
        self.assertFalse(any(row['quality_check_applicable'] for row in rows))

    def test_a_server_that_never_starts_keeps_the_planned_tasks(self):
        result = self.run_case(self.case(), failure=RuntimeError('exited'))
        self.assertEqual((result['status'], result['requests']), ('failed', 0))
        self.assertEqual(len(self.read('metadata.json')['planned_tasks']), 48)
        self.assertEqual(self.read('requests.jsonl'), [])

    def test_placeholders_and_ollama_overrides_stop_before_the_server(self):
        case = self.case()
        case['config']['backend_version'] = 'REPLACE_WITH_EXACT_BACKEND_VERSION'
        with self.assertRaisesRegex(ValueError, 'placeholders'):
            self.run_case(case)
        case = self.case(identity={'harness': 'ollama', 'model': 'fixture-tools'})
        case['config'].update(platform='ollama', protocol='ollama',
                              endpoint=f'http://127.0.0.1:{self.server.server_port}/api/chat')
        with patch.dict('os.environ', {'OLLAMA_CONTEXT_LENGTH': '2048'}):
            with self.assertRaisesRegex(ValueError, 'OLLAMA_CONTEXT_LENGTH'):
                self.run_case(case)


if __name__ == '__main__':
    unittest.main()
