"""The tool-use model matrix and the example and operator cases generated from it."""
import contextlib
import importlib.util
import io
import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from llm_eval.common import read_json
from llm_eval.core.contracts import identifier
from llm_eval.experiments.code_generation import placement as tiers
from llm_eval.experiments.tool_use import lanes
from llm_eval.experiments.tool_use.client import refused_options
from llm_eval.orchestration.planner import compile_campaign
from llm_eval.reporting.index import origins

ROOT = Path(__file__).resolve().parents[1]
EXPERIMENT = ROOT / 'experiments/tool-use'
EXAMPLES = ROOT / 'configs/examples/tool-use'
HARDWARE = ('raider-windows', 'raider-wsl', 'raider-ubuntu')


def cases_script():
    """scripts/tool_use_cases.py as a module: it is a script, not part of the package."""
    spec = importlib.util.spec_from_file_location('tool_use_cases', ROOT / 'scripts/tool_use_cases.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def quietly(function, *args):
    with contextlib.redirect_stdout(io.StringIO()):
        return function(*args)


def jobs_of(path):
    return compile_campaign(path, ROOT)['jobs']


class MatrixTests(unittest.TestCase):
    def test_every_tier_has_one_primary_and_every_label_a_recorded_origin(self):
        script, matrix = cases_script(), read_json(EXPERIMENT / 'matrix.json')
        self.assertEqual(list(matrix['tiers']), ['small', 'medium', 'large', 'xlarge'])
        self.assertEqual(sorted(model['tier'] for model in matrix['models'] if model.get('primary')),
                         sorted(matrix['tiers']))
        labels = [script.label(model) for model in matrix['models']]
        self.assertEqual(len(labels), len(set(labels)))
        self.assertTrue(set(matrix['protocol_models']) <= set(labels))
        known = origins(ROOT)
        for model in matrix['models']:
            suffixed = [script.label(model) + '-universal'] if model.get('primary') else []
            for name in (model['id'], script.label(model), *suffixed):
                with self.subTest(name=name):
                    identifier(name)
                    self.assertIn(name, known)      # a model without an origin shows as "not recorded"
        reference = matrix['protocol_models'][0]
        self.assertIn(reference + '-nocache', known)

    def test_every_model_file_states_its_evidence_and_whether_it_was_confirmed(self):
        script, matrix = cases_script(), read_json(EXPERIMENT / 'matrix.json')
        evidence = read_json(EXPERIMENT / 'model-evidence.json')['models']
        self.assertEqual(set(evidence), {script.label(model) for model in matrix['models']})
        for name, entries in evidence.items():
            with self.subTest(model=name):
                self.assertTrue(entries)
                for entry in entries:
                    self.assertEqual(set(entry), {'kind', 'claim', 'url', 'read_on', 'status', 'page_sha256'})
                    self.assertIn(entry['kind'], ('result', 'risk', 'none'))
                    self.assertTrue(entry['url'].startswith('https://'))
                    if entry['status'] == 'provisional':
                        self.assertIsNone(entry['page_sha256'])
                    else:      # step B1 of the runbook reads the page again and records it
                        self.assertEqual(entry['status'], 'confirmed')
                        self.assertRegex(entry['page_sha256'], r'^[0-9a-f]{64}$')

    def test_lanes_cover_the_five_servers_and_the_universal_procedure(self):
        harnesses = read_json(EXPERIMENT / 'matrix.json')['harnesses']
        self.assertEqual([h['id'] for h in harnesses],
                         ['llamacpp', 'ik-llamacpp', 'ollama', 'lmstudio', 'koboldcpp', 'koboldcpp-universal'])
        self.assertEqual({h['platform'] for h in harnesses}, set(lanes.PLATFORMS))
        for harness in harnesses:
            self.assertTrue(set(harness.get('extra_args', [])) <= set(lanes.TEMPLATE_FLAGS))
            self.assertEqual(refused_options(harness.get('request_options')), [])
            self.assertNotIn(':11434/', harness['endpoint'])      # the port of an Ollama the owner may run


class ExampleTests(unittest.TestCase):
    def test_checked_in_examples_are_what_the_matrix_generates(self):
        script = cases_script()
        self.assertEqual(quietly(script.main, ['--check']), 0)
        files = script.examples(read_json(EXPERIMENT / 'matrix.json'))
        self.assertEqual(len(files), 50)      # 34 cases, the manifest, three inventories and twelve campaigns
        aliases = read_json(EXPERIMENT / 'experiment.json')['cases']
        self.assertEqual(len(aliases), 36)
        self.assertEqual((aliases['fixture'], aliases['fixture-stress']),
                         ('cases/fixture.json', 'cases/fixture-stress.json'))
        configs = [data['parameters'] for data in files.values() if 'parameters' in data]
        self.assertEqual({c['config']['speculative_decoding'] for c in configs}, {'disabled'})
        self.assertEqual({(c['sampling'], c['temperature'], c['seed']) for c in configs}, {('greedy', 0, 7)})
        self.assertTrue(all(c['save_outputs'] and not c['synthetic'] for c in configs))

    def test_every_os_example_plans(self):
        expected = {'conformance': ('conformance', 6), 'in-vram': ('evaluate', 18),
                    'xlarge': ('evaluate', 6), 'stress': ('evaluate', 4)}
        for hardware in HARDWARE:
            for group, (mode, count) in expected.items():
                with self.subTest(hardware=hardware, group=group):
                    jobs = jobs_of(EXAMPLES / hardware / f'campaign-{group}.json')
                    self.assertEqual(len(jobs), count)
                    self.assertTrue(all(job['status'] == 'planned' and job['mode'] == mode
                                        and job['hardware_config_id'] == hardware for job in jobs))
        in_vram = jobs_of(EXAMPLES / 'raider-windows/campaign-in-vram.json')
        self.assertEqual({job['parameters']['placement']['tier'] for job in in_vram}, set(tiers.IN_VRAM))
        extras = {job['parameters']['identity']['model']:
                  job['parameters']['placement']['launch'].get('extra_args') for job in in_vram
                  if job['parameters']['config']['platform'] == 'koboldcpp'}
        self.assertEqual(extras['qwen35-9b-q4_k_m'], ['--jinjatools'])
        self.assertIsNone(extras['qwen35-9b-q4_k_m-universal'])
        # KoboldCpp alone leaves thinking to the template, where Gemma 4 has it off; the other servers ask for it.
        asked = {job['case_id']: lanes.record(job['parameters'], {})['reasoning'] for job in in_vram}
        self.assertEqual({case: fields for case, fields in asked.items() if fields},
                         {f'koboldcpp-{tier}': {'chat_template_kwargs': {'enable_thinking': True}}
                          for tier in tiers.IN_VRAM})
        # Fifty tools and the reply do not fit the 8,192 tokens of the tasks.
        self.assertEqual({job['parameters']['config']['context_tokens'] for job in in_vram}, {8192})
        checks = jobs_of(EXAMPLES / 'raider-windows/campaign-conformance.json')
        self.assertEqual({job['parameters']['config']['context_tokens'] for job in checks}, {16384})
        stress = jobs_of(EXAMPLES / 'raider-windows/campaign-stress.json')
        self.assertEqual({job['parameters']['config']['context_tokens'] for job in stress}, {16384})
        self.assertEqual({Path(job['parameters']['suite']).name for job in stress}, {'stress-v1.json'})
        self.assertEqual({Path(item['path']).name for job in stress for item in job['input_files']},
                         {'stress-v1.json', 'gold.json'})
        self.assertEqual({(job['parameters']['repeats'], job['parameters']['warmups']) for job in stress}, {(1, 0)})

    def test_example_cases_refuse_to_run_until_their_pins_are_resolved(self):
        from llm_eval.experiments import tool_use as plugin
        for job in jobs_of(EXAMPLES / 'raider-windows/campaign-conformance.json'):
            with self.subTest(case=job['case_id']), tempfile.TemporaryDirectory() as directory:
                with patch('llm_eval.launch.managed_backend',
                           side_effect=AssertionError('an unresolved example starts no backend')):
                    with self.assertRaisesRegex(ValueError, 'placeholders'):
                        plugin.execute(job, Path(directory), ROOT)


class LocalCopyTests(unittest.TestCase):
    def write(self, out):
        pins = {'models': {'qwen38-27b-ud-q4_k_xl': {'model_revision': '1' * 40, 'model_sha256': 'a' * 64,
                                                     'template_sha256': 'b' * 64, 'model_file': 'weights.gguf'}},
                'harnesses': {'llamacpp': {'backend_version': 'b13494'}}}
        path = out / 'pins.json'
        path.write_text(json.dumps(pins), encoding='utf-8')
        script = cases_script()
        self.assertEqual(quietly(script.main, ['--out', str(out / 'copy'), '--hardware-config', 'raider-windows',
                                               '--pins', str(path)]), 0)
        return script, out / 'copy', path

    def test_a_local_copy_holds_the_campaigns_of_the_runbook(self):
        with tempfile.TemporaryDirectory() as directory:
            _, copy, _ = self.write(Path(directory))
            planned = {group: jobs_of(copy / f'campaign-{group}.json')
                       for group in ('conformance', 'pilot', 'primaries', 'others', 'stress')}
            self.assertEqual({group: len(jobs) for group, jobs in planned.items()},
                             {'conformance': 12, 'pilot': 6, 'primaries': 24, 'others': 35, 'stress': 20})
            names = {job['parameters']['identity']['model'] for job in planned['others']}
            self.assertFalse([name for name in names if name.endswith('-universal')])
            cold = [job['parameters'] for job in planned['pilot']
                    if job['parameters']['config'].get('request_options') == {'cache_prompt': False}]
            self.assertEqual(len(cold), 1)
            self.assertEqual(cold[0]['identity'], {'harness': 'llama.cpp', 'model': 'qwen38-27b-ud-q4_k_xl-nocache'})
            pinned = read_json(copy / 'pilot-llamacpp-qwen38-27b-ud-q4_k_xl.json')['parameters']
            self.assertEqual((pinned['config']['backend_version'], pinned['config']['model_sha256'],
                              pinned['placement']['launch']['model_file']), ('b13494', 'a' * 64, 'weights.gguf'))

    def test_an_inventory_that_is_already_there_is_kept(self):
        with tempfile.TemporaryDirectory() as directory:
            script, copy, pins = self.write(Path(directory))
            inventory = read_json(copy / 'inventory.json')
            inventory['targets']['raider']['lock_root'] = 'D:/locks'
            (copy / 'inventory.json').write_text(json.dumps(inventory), encoding='utf-8')
            self.assertEqual(quietly(script.main, ['--out', str(copy), '--hardware-config', 'raider-windows',
                                                   '--pins', str(pins)]), 0)
            self.assertEqual(read_json(copy / 'inventory.json'), inventory)


if __name__ == '__main__':
    unittest.main()
