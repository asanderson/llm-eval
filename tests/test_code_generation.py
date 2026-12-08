"""Code generation: static checks, the frozen suite, tiers and placement, the grading lane and campaign exports; no model, GPU or container."""
import contextlib
import gzip
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import importlib.util
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import unittest
from unittest.mock import patch

from llm_eval.common import GIB, digest, read_json, sha256_file, write_json


ROOT = Path(__file__).resolve().parents[1]
EXPERIMENT = ROOT / 'experiments/code-generation'
SUITE = EXPERIMENT / 'workloads/original-v1.json'
RUN_TESTS = ROOT / 'containers/code-generation/run_tests.py'
GPU_NAME = 'NVIDIA GeForce RTX 5090 Laptop GPU'
BOUNDS = {'gpu_total_gib': 24, 'gpu_budget_gib': 22, 'ram_budget_gib': 52, 'reserve_mib': 2048}
IMAGE_ID = 'sha256:' + 'a' * 64
LOG_FULL = 'load_tensors: offloaded 29/29 layers to GPU\nload_tensors: CUDA0 model buffer size = 4400.00 MiB\n'
LOG_SPLIT = ('load_tensors: offloaded 24/81 layers to GPU\nload_tensors: CUDA0 model buffer size = 18000.00 MiB\n'
             'load_tensors: CPU_Mapped model buffer size = 24000.00 MiB\n')
TASK = {'id': 'add', 'category': 'arithmetic', 'entry_point': 'add', 'parameters': ['a', 'b'], 'max_lines': 10}
GOOD = '```python\ndef add(a, b):\n    return a + b\n```\n'


def fence(code, tag='python'):
    return '```' + tag + '\n' + code + '\n```\n'


def lock_of(gib, parts=1):
    """An artifact lock of `gib` GiB of weights in `parts` GGUF files, as `python -m llm_eval lock` writes it."""
    size = int(gib * GIB) // parts
    files = [{'path': f'model-{index + 1:05d}-of-{parts:05d}.gguf' if parts > 1 else 'model.gguf', 'bytes': size,
              'sha256': f'{index + 1:064x}', 'weight': True} for index in range(parts)]
    return {'schema_version': 1, 'source_repo': 'example/model-GGUF', 'source_revision': 'a' * 40, 'precision': 'Q4_K_M',
            'weight_bytes': size * parts, 'files': [*files, {'path': 'README.md', 'bytes': 10, 'sha256': 'f' * 64, 'weight': False}]}


class CheckTests(unittest.TestCase):
    def test_first_block_with_a_python_tag_is_the_program(self):
        from llm_eval.experiments.code_generation.checks import extract_code
        text = 'Here you go.\n```text\nnot code\n```\n```Python\nx = 1\n```\n```python\ny = 2\n```\n'
        self.assertEqual(extract_code(text, ('python', 'py')), ('x = 1\n', 3))
        self.assertEqual(extract_code('```py\r\nx = 1\r\n```\r\n', ('python', 'py')), ('x = 1\r\n', 1))
        self.assertEqual(extract_code('```\nx = 1\n```\n', ('python',)), (None, 1))      # an untagged block is not read as code
        self.assertEqual(extract_code('```python\nx = 1\n', ('python',)), (None, 0))      # a reply cut off before the closing fence
        self.assertEqual(extract_code('def add(a, b): return a + b', ('python',)), (None, 0))

    def test_signature_and_placeholder_are_read_from_the_tree(self):
        from llm_eval.experiments.code_generation.checks import analyze_python
        facts = analyze_python('def add(a, b):\n    return a + b\n', TASK)
        self.assertEqual((facts['parses'], facts['entry_point_defined'], facts['parameters_match'], facts['placeholder_body']),
                         (True, True, True, False))
        self.assertEqual(facts['code_lines'], 2)
        for code in ('def add(x, y):\n    return x + y\n', 'def add(a, b, *rest):\n    return a + b\n',
                     'def add(a, b, **extra):\n    return a + b\n', 'def add(a, *, b):\n    return a + b\n'):
            with self.subTest(code=code):
                self.assertFalse(analyze_python(code, TASK)['parameters_match'])
        self.assertTrue(analyze_python('def add(a, b=0):\n    return a + b\n', TASK)['parameters_match'])
        for code in ('def add(a, b):\n    pass\n', 'def add(a, b):\n    """Add."""\n    ...\n',
                     'def add(a, b):\n    raise NotImplementedError("later")\n'):
            with self.subTest(code=code):
                self.assertTrue(analyze_python(code, TASK)['placeholder_body'])
        nested = analyze_python('def outer():\n    def add(a, b):\n        return a + b\n', TASK)
        self.assertFalse(nested['entry_point_defined'])      # only a module-level function is the entry point
        self.assertFalse(analyze_python('async def add(a, b):\n    return a + b\n', TASK)['entry_point_defined'])

    def test_syntax_errors_and_forbidden_names_are_facts_not_crashes(self):
        from llm_eval.experiments.code_generation.checks import analyze_python
        broken = analyze_python('def add(a, b)\n    return a + b\n', TASK)
        self.assertEqual((broken['parses'], broken['syntax_error']), (False, 'SyntaxError'))
        facts = analyze_python('import os.path\nfrom subprocess import run\nimport json\n'
                               'def add(a, b):\n    open("x")\n    return eval("a+b").__class__\n', TASK)
        self.assertEqual(facts['forbidden_names'], ['.__class__', 'eval()', 'import os', 'import subprocess', 'open()'])
        self.assertEqual(analyze_python('import json, re, math, collections\ndef add(a, b):\n    return a + b\n', TASK)['forbidden_names'], [])
        sneaky = analyze_python('def add(a, b):\n    return __builtins__["__import__"]("os").getpid()\n', TASK)
        self.assertEqual(sneaky['forbidden_names'], ['__builtins__'])      # the bare name is refused too, not only the attribute


class SuiteTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / 'tests').mkdir()
        (self.root / 'solutions').mkdir()
        self.tests = self.root / 'tests/add.json'
        write_json(self.tests, {'calls': [{'args': [1, 2], 'expected': 3}, {'args': ['a', 1], 'raises': 'TypeError'}]})
        self.solution = self.root / 'solutions/add.py'
        self.solution.write_text('def add(a, b):\n    return a + b\n', encoding='utf-8')
        self.task = {'id': 'add', 'category': 'arithmetic', 'instructions': 'Write add(a, b) that returns the sum.',
                     'entry_point': 'add', 'parameters': ['a', 'b'], 'returns': 'the sum',
                     'examples': [{'call': 'add(1, 2)', 'result': '3'}], 'max_lines': 10,
                     'tests': {'path': 'tests/add.json', 'sha256': sha256_file(self.tests)},
                     'reference_solution': {'path': 'solutions/add.py', 'sha256': sha256_file(self.solution)}}
        self.suite = self.root / 'suite.json'
        self.write_suite()

    def write_suite(self, **changes):
        write_json(self.suite, {'schema_version': 1, 'id': 'original-test', 'license': 'CC0-1.0',
                                'provenance': 'Original test material', 'language': 'python', 'tasks': [self.task], **changes})

    def loaded(self):
        from llm_eval.experiments.code_generation.workload import load_suite
        return load_suite(self.suite)['tasks'][0]

    def test_hidden_tests_and_reference_solution_are_not_sent_to_the_model(self):
        from llm_eval.experiments.code_generation.workload import messages
        task = self.loaded()
        self.assertEqual(len(task['_tests']['calls']), 2)
        task['_tests'] = {'calls': [{'args': ['SECRET_TEST_ARGUMENT'], 'expected': 'SECRET_EXPECTED'}]}
        task['_solution'] = 'SECRET_SOLUTION'
        prompt = json.dumps(messages(task, {}))
        self.assertIn('Write add(a, b)', prompt)
        self.assertIn('def add(a, b):', prompt)
        self.assertIn('add(1, 2)', prompt)
        self.assertIn('10 non-blank lines', prompt)
        self.assertNotIn('SECRET_', prompt)
        self.assertNotIn('TypeError', prompt)

    def test_fixture_is_the_reference_solution_in_one_fenced_block(self):
        from llm_eval.experiments.code_generation.workload import fixture_response
        self.assertEqual(fixture_response(self.loaded()), GOOD)

    def test_hash_pinning_and_paths(self):
        from llm_eval.experiments.code_generation.workload import load_suite
        self.assertEqual((self.loaded()['_tests_path'], self.loaded()['_solution_path']),
                         (str(self.tests.resolve()), str(self.solution.resolve())))
        self.solution.write_text('def add(a, b):\n    return 0\n', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'SHA256'):
            load_suite(self.suite)
        self.task['reference_solution'] = {'path': '../outside.py', 'sha256': 'a' * 64}
        self.write_suite()
        with self.assertRaisesRegex(ValueError, 'relative'):
            load_suite(self.suite)

    def test_malformed_suites_and_tests_are_refused(self):
        from llm_eval.experiments.code_generation.workload import load_suite
        for calls in ([], [{'args': [1], 'expected': 1, 'raises': 'ValueError'}], [{'args': [1]}], [{'args': 1, 'expected': 1}],
                      [{'args': [1], 'raises': 'os.system'}], [{'args': [1], 'kwargs': [], 'expected': 1}]):
            with self.subTest(calls=calls):
                write_json(self.tests, {'calls': calls})
                self.task['tests']['sha256'] = sha256_file(self.tests)
                self.write_suite()
                with self.assertRaises(ValueError):
                    load_suite(self.suite)
        write_json(self.tests, {'calls': [{'args': [1, 2], 'expected': 3}]})
        self.task['tests']['sha256'] = sha256_file(self.tests)
        for change in ({'language': 'cobol'}, {'schema_version': 2}, {'tasks': [self.task, self.task]}, {'tasks': []}):
            with self.subTest(change=change):
                self.write_suite(**change)
                with self.assertRaises(ValueError):
                    load_suite(self.suite)
        for key, value in (('entry_point', 'Add'), ('parameters', ['a', 'a']), ('parameters', []), ('max_lines', 1), ('examples', [])):
            with self.subTest(key=key):
                good = self.task[key]
                self.task[key] = value
                self.write_suite()
                with self.assertRaises(ValueError):
                    load_suite(self.suite)
                self.task[key] = good

    def test_repository_suite_is_frozen_and_original(self):
        from llm_eval.experiments.code_generation.checks import analyze_python
        from llm_eval.experiments.code_generation.workload import load_suite
        suite = load_suite(SUITE)
        self.assertEqual((suite['id'], suite['license'], suite['language']), ('original-code-v1', 'CC0-1.0', 'python'))
        self.assertEqual(len(suite['tasks']), 6)
        self.assertEqual({task['category'] for task in suite['tasks']}, {'strings', 'parsing', 'algorithms', 'validation', 'bugfix'})
        for task in suite['tasks']:
            with self.subTest(task=task['id']):
                facts = analyze_python(task['_solution'], task)
                self.assertTrue(facts['parses'] and facts['entry_point_defined'] and facts['parameters_match'])
                self.assertEqual(facts['forbidden_names'], [])
                self.assertLessEqual(facts['code_lines'], task['max_lines'])
                self.assertGreaterEqual(len(task['_tests']['calls']), 6)


