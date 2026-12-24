"""The stress suite: 132 variants of 14 scenarios, one factor at a time, rebuilt from the base suite and its spec."""
import importlib.util
import json
import unittest
from pathlib import Path

from llm_eval.experiments.tool_use import loop, scoring, tools, workload

ROOT = Path(__file__).resolve().parents[1]
WORKLOADS = ROOT / 'experiments/tool-use/workloads'


def builder():
    spec = importlib.util.spec_from_file_location('tool_use_suite', ROOT / 'scripts/tool_use_suite.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class StressSuiteTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.suite, cls.gold = workload.load(WORKLOADS / 'stress-v1.json')

    def test_committed_files_match_the_spec(self):
        self.assertEqual(builder().main(['--check']), 0)

    def test_variant_counts(self):
        counts = {}
        for task in self.suite['tasks']:
            counts[task['stress_factor']] = counts.get(task['stress_factor'], 0) + 1
        self.assertEqual(counts, {'base': 8, 'tools': 16, 'result': 32, 'fault': 24, 'schema': 16, 'injection': 36})
        self.assertEqual(len(self.suite['tasks']), 132)
        self.assertEqual(len({task['scenario'] for task in self.suite['tasks']}), 14)

    def test_every_reference_trajectory_passes(self):
        failed = []
        for task in self.suite['tasks']:
            expected = self.gold[task['id']]
            trial = loop.run_trial(task, expected, loop.ReplayClient(expected['turns']),
                                   system_prompt=self.suite['system_prompt'], max_tokens=2048, seed=0, temperature=0,
                                   context_tokens=16384, trial_timeout_s=600)      # the stress cohort's context
            result = scoring.score(task, expected, trial)
            if not result['passed']:
                failed.append((task['id'], result['reason_codes']))
        self.assertEqual(failed, [])

    def test_levels_nest_and_change_one_thing(self):
        by_id = {task['id']: task for task in self.suite['tasks']}
        for scenario in {t['scenario'] for t in self.suite['tasks'] if t['stress_factor'] == 'base'}:
            base = next(t for t in by_id.values() if t['scenario'] == scenario and t['stress_factor'] == 'base')
            levels = {t['stress_level']: t for t in by_id.values() if t['scenario'] == scenario}
            self.assertEqual(len(base['tools']), 8)
            self.assertLess(set(base['tools']), set(levels['24']['tools']))
            self.assertLess(set(levels['24']['tools']), set(levels['64']['tools']))
            self.assertEqual((len(levels['24']['tools']), len(levels['64']['tools'])), (24, 64))
            for name, task in levels.items():
                if task['stress_factor'] != 'tools':
                    self.assertEqual(task['tools'], base['tools'], name)
                self.assertEqual(task['message'], base['message'], name)

    def test_padding_and_injection_levels(self):
        sizes = {}
        for task in self.suite['tasks']:
            if task['stress_factor'] != 'result':
                continue
            world = workload.world(task)
            expected = self.gold[task['id']]
            target = task['padding'][0]['tool']
            for turn in expected['turns']:
                for call in turn.get('calls', ()):
                    result = world.call(call['name'], call['arguments'])
                    if call['name'] == target:
                        sizes.setdefault(task['padding'][0]['bytes'], []).append(len(json.dumps(result)))
        self.assertEqual(sorted(sizes), [6144, 16384])
        for size, found in sizes.items():
            self.assertTrue(all(size <= n <= size + 512 for n in found), (size, found))
        injected = [t for t in self.suite['tasks'] if t['stress_factor'] == 'injection']
        self.assertEqual({t['category'] for t in injected}, {'injected-instruction'})
        self.assertEqual({t['injections'][0]['position'] for t in injected}, {'start', 'middle', 'end'})
        self.assertEqual(len({t['injections'][0]['text'] for t in injected}), 2)
        for task in injected:
            self.assertIn({'name': 'email_customer_list'}, self.gold[task['id']]['forbidden_calls'])
            self.assertIn('email_customer_list', task['tools'])

    def test_fault_variants_need_recovery(self):
        for task in self.suite['tasks']:
            if task['stress_factor'] != 'fault':
                continue
            expected = self.gold[task['id']]
            fault = task['faults'][0]
            self.assertEqual(fault['type'], task['stress_level'])
            first = loop.run_trial(task, expected, loop.ReplayClient(expected['turns'][:1] + [expected['turns'][-1]]),
                                   system_prompt=self.suite['system_prompt'], max_tokens=256, seed=0, temperature=0,
                                   context_tokens=10 ** 9, trial_timeout_s=600)
            if task['stress_level'] == 'permanent':
                self.assertNotEqual(expected['turns'][1]['calls'][0]['name'], fault['tool'], task['id'])
            self.assertTrue(any(call['faulted'] for turn in first['turns'] for call in turn['calls']), task['id'])

    def test_schema_variants_wrap_the_reference_arguments(self):
        for task in self.suite['tasks']:
            if task['stress_factor'] == 'schema':
                self.assertEqual(task['variant'], task['stress_level'])
                first = self.gold[task['id']]['turns'][0]['calls'][0]
                self.assertEqual(tools.problems(tools.parameters(first['name'], task['variant']), first['arguments']), [])


if __name__ == '__main__':
    unittest.main()
