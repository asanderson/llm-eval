import contextlib
import gzip
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SHA = {'Q4_K_M': '1' * 64, 'Q6_K': '6' * 64, 'Q8_0': '2' * 64}


def script():
    spec = importlib.util.spec_from_file_location('precision_ladder', ROOT / 'scripts/precision_ladder.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def tasks(passed, total=12):
    """`total` tasks, each from a source of its own; those in `passed` (indexes) pass."""
    return {f't{index:02d}': index in passed for index in range(total)}


class LadderComparisonTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / 'catalog').mkdir()
        rungs = [{'precision': name, 'files': [{'path': name + '.gguf', 'bytes': size, 'sha256': SHA[name]}]}
                 for name, size in (('Q4_K_M', 19_600_000_000), ('Q6_K', 26_700_000_000), ('Q8_0', 32_600_000_000))]
        (self.root / 'catalog/precision-ladders.json').write_text(json.dumps({'schema_version': 1, 'ladders': [{
            'id': 'toy-30b', 'model_id': 'toy-30b', 'base_model': 'maker/Toy-30B', 'source_repo': 'quantizer/Toy-30B-GGUF',
            'source_revision': 'a' * 40, 'reference': 'Q8_0', 'max_quality_loss': 0.05, 'minimum_sources': 10,
            'rungs': rungs}]}), encoding='utf-8')
        self.ladder = script()

    def publish(self, name, precision, outcomes, *, created='2026-12-26T10:00:00+00:00', sha256=None, synthetic=False,
                sources=None, seconds=2.0, experiment='entity-recognition', **config):
        """One bundle with one job. An outcome is True, False, 'invalid' or 'error'; a list gives one outcome per repetition."""
        bundle = self.root / 'docs/results' / experiment / name
        (bundle / 'raw').mkdir(parents=True)
        settings = {'platform': 'llama.cpp', 'protocol': 'openai', 'model_id': 'toy-30b', 'quantization': precision,
                    'model_sha256': sha256 or SHA[precision], 'template_sha256': 'c' * 64, 'backend_version': 'llama.cpp b1',
                    'context_tokens': 8192, 'request_options': {'response_format': {'type': 'json_object'}}, **config}
        job = {'job_id': name, 'experiment_id': experiment, 'mode': 'extraction', 'case_id': name,
               'hardware_config_id': 'raider-windows', 'hardware': {'os_id': 'windows-11-native'},
               'parameters': {'identity': {'harness': 'llama.cpp', 'model': 'toy-30b-' + precision.lower()}, 'config': settings,
                              'repeats': 3, 'warmups': 1, 'seed': 1, 'temperature': 0, 'sampling': 'greedy',
                              'max_output_tokens': 2048, 'synthetic': synthetic}}
        (bundle / 'resolved-config.json').write_text(json.dumps({'jobs': [job]}), encoding='utf-8')
        (bundle / 'manifest.json').write_text(json.dumps({
            'experiment_id': experiment, 'publication_id': name, 'created_utc': created, 'synthetic': synthetic,
            'coverage': [{'job_id': name, 'status': 'succeeded'}]}), encoding='utf-8')
        lines = []
        for task, outcome in outcomes.items():
            trials = outcome if isinstance(outcome, list) else [outcome] * 3
            for index, result in enumerate([True, *trials]):      # the first request of a task is its warmup
                status = result if isinstance(result, str) else 'ok'
                row = {'task_id': task, 'category': 'news', 'benchmark': 'entity-recognition-toy', 'warmup': index == 0,
                       'repetition': 0 if index == 0 else index - 1, 'status': status, 'quality_pass': result is True,
                       'synthetic': synthetic, 'suite_sha256': 'd' * 64, 'elapsed_s': seconds if status == 'ok' else None,
                       'text_sha256': (sources or {}).get(task, task)}
                lines.append(json.dumps({'job_id': name, 'attempt_id': 'a1', 'latest_attempt': True,
                                         'record_type': 'request', 'source_file': 'requests.jsonl', 'data': row}))
        (bundle / 'raw/measurements.jsonl.gz').write_bytes(gzip.compress(('\n'.join(lines) + '\n').encode('utf-8')))

    def compared(self):
        return self.ladder.compare_ladders(self.root)

    def test_each_rung_is_compared_with_the_reference_task_by_task(self):
        self.publish('ref', 'Q8_0', tasks(range(10)), seconds=9.0)
        self.publish('q6', 'Q6_K', tasks(range(10)), seconds=5.0)
        self.publish('q4', 'Q4_K_M', tasks([0, 1, 2, 3, 4, 5, 6, 10]))
        result = self.compared()
        self.assertEqual(result['unpaired'], [])
        group, = result['groups']
        self.assertEqual((group['ladder'], group['reference'], group['experiment'], group['harness'], group['tasks'], group['sources']),
                         ('toy-30b', 'Q8_0', 'entity-recognition', 'llama.cpp', 12, 12))
        self.assertEqual((group['max_quality_loss'], group['context_tokens'], group['max_output_tokens']), (0.05, 8192, 2048))
        self.assertEqual([row['precision'] for row in group['rungs']], ['Q4_K_M', 'Q6_K', 'Q8_0'])
        q4, q6, reference = group['rungs']
        self.assertEqual((q4['passed'], q4['only_reference_passed'], q4['only_rung_passed']), (8, 3, 1))
        self.assertAlmostEqual(q4['difference'], -2 / 12)
        self.assertLessEqual(q4['interval95'][0], q4['difference'])
        self.assertEqual(q4['verdict'], 'not established')
        self.assertEqual((q6['passed'], q6['difference'], q6['interval95'], q6['verdict']), (10, 0, [0, 0], 'met'))
        self.assertEqual((reference['passed'], reference['difference'], reference['verdict'], reference['job_id']), (10, None, None, 'ref'))
        self.assertEqual((reference['file_bytes'], reference['median_s'], q6['median_s']), (32_600_000_000, 9.0, 5.0))

    def test_the_first_measured_request_counts_and_an_invalid_output_is_a_failure(self):
        outcomes = tasks(range(12))
        self.publish('ref', 'Q8_0', outcomes)
        self.publish('q4', 'Q4_K_M', {**outcomes, 't00': ['invalid', True, True], 't01': [False, True, True], 't02': [True, False, False]})
        q4 = self.compared()['groups'][0]['rungs'][0]
        self.assertEqual((q4['passed'], q4['only_reference_passed'], q4['only_rung_passed']), (10, 2, 0))

    def test_a_rung_run_with_another_setting_has_no_reference_to_stand_beside(self):
        self.publish('ref', 'Q8_0', tasks(range(10)))
        self.publish('q4-long', 'Q4_K_M', tasks(range(10)), context_tokens=16384)
        self.publish('q6-other-build', 'Q6_K', tasks(range(10)), backend_version='llama.cpp b2')
        result = self.compared()
        self.assertEqual(result['groups'], [])      # a reference alone is an ordinary run and misses nothing
        self.assertEqual([(item['job_id'], item['precision']) for item in result['unpaired']],
                         [('q4-long', 'Q4_K_M'), ('q6-other-build', 'Q6_K')])

    def test_a_request_error_or_another_task_set_gives_no_verdict(self):
        self.publish('ref', 'Q8_0', tasks(range(10)))
        self.publish('q4', 'Q4_K_M', {**tasks(range(10)), 't03': 'error'})
        self.publish('q6', 'Q6_K', tasks(range(10), total=11))
        q4, q6, _ = self.compared()['groups'][0]['rungs']
        self.assertEqual((q4['verdict'], q4['difference'], q4['interval95']), ('no verdict: a request failed', None, None))
        self.assertEqual((q6['verdict'], q6['difference']), ('no verdict: the tasks differ', None))

    def test_a_reference_with_a_failed_request_compares_nothing(self):
        self.publish('ref', 'Q8_0', {**tasks(range(10)), 't03': 'error'})
        self.publish('q4', 'Q4_K_M', tasks(range(10)))
        q4, reference = self.compared()['groups'][0]['rungs']
        self.assertEqual((q4['verdict'], reference['verdict']), ('no verdict: a request of the reference failed', None))

    def test_few_independent_sources_give_a_difference_and_no_interval(self):
        shared = {f't{index:02d}': f'document-{index % 3}' for index in range(12)}
        self.publish('ref', 'Q8_0', tasks(range(10)), sources=shared)
        self.publish('q4', 'Q4_K_M', tasks(range(9)), sources=shared)
        group = self.compared()['groups'][0]
        q4 = group['rungs'][0]
        self.assertEqual((group['sources'], q4['interval95'], q4['verdict']), (3, None, 'insufficient independent sources'))
        self.assertAlmostEqual(q4['difference'], -1 / 12)

    def test_the_newest_job_of_a_rung_counts_and_fixtures_and_other_files_do_not(self):
        self.publish('ref', 'Q8_0', tasks(range(10)))
        self.publish('q4-old', 'Q4_K_M', tasks(range(2)), created='2026-12-26T09:00:00+00:00')
        self.publish('q4-new', 'Q4_K_M', tasks(range(10)), created='2026-12-27T09:00:00+00:00')
        self.publish('q6-fixture', 'Q6_K', tasks(range(10)), synthetic=True)
        self.publish('stranger', 'Q4_K_M', tasks(range(10)), sha256='9' * 64)
        result = self.compared()
        rows = result['groups'][0]['rungs']
        self.assertEqual([(row['precision'], row['job_id']) for row in rows], [('Q4_K_M', 'q4-new'), ('Q8_0', 'ref')])
        self.assertEqual(result['unpaired'], [])

    def test_the_command_prints_one_table_per_comparison_and_says_what_is_not_part_of_the_verdict(self):
        self.publish('ref', 'Q8_0', tasks(range(10)), seconds=9.0)
        self.publish('q4', 'Q4_K_M', tasks([0, 1, 2, 3, 4, 5, 6, 10]))
        self.publish('q6-long', 'Q6_K', tasks(range(10)), context_tokens=16384)
        printed = io.StringIO()
        with contextlib.redirect_stdout(printed):
            code = self.ladder.main(['--root', str(self.root)])
        text = printed.getvalue()
        self.assertEqual(code, 0)
        self.assertIn('## toy-30b · entity-recognition · extraction · llama.cpp · raider-windows · windows-11-native', text)
        self.assertIn('| Rung | File GB | Passed | Difference from Q8_0 | 95% interval | Verdict | Only Q8_0 passed | Only the rung passed | Median s | Job |', text)
        self.assertIn('| Q4_K_M | 19.60 | 8/12 | -0.167 |', text)
        self.assertIn('| not established | 3 | 1 | 2 | q4 |', text)
        self.assertIn('| Q8_0 (reference) | 32.60 | 10/12 | – | – | – | – | – | 9 | ref |', text)
        self.assertIn('0.05', text)
        self.assertIn('Time and file size are not part of the verdict', text)
        self.assertIn('q6-long', text)      # named as a job without a reference at the same settings
        printed = io.StringIO()
        with contextlib.redirect_stdout(printed):
            self.assertEqual(self.ladder.main(['--root', str(self.root), '--json']), 0)
        self.assertEqual(json.loads(printed.getvalue())['groups'][0]['rungs'][0]['only_reference_passed'], 3)

    def test_the_command_says_so_when_no_ladder_job_is_published(self):
        printed = io.StringIO()
        with contextlib.redirect_stdout(printed):
            self.assertEqual(self.ladder.main(['--root', str(self.root)]), 0)
        self.assertIn('No published job loaded a file of a declared ladder.', printed.getvalue())

    def test_the_script_runs_from_a_checkout_whose_package_is_not_installed(self):
        environment = {key: value for key, value in os.environ.items() if key != 'PYTHONPATH'}
        done = subprocess.run([sys.executable, str(ROOT / 'scripts/precision_ladder.py'), '--root', str(self.root)],
                              capture_output=True, text=True, env=environment, cwd=self.root, timeout=120)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn('No published job loaded a file of a declared ladder.', done.stdout)


if __name__ == '__main__':
    unittest.main()