class ScoreTests(unittest.TestCase):
    def setUp(self):
        from llm_eval.experiments.code_generation.workload import fixture_response, load_suite
        self.task = next(task for task in load_suite(SUITE)['tasks'] if task['id'] == 'collapse-spaces')
        self.reply = fixture_response(self.task)

    def test_static_pass_needs_every_check_and_never_claims_tests(self):
        from llm_eval.experiments.code_generation.metrics import score
        row = score(self.reply, self.task)
        self.assertTrue(row['static_pass'] and row['quality_pass'] and row['format_valid'])
        self.assertEqual((row['tests_passed'], row['tests_pass'], row['grade_status'], row['quality_basis']),
                         (None, None, None, 'static_checks'))
        self.assertEqual(row['tests_total'], len(self.task['_tests']['calls']))
        self.assertEqual(row['code_sha256'], digest(self.task['_solution'].rstrip('\n').encode() + b'\n'))
        long = score(fence('def collapse_spaces(text):\n' + '    text = text\n' * 20 + '    return text'), self.task)
        self.assertEqual((long['within_line_budget'], long['static_pass']), (False, False))
        unsafe = score(fence('import os\ndef collapse_spaces(text):\n    return text'), self.task)
        self.assertEqual((unsafe.get('status'), unsafe['static_pass'], unsafe['forbidden_names']), (None, False, ['import os']))
        wrong = score(fence('def collapse(text):\n    return text'), self.task)
        self.assertEqual((wrong['parses'], wrong['entry_point_defined'], wrong['static_pass']), (True, False, False))

    def test_a_reply_without_a_program_is_invalid_and_keeps_the_denominators(self):
        from llm_eval.experiments.code_generation.metrics import score
        for bad in ('I cannot help with that.', '```\ndef collapse_spaces(text): return text\n```', '', 'x' * 300000):
            with self.subTest(bad=bad[:30]):
                row = score(bad, self.task)
                self.assertEqual(row['status'], 'invalid')
                self.assertFalse(row['quality_pass'])
                self.assertEqual(row['tests_total'], len(self.task['_tests']['calls']))
        self.assertNotIn('status', score(None, self.task))

    def test_first_failed_repetition_and_missing_tasks_remain_denominators(self):
        from llm_eval.experiments.code_generation.metrics import aggregate, score
        empty = {'task_id': self.task['id'], 'category': self.task['category'], **score(None, self.task)}
        good = dict(empty, **score(self.reply, self.task))
        rows = [dict(empty, status='error', warmup=False, repetition=0, synthetic=False),
                dict(good, status='ok', warmup=False, repetition=1, synthetic=False, elapsed_s=2.0, output_tokens_per_wall_second=40.0),
                dict(good, status='ok', warmup=True, repetition=0, synthetic=False, elapsed_s=9.0)]
        totals = aggregate(rows, [empty, dict(empty, task_id='absent')])
        self.assertEqual((totals['distinct_tasks'], totals['static_pass_tasks'], totals['failed_or_missing_tasks']), (2, 0, 2))
        self.assertEqual(totals['timing_all_measured_repetitions'],
                         {'requests': 1, 'median_s': 2.0, 'p95_s': 2.0, 'output_tokens_per_wall_second_median': 40.0})
        self.assertEqual((totals['graded_tasks'], totals['pass_at_1']), (0, None))

    def test_pass_at_one_counts_graded_first_repetitions_over_all_tasks(self):
        from llm_eval.experiments.code_generation.metrics import aggregate
        base = {'task_id': 't1', 'status': 'ok', 'warmup': False, 'synthetic': False, 'static_pass': True, 'format_valid': True,
                'parses': True, 'tests_total': 4}
        rows = [dict(base, repetition=0, grade_status='passed', tests_passed=4, tests_pass=True),
                dict(base, repetition=1, grade_status='failed', tests_passed=3, tests_pass=False),
                dict(base, task_id='t2', repetition=0, grade_status='failed', tests_passed=1, tests_pass=False),
                dict(base, task_id='t3', repetition=0, grade_status='not_run', tests_passed=0, tests_pass=False, static_pass=False)]
        totals = aggregate(rows, [{'task_id': 't4'}])
        self.assertEqual((totals['distinct_tasks'], totals['graded_tasks'], totals['tests_pass_tasks']), (4, 3, 1))
        self.assertEqual(totals['pass_at_1'], .25)
        self.assertEqual(totals['hidden_tests_passed_share'], 5 / 12)
        self.assertEqual(totals['tasks_passing_every_repetition'], 0)

    def test_report_keeps_latest_attempts_and_labels_static_checks(self):
        from llm_eval.experiments.code_generation.metrics import report_supplement, score
        row = dict(score(self.reply, self.task), task_id='collapse-spaces', status='ok', warmup=False,
                   repetition=0, synthetic=False, elapsed_s=1.5, output_tokens_per_wall_second=30.0)
        placement = {'record': 'placement', 'tier': 'small', 'lane': 'control', 'verdict': 'in_vram', 'weight_gib': 4.4,
                     'host_paging': 'none_detected', 'disk_read_gib': 4.5}
        records = [{'job_id': 'j', 'attempt_id': 'new', 'latest_attempt': True, 'record_type': 'request', 'data': row},
                   {'job_id': 'j', 'attempt_id': 'new', 'latest_attempt': True, 'record_type': 'metadata',
                    'data': {'planned_tasks': [{'task_id': 'collapse-spaces'}, {'task_id': 'absent'}], 'synthetic': False,
                             'experiment_settings': {'placement': {'tier': 'small'}}}},
                   {'job_id': 'j', 'attempt_id': 'new', 'latest_attempt': True, 'record_type': 'metadata',
                    'data': {'status': 'succeeded', 'placement': placement}},
                   {'job_id': 'j', 'attempt_id': 'old', 'latest_attempt': False, 'record_type': 'request', 'data': dict(row, task_id='stale')},
                   {'job_id': 'unloadable', 'attempt_id': 'a', 'latest_attempt': True, 'record_type': 'metadata',
                    'data': {'status': 'failed', 'placement': dict(placement, tier='2xlarge', lane='disk', verdict='load_failed')}}]
        data, markdown = report_supplement(records)
        job, unloadable = data['jobs']
        self.assertEqual((job['kind'], job['tier'], job['lane'], job['placement_verdict'], job['distinct_tasks'], job['static_pass_tasks']),
                         ('generate', 'small', 'control', 'in_vram', 2, 1))
        self.assertEqual((unloadable['tier'], unloadable['placement_verdict'], unloadable['distinct_tasks']), ('2xlarge', 'load_failed', 0))
        self.assertFalse(data['static_checks_establish_correctness'])
        self.assertIn('do not establish that a program is correct', markdown)
        self.assertIn('| j | generate | small | in_vram | 2 | 1/2 | 1/2 | n/a | 1.500 | 30.000 |', markdown)
        self.assertEqual(report_supplement([]), (None, ''))


if __name__ == '__main__':
    unittest.main()
