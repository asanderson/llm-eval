"""Code generation: static checks, the frozen suite, tiers and placement, the grading lane and campaign exports; no model, GPU or container."""
import contextlib
import gzip
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import importlib.util
import io
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import tempfile
import threading
import time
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

    def test_fences_are_read_in_one_pass_and_lose_their_indentation(self):
        from llm_eval.experiments.code_generation.checks import extract_code
        indented = '1. The module:\n   ```python\n   def add(a, b):\n       return a + b\n   ```\n'
        self.assertEqual(extract_code(indented, ('python',)), ('def add(a, b):\n    return a + b\n', 1))      # as Markdown reads it
        self.assertEqual(extract_code('\t```py\n\tx = 1\n  y = 2\nz = 3\n\t```\n', ('py',)), ('x = 1\n y = 2\nz = 3\n', 1))
        start = time.perf_counter()
        self.assertEqual(extract_code('```a\n' * 52000, ('python',)), (None, 0))      # 260,000 characters of opening fences
        self.assertLess(time.perf_counter() - start, 5)      # the time is linear in the length of the reply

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

    def test_prompt_states_every_name_the_static_checks_refuse(self):
        from llm_eval.experiments.code_generation import checks
        from llm_eval.experiments.code_generation.workload import messages
        system = messages(self.loaded(), {})[0]['content']
        for name in sorted(checks.FORBIDDEN_MODULES | checks.FORBIDDEN_CALLS | checks.FORBIDDEN_NAMES):
            with self.subTest(name=name):      # a program fails for a rule only when the prompt gave that rule
                self.assertRegex(system, r'(?<![A-Za-z0-9_])' + re.escape(name) + r'(?![A-Za-z0-9_])')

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

    def test_report_table_takes_values_as_text_and_tolerates_a_malformed_manifest(self):
        from llm_eval.experiments.code_generation.metrics import planned_tasks, report_supplement
        from llm_eval.experiments.code_generation.workload import load_suite
        planned = planned_tasks(load_suite(SUITE))
        self.assertEqual((len(planned), planned[0]['task_id'], planned[0]['static_pass'], planned[0]['tests_passed']),
                         (6, 'collapse-spaces', False, None))
        hostile = 'in_vram | 6/6 |\n\n<img src=x>\n# Heading'      # a value as a tampered attempt directory could hold it
        records = [{'job_id': 'h', 'attempt_id': 'a', 'record_type': 'metadata',
                    'data': {'planned_tasks': ['not a task'], 'synthetic': False,
                             'experiment_settings': {'graded_job_id': 'x', 'tier': 'small', 'placement_verdict': hostile}}}]
        data, markdown = report_supplement(records)
        self.assertIn('| h | grade | small | in_vram \\| 6/6 \\|  &lt;img src=x&gt; # Heading | 0 |', markdown)
        self.assertEqual(data['jobs'][0]['distinct_tasks'], 0)      # a malformed list of planned tasks does not stop the report


class TierTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)

    def lock(self, gib, parts=1):
        path = self.root / f'{gib}-{parts}.lock.json'
        write_json(path, lock_of(gib, parts))
        return path, read_json(path)

    def case(self, tier, gib=None, platform='llama.cpp', launch=None, **config):
        from llm_eval.experiments.code_generation import placement as tiers
        full = {'gpu_offload': 'max'} if platform == 'lmstudio' else {'gpu_layers': 999}
        split = {'gpu_offload': 0.4} if platform == 'lmstudio' else {'gpu_layers': 24}
        path, lock = self.lock(gib) if gib is not None else (self.root / 'absent.lock.json', None)
        return {'config': {'platform': platform, 'endpoint': 'http://127.0.0.1:8120/v1/chat/completions',
                           'model_sha256': tiers.artifact_identity(lock) if lock else 'REPLACE_WITH_LOCKED_WEIGHT_SHA256', **config},
                'placement': {'tier': tier, 'artifact_root': str(self.root / 'model'), 'artifact_lock': str(path),
                              'launch': {'model_file': 'model.gguf', **(full if tier in tiers.IN_VRAM else split), **(launch or {})}}}

    def test_tiers_follow_the_profile_budgets(self):
        from llm_eval.experiments.code_generation import placement as tiers
        self.assertEqual(tiers.boundaries(BOUNDS), {'small': [0, 6.0], 'medium': [6.0, 12.0], 'large': [12.0, 18.7],
                                                    'xlarge': [24, 74], '2xlarge': [74, None]})
        for gib, tier in ((0.4, 'small'), (6, 'small'), (6.1, 'medium'), (12, 'medium'), (12.1, 'large'), (18.7, 'large'),
                          (18.8, None), (24, None), (24.1, 'xlarge'), (74, 'xlarge'), (74.1, '2xlarge'), (130, '2xlarge')):
            with self.subTest(gib=gib):
                self.assertEqual(tiers.tier_of(int(gib * GIB), BOUNDS), tier)
        wsl = dict(BOUNDS, ram_budget_gib=46)
        self.assertEqual((tiers.tier_of(70 * GIB, BOUNDS), tiers.tier_of(70 * GIB, wsl)), ('xlarge', '2xlarge'))
        self.assertEqual((tiers.LANES['large'], tiers.LANES['xlarge'], tiers.LANES['2xlarge']), ('control', 'offload', 'disk'))

    def test_a_case_plans_before_its_lock_exists_and_checks_it_once_it_does(self):
        from llm_eval.experiments.code_generation import placement as tiers
        self.assertIsNone(tiers.check_placement(self.case('small'), ROOT))
        self.assertEqual(tiers.check_placement(self.case('small', 4.4), ROOT)['weight_bytes'], int(4.4 * GIB))
        self.assertIsNotNone(tiers.check_placement(self.case('xlarge', 40), ROOT))
        self.assertIsNotNone(tiers.check_placement(self.case('2xlarge', 100), ROOT))
        with self.assertRaisesRegex(ValueError, 'tier medium .* not small'):
            tiers.check_placement(self.case('small', 8), ROOT)
        with self.assertRaisesRegex(ValueError, 'belong to no tier'):
            tiers.check_placement(self.case('large', 21), ROOT)
        wsl = self.case('xlarge', 70, os_id='windows-11-wsl2-ubuntu-26.04')
        with self.assertRaisesRegex(ValueError, 'tier 2xlarge .* not xlarge'):
            tiers.check_placement(wsl, ROOT)

    def test_model_sha256_is_bound_to_the_lock(self):
        from llm_eval.experiments.code_generation import placement as tiers
        case = self.case('small', 4.4)
        case['config']['model_sha256'] = 'b' * 64
        with self.assertRaisesRegex(ValueError, 'model_sha256 .* expected ' + f'{1:064x}'):      # the error names the value to state
            tiers.check_placement(case, ROOT)
        case['config']['model_sha256'] = 'REPLACE_WITH_LOCKED_WEIGHT_SHA256'
        self.assertIsNotNone(tiers.check_placement(case, ROOT))
        case['placement']['launch']['model_file'] = 'other.gguf'
        with self.assertRaisesRegex(ValueError, 'weight file of the lock, such as model.gguf'):
            tiers.check_placement(case, ROOT)
        case['placement']['launch']['model_file'] = 'REPLACE_WITH_WEIGHT_FILE_NAME.gguf'      # an example plans with it
        self.assertIsNotNone(tiers.check_placement(case, ROOT))
        split = lock_of(100, parts=3)
        self.assertEqual(tiers.artifact_identity(split), digest(split))      # a split GGUF has no single file hash
        self.assertEqual(tiers.artifact_identity(lock_of(4.4)), f'{1:064x}')

    def test_launch_settings_match_the_tier(self):
        from llm_eval.experiments.code_generation import placement as tiers
        for change, message in (({'gpu_layers': 40}, 'every layer on the GPU'), ({'gpu_layers': 999.0}, 'every layer on the GPU'),
                                ({'gpu_offload': 'max'}, 'does not apply'), ({'extra_args': ['-ngl', '0']}, 'Unknown fields'),
                                ({'threads': 0}, 'threads'), ({'threads': 32}, 'threads'), ({'import_mode': 'copy'}, 'LM Studio')):
            with self.subTest(change=change):      # what the launcher would refuse is refused when the case is planned
                with self.assertRaisesRegex(ValueError, message):
                    tiers.check_placement(self.case('small', launch=change), ROOT)
        self.assertIsNone(tiers.check_placement(self.case('small', launch={'threads': 24}), ROOT))      # the profile has 24 threads
        self.assertIsNone(tiers.check_placement(self.case('small', platform='lmstudio', launch={'import_mode': 'copy'}), ROOT))
        with self.assertRaisesRegex(ValueError, 'LM Studio'):
            tiers.check_placement(self.case('small', platform='lmstudio', launch={'import_mode': 'move'}), ROOT)
        with self.assertRaisesRegex(ValueError, '127.0.0.1'):
            tiers.check_placement(self.case('small', endpoint='http://127.0.0.2:8120/v1/chat/completions'), ROOT)
        for change in ({'gpu_layers': 999}, {'gpu_layers': True}, {'gpu_layers': -1}):
            with self.subTest(change=change):
                with self.assertRaisesRegex(ValueError, 'from 0 to 998'):
                    tiers.check_placement(self.case('xlarge', launch=change), ROOT)
        self.assertIsNone(tiers.check_placement(self.case('medium', platform='lmstudio'), ROOT))
        self.assertIsNone(tiers.check_placement(self.case('xlarge', platform='lmstudio'), ROOT))
        with self.assertRaisesRegex(ValueError, 'below 1'):
            tiers.check_placement(self.case('2xlarge', platform='lmstudio', launch={'gpu_offload': 'max'}), ROOT)
        with self.assertRaisesRegex(ValueError, 'in this version'):
            tiers.check_placement(self.case('small', platform='vllm'), ROOT)
        for key, value in (('lane', 'control'), ('installation_state', 'state.json')):
            case = self.case('small')
            case['placement'][key] = value      # the lane follows from the tier; the installation state is a field of the case
            with self.assertRaisesRegex(ValueError, 'Unknown fields'):
                tiers.check_placement(case, ROOT)
        case = self.case('2xlarge')
        case['placement']['load_timeout_s'] = 7200
        self.assertIsNone(tiers.check_placement(case, ROOT))
        case['placement']['load_timeout_s'] = 5
        with self.assertRaisesRegex(ValueError, 'load_timeout_s'):
            tiers.check_placement(case, ROOT)

    def samples(self, used, swap=(0, 0), disk=(0, 5 * GIB)):
        return [{'gpus': [{'index': '0', 'used_mib': value, 'total_mib': 24463.0}], 'swap_in_bytes': swap[i], 'swap_out_bytes': 0,
                 'system_disk_read_bytes': disk[i]} for i, value in enumerate(used)]

    def record(self, tier, gib, used, log, ps=None, baseline=1000.0, os_id='ubuntu-26.04-native', attestation=None, **sample):
        from llm_eval.experiments.code_generation import placement as tiers
        case = self.case(tier, gib, os_id=os_id, **({'hardware_attestation': attestation} if attestation else {}))
        device = {'index': '0', 'name': GPU_NAME, 'total_mib': 24463.0}
        return tiers.record(case, read_json(case['placement']['artifact_lock']), BOUNDS, device, baseline,
                            self.samples(used, **sample), log, ps or {'size': None, 'size_vram': None})

    def test_in_vram_tiers_use_the_hardware_fit_verdict(self):
        fit = self.record('small', 4.4, (1000.0, 6200.0), LOG_FULL)
        self.assertEqual((fit['verdict'], fit['reason'], fit['conforms'], fit['lane'], fit['placement']),
                         ('in_vram', None, True, 'control', 'all_layers_on_gpu'))
        self.assertEqual((fit['gpu_rise_mib'], fit['capacity_ok'], fit['weight_files']), (5200.0, True, 1))
        spilled = self.record('small', 4.4, (1000.0, 3000.0), 'load_tensors: offloaded 10/29 layers to GPU\n')
        self.assertEqual((spilled['verdict'], spilled['reason'], spilled['conforms']), ('not_in_vram', 'layers_on_cpu', False))
        low = self.record('medium', 11, (1000.0, 2000.0), '')
        self.assertEqual((low['verdict'], low['reason']), ('not_in_vram', 'gpu_use_below_weights'))
        unobserved = self.record('medium', 11, (None, None), LOG_FULL)
        self.assertEqual((unobserved['verdict'], unobserved['reason']), ('not_in_vram', 'gpu_memory_unobserved'))
        over = self.record('large', 18.5, (1000.0, 23500.0), LOG_FULL)
        self.assertEqual((over['verdict'], over['reason']), ('not_in_vram', 'vram_reserve_exceeded'))
        reported = self.record('small', 4.4, (1000.0, 6200.0), '', ps={'size': 5 * GIB, 'size_vram': 5 * GIB})
        self.assertEqual((reported['verdict'], reported['placement']), ('in_vram', 'reported_in_vram'))

    def test_offloaded_tier_reports_host_paging_and_never_claims_vram(self):
        resident = self.record('xlarge', 40, (1000.0, 21000.0), LOG_SPLIT)
        self.assertEqual((resident['verdict'], resident['lane'], resident['placement'], resident['conforms']),
                         ('offloaded_resident', 'offload', 'layers_on_cpu', True))
        self.assertEqual((resident['layers_offloaded'], resident['layers_total'], resident['host_paging']), (24, 81, 'none_detected'))
        paging = self.record('xlarge', 40, (1000.0, 21000.0), LOG_SPLIT, swap=(0, 4096))
        self.assertEqual((paging['verdict'], paging['conforms']), ('offloaded_paging', True))
        windows = self.record('xlarge', 40, (1000.0, 21000.0), LOG_SPLIT, os_id='windows-11-native')
        self.assertEqual((windows['verdict'], windows['host_paging']), ('offloaded_unknown', 'unknown'))
        over = self.record('xlarge', 40, (1000.0, 24000.0), LOG_SPLIT)
        self.assertEqual((over['reason'], over['conforms']), ('vram_reserve_exceeded', False))

    def test_under_wsl2_the_guest_can_show_paging_and_only_the_host_can_rule_it_out(self):
        wsl, used = 'windows-11-wsl2-ubuntu-26.04', (1000.0, 21000.0)
        unknown = self.record('xlarge', 40, used, LOG_SPLIT, os_id=wsl)
        self.assertEqual((unknown['verdict'], unknown['host_paging'], unknown['sampled_swap_activity'], unknown['sample_scope']),
                         ('offloaded_unknown', 'unknown', 'none_detected', 'wsl_guest'))      # the guest cannot see the Windows host
        attested = self.record('xlarge', 40, used, LOG_SPLIT, os_id=wsl, attestation={'paging': 'none', 'windows_host_used_gib_peak': 61.2})
        self.assertEqual((attested['verdict'], attested['host_paging_basis'], attested['windows_host_used_gib_peak_attested']),
                         ('offloaded_resident', 'operator_attestation', 61.2))
        swapped = self.record('xlarge', 40, used, LOG_SPLIT, os_id=wsl, attestation={'paging': 'none'}, swap=(0, 4096))
        self.assertEqual((swapped['verdict'], swapped['host_paging'], swapped['sampled_swap_activity']),
                         ('offloaded_paging', 'none', 'observed'))      # the server runs in the guest: its swap is paging of the run

    def test_disk_tier_reports_what_was_read_from_disk(self):
        streamed = self.record('2xlarge', 100, (1000.0, 21000.0), LOG_SPLIT, disk=(0, 900 * GIB))
        self.assertEqual((streamed['verdict'], streamed['lane'], streamed['disk_read_gib'], streamed['conforms']),
                         ('disk_streamed', 'disk', 900.0, True))
        blind = self.record('2xlarge', 100, (1000.0, 21000.0), LOG_SPLIT, disk=(None, None))
        self.assertEqual((blind['verdict'], blind['disk_read_gib']), ('disk_unobserved', None))
        once = self.record('2xlarge', 100, (1000.0, 21000.0), LOG_SPLIT, disk=(0, 60 * GIB))
        self.assertEqual((once['verdict'], once['conforms']), ('disk_read_once', True))      # fewer bytes than the weights hold

    def test_disk_reads_are_split_into_the_load_and_the_run(self):
        from llm_eval.experiments.code_generation import placement as tiers
        case = self.case('2xlarge', 100)
        lock, device = read_json(case['placement']['artifact_lock']), {'index': '0', 'name': GPU_NAME, 'total_mib': 24463.0}

        def record(*read_gib):      # readings before the launch, when the server was ready, and after its last request
            samples = [{'gpus': [{'index': '0', 'used_mib': 21000.0, 'total_mib': 24463.0}], 'swap_in_bytes': 0, 'swap_out_bytes': 0,
                        'system_disk_read_bytes': value * GIB} for value in read_gib]
            return tiers.record(case, lock, BOUNDS, device, 1000.0, samples, LOG_SPLIT, {'size': None, 'size_vram': None}, (2, 3))
        loaded = record(0, 110, 115)
        self.assertEqual((loaded['disk_read_load_gib'], loaded['disk_read_run_gib'], loaded['disk_read_gib'], loaded['verdict']),
                         (110.0, 5.0, 115.0, 'disk_read_once'))      # reading the file once to load it is not streaming
        streamed = record(0, 110, 900)
        self.assertEqual((streamed['disk_read_run_gib'], streamed['verdict']), (790.0, 'disk_streamed'))

        def run_reads(*read_gib):      # the run window alone: the reading at readiness and those after it
            samples = [{'gpus': [], 'system_disk_read_bytes': None if value is None else value * GIB} for value in read_gib]
            return tiers.record(case, lock, BOUNDS, device, 1000.0, samples, LOG_SPLIT, {'size': None, 'size_vram': None},
                                (1, len(samples)))['disk_read_run_gib']
        self.assertEqual(run_reads(10, None, 400), 390.0)      # one unreadable sample between readable ends keeps the figure
        self.assertIsNone(run_reads(10, 5, 400))      # a counter that went backwards gives no figure, not an undercount
        self.assertIsNone(run_reads(None, 10, 400))      # and neither does a window whose first reading is missing
        self.assertEqual(set(tiers.VERDICTS), {'in_vram', 'not_in_vram', 'offloaded_resident', 'offloaded_paging', 'offloaded_unknown',
                                               'disk_streamed', 'disk_read_once', 'disk_unobserved', 'load_failed'})

    def test_a_backend_that_never_served_is_recorded_as_a_load_failure(self):
        from llm_eval.experiments.code_generation import placement as tiers
        case = self.case('2xlarge', 100)
        lock = read_json(case['placement']['artifact_lock'])
        device = {'index': '0', 'name': GPU_NAME, 'total_mib': 24463.0}
        record = tiers.unstarted(case, lock, BOUNDS, device, 1000.0, [],
                                 'llama_model_load: error loading model: unable to allocate CUDA0 buffer\n', 'RuntimeError')
        self.assertEqual((record['verdict'], record['reason'], record['error_type'], record['conforms']),
                         ('load_failed', 'model_load_failed', 'RuntimeError', False))
        self.assertEqual(tiers.unstarted(case, lock, BOUNDS, {}, None, [], '', 'TimeoutError')['reason'], 'backend_start_failed')
        silent = tiers.unstarted(case, lock, BOUNDS, device, 1000.0, [], '', None, 'no_served_requests')
        self.assertEqual((silent['verdict'], silent['reason'], silent['disk_read_run_gib']), ('load_failed', 'no_served_requests', None))
        refused = tiers.refused(self.case('large', 18.5), lock_of(18.5), BOUNDS, device, 9000.0, 'artifact_exceeds_free_vram')
        self.assertEqual((refused['verdict'], refused['reason'], refused['conforms'], refused['peak_used_mib']),
                         ('not_in_vram', 'artifact_exceeds_free_vram', False, None))


class GradeTests(unittest.TestCase):
    def setUp(self):
        from llm_eval.experiments.code_generation.workload import fixture_response, load_suite
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)
        self.suite = load_suite(SUITE)
        self.task = self.suite['tasks'][0]
        self.reply = fixture_response(self.task)
        self.total = len(self.task['_tests']['calls'])

    def row(self, text=None, **changes):
        from llm_eval.experiments.code_generation.metrics import score
        text = self.reply if text is None else text
        return {'task_id': self.task['id'], 'category': self.task['category'], 'warmup': False, 'repetition': 0, 'status': 'ok',
                'synthetic': False, 'output': text, **score(text, self.task), **changes}

    def passed(self):
        return {'kind': 'result', 'total': self.total, 'passed': self.total, 'failures': [], 'load_error': None}

    def runner(self, *results):
        calls, queue = [], list(results)

        def run(solution, tests, entry_point, timeout, count):
            calls.append((Path(solution).read_text(encoding='utf-8'), Path(tests).name, entry_point, timeout, count))
            return queue.pop(0)
        run.calls = calls
        return run

    def test_only_programs_that_passed_the_static_checks_are_run(self):
        from llm_eval.experiments.code_generation import grade as grading
        runner = self.runner(self.passed(),
                             {'kind': 'result', 'total': self.total, 'passed': 1, 'failures': [{'index': 0, 'kind': 'wrong_result'}], 'load_error': None},
                             {'kind': 'result', 'total': self.total, 'passed': 0, 'failures': [], 'load_error': 'NameError'},
                             {'kind': 'timeout'}, {'kind': 'no_result', 'exit_code': 125}, {'kind': 'crashed', 'exit_code': 137})
        unsafe = fence('import os\ndef collapse_spaces(text):\n    return text')
        rows = [self.row(warmup=True), self.row(), self.row(repetition=1), self.row(repetition=2), self.row(repetition=3),
                self.row(repetition=4), self.row(repetition=9), self.row(unsafe, repetition=5), self.row('no code', repetition=6),
                self.row(repetition=7, code_sha256='0' * 64), self.row(repetition=8, status='error')]
        graded = grading.grade_rows(rows, self.suite, runner, 7, self.dir)
        self.assertEqual(graded[0], rows[0])      # a warmup is not graded
        self.assertEqual([row['grade_status'] for row in graded[1:]],
                         ['passed', 'failed', 'load_error', 'timeout', 'grader_error', 'crashed', 'not_run', 'not_run', 'grader_error', 'not_run'])
        self.assertEqual([row['tests_pass'] for row in graded[1:]], [True] + [False] * 9)
        self.assertEqual([row['quality_pass'] for row in graded[1:]], [True] + [False] * 9)
        self.assertTrue(all(row['quality_basis'] == 'hidden_tests' and row['tests_total'] == self.total for row in graded[1:]))
        self.assertEqual(graded[2]['test_failures'], [{'index': 0, 'kind': 'wrong_result'}])
        self.assertEqual(rows[1]['grade_status'], None)      # the rows that were passed in are not changed
        self.assertEqual(len(runner.calls), 6)      # the unsafe, the missing, the mismatched and the failed reply never reached it
        self.assertEqual(runner.calls[0], (self.task['_solution'].rstrip('\n') + '\n', 'collapse_spaces.json', 'collapse_spaces', 7, self.total))
        self.assertEqual(list(self.dir.iterdir()), [])      # no program is left on disk

    def test_container_is_locked_down_and_named_by_image_id(self):
        from llm_eval.experiments.code_generation import grade as grading
        seen, removed = [], []
        line = '{"total": 2, "passed": 2, "failures": [], "load_error": null}'

        def invoke(argv, timeout):
            seen.append((argv, timeout))
            if len(seen) == 2:
                raise subprocess.TimeoutExpired(argv, timeout)
            if len(seen) == 3:
                raise KeyboardInterrupt()
            return 0, 'noise\n' + line + '\n'

        def cleanup(argv, **options):
            removed.append(argv)
        run = grading.docker_runner(IMAGE_ID, invoke, cleanup)
        paths = (self.dir / 's.py', self.dir / 't.json', 'f', 5, 2)
        self.assertEqual(run(*paths), {'kind': 'result', 'total': 2, 'passed': 2, 'failures': [], 'load_error': None})
        argv, timeout = seen[0]
        for flag in ('--rm', '--network', 'none', '--read-only', '--cap-drop', 'ALL', 'no-new-privileges', '--pids-limit', '--memory',
                     '--cpus', '--user', '--log-driver'):
            self.assertIn(flag, argv)
        self.assertEqual(argv[argv.index('--log-driver') + 1], 'none')      # the daemon keeps no copy of what a program writes
        self.assertFalse(any(part.startswith('/') and part != '/work/solution.py' and part != '/work/tests.json' for part in argv))
        self.assertNotIn('--privileged', argv)
        self.assertEqual(argv[-5:], [IMAGE_ID, '/work/solution.py', '/work/tests.json', 'f', '5'])
        self.assertEqual(sum(part.endswith(',readonly') for part in argv), 2)
        self.assertEqual(timeout, 5 * 3 + 60)
        self.assertEqual(argv[argv.index('--ulimit') + 1], 'cpu=75:75')      # the kernel enforces the same seconds as processor time
        source = Path('/data/runs/a/s.py').resolve()      # Windows puts a drive before the path and writes its own separators
        self.assertEqual(grading.mount('/data/runs/a/s.py', '/work/solution.py'), f'type=bind,source={source},target=/work/solution.py,readonly')
        self.assertIn('"source=', grading.mount('/data/runs, 2026/s.py', '/work/solution.py'))      # docker reads the value as CSV
        self.assertEqual(run(*paths), {'kind': 'timeout'})
        self.assertEqual(removed[0][:3], ['docker', 'rm', '-f'])      # a hung container is removed
        self.assertEqual(removed[0][3], seen[1][0][seen[1][0].index('--name') + 1])
        with self.assertRaises(KeyboardInterrupt):      # an interrupted job does not leave its container behind either
            run(*paths)
        self.assertEqual(removed[1][3], seen[2][0][seen[2][0].index('--name') + 1])
        with patch.object(os, 'getuid', return_value=0, create=True), patch.object(os, 'getgid', return_value=0, create=True):
            as_root = grading.docker_runner(IMAGE_ID, invoke, cleanup)
        as_root(*paths)
        self.assertEqual(seen[3][0][seen[3][0].index('--user') + 1], '10001:10001')      # never root inside the container

    def test_only_the_exact_result_line_is_accepted(self):
        from llm_eval.experiments.code_generation import grade as grading
        good = '{"total": 2, "passed": 1, "failures": [{"index": 1, "kind": "exception:KeyError"}], "load_error": null}'
        self.assertEqual(grading.parse_result('printed by a program\n' + good + '\n', 2)['failures'], [{'index': 1, 'kind': 'exception:KeyError'}])
        self.assertEqual(grading.parse_result('{"total": 2, "passed": 0, "failures": [], "load_error": "NameError"}', 2)['load_error'], 'NameError')
        for text in ('', 'not json\n', '{"total": 3, "passed": 3, "failures": [], "load_error": null}', '{"total": 2}',
                     '{"total": 2, "passed": 5, "failures": [], "load_error": null}',
                     '{"total": 2, "passed": 2, "failures": [{"index": 0, "kind": "timeout"}], "load_error": null}',
                     '{"total": 2, "passed": 1, "failures": [{"index": 1, "kind": "exception:<b>report</b>"}], "load_error": null}',
                     '{"total": 2, "passed": 1, "failures": [{"index": NaN, "kind": "timeout"}], "load_error": null}',
                     '{"total": 2, "passed": 0, "failures": [{"index": 1, "kind": "timeout"}, {"index": 1, "kind": "timeout"}], "load_error": null}',
                     '{"total": 2, "passed": 0, "failures": [], "load_error": "two words"}', '[' * 100000):
            with self.subTest(text=text[:60]):      # a program can choose the name of an exception class: it is not trusted
                self.assertIsNone(grading.parse_result(text, 2))
        run = grading.docker_runner(IMAGE_ID, lambda argv, timeout: (1, 'not json\n'), lambda argv, **options: None)
        self.assertEqual(run(self.dir / 's.py', self.dir / 't.json', 'f', 5, 2), {'kind': 'no_result', 'exit_code': 1})
        killed = grading.docker_runner(IMAGE_ID, lambda argv, timeout: (137, ''), lambda argv, **options: None)
        self.assertEqual(killed(self.dir / 's.py', self.dir / 't.json', 'f', 5, 2), {'kind': 'crashed', 'exit_code': 137})

    def test_a_container_that_started_the_program_and_gave_no_result_counts_against_the_program(self):
        from llm_eval.experiments.code_generation import grade as grading
        good = '{"total": 2, "passed": 2, "failures": [], "load_error": null}'
        self.assertEqual(grading.parse_result(grading.STARTED + '\n' + good + '\n', 2)['passed'], 2)
        paths = (self.dir / 's.py', self.dir / 't.json', 'f', 5, 2)
        for status, text in ((1, grading.STARTED + '\n'), (139, grading.STARTED + '\nSegmentation fault\n'),
                             (0, grading.STARTED + '\n{"total": 9}\n')):
            with self.subTest(status=status):      # the script wrote its start line: only the program can have ended it
                run = grading.docker_runner(IMAGE_ID, lambda argv, timeout, reply=(status, text): reply, lambda argv, **options: None)
                self.assertEqual(run(*paths), {'kind': 'crashed', 'exit_code': status})
        refused = grading.docker_runner(IMAGE_ID, lambda argv, timeout: (125, 'docker: Error response from daemon\n'), lambda argv, **options: None)
        self.assertEqual(refused(*paths), {'kind': 'no_result', 'exit_code': 125})      # no start line: the lane failed, not the program
        self.assertEqual(grading.lifetime_s(10, 11), 180)

    def test_container_output_is_read_up_to_a_limit(self):
        from llm_eval.experiments.code_generation import grade as grading
        self.assertEqual(grading.run_capped([sys.executable, '-c', 'print("one line")'], 30), (0, 'one line' + os.linesep))
        flood = 'import sys\nwhile True:\n    sys.stdout.write("x" * 65536)'
        with self.assertRaises(subprocess.TimeoutExpired):      # reading stops at the limit; the time limit ends the writer
            grading.run_capped([sys.executable, '-c', flood], 3, limit=200000)

    def test_image_is_resolved_to_an_id_or_refused(self):
        from llm_eval.experiments.code_generation import grade as grading
        self.assertEqual(grading.image_id('llm-eval-code-grader', lambda argv, **o: subprocess.CompletedProcess(argv, 0, stdout=IMAGE_ID + '\n', stderr='')),
                         IMAGE_ID)
        for invoke in (lambda argv, **o: subprocess.CompletedProcess(argv, 1, stdout='', stderr='No such image'),
                       lambda argv, **o: subprocess.CompletedProcess(argv, 0, stdout='latest\n', stderr='')):
            with self.assertRaisesRegex(ValueError, 'grading image'):
                grading.image_id('llm-eval-code-grader', invoke)

        def missing(argv, **options):
            raise FileNotFoundError('docker')
        with self.assertRaisesRegex(ValueError, 'docker is not available'):
            grading.image_id('llm-eval-code-grader', missing)
        self.assertEqual(grading.settings({}), {'image': 'llm-eval-code-grader', 'timeout_s': 10})
        for bad in ({'image': '--privileged'}, {'image': 'a b'}, {'timeout_s': 0}, {'network': 'host'}):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    grading.settings(bad)

    def attempt(self, outputs=True):
        """A finished attempt directory as the scheduler leaves it."""
        attempt = self.dir / 'campaign/experiments/code-code-generation-1/jobs/job-1/attempt-1'
        attempt.mkdir(parents=True)
        rows = [self.row(warmup=True), self.row(elapsed_s=2.0), self.row('no code', repetition=1)]
        if not outputs:
            rows = [{key: value for key, value in row.items() if key != 'output'} for row in rows]
        (attempt / 'requests.jsonl').write_text(''.join(json.dumps(row) + '\n' for row in rows), encoding='utf-8')
        write_json(attempt / 'job.json', {'job_id': 'job-1', 'experiment_id': 'code-generation', 'mode': 'generate',
                                          'parameters': {'placement': {'tier': 'small'}}})
        write_json(attempt / 'metadata.json', {'experiment_id': 'code-generation', 'benchmark': 'original-code-v1', 'synthetic': False,
                                               'identity': {'harness': 'llama.cpp', 'model': 'm'}, 'suite_sha256': sha256_file(SUITE),
                                               'measurement_sha256': 'c' * 64, 'planned_tasks': [{'task_id': t['id']} for t in self.suite['tasks']]})
        write_json(attempt / 'result.json', {'status': 'succeeded', 'placement': {'tier': 'small', 'lane': 'control', 'verdict': 'in_vram', 'weight_gib': 4.4}})
        return attempt

    def late(self, attempt, runner):
        from llm_eval.experiments.code_generation import grade as grading
        case = {'identity': {'harness': 'llama.cpp', 'model': 'm'}, 'suite': str(SUITE), 'output_manifest': str(attempt / 'requests.jsonl')}
        return grading.grade_attempt(case, self.suite, self.dir / 'graded', grading.settings({}), IMAGE_ID, runner)

    def test_grading_in_place_adds_results_to_the_rows_and_the_metadata(self):
        from llm_eval.experiments.code_generation import grade as grading
        attempt = self.attempt()
        summary = grading.grade_in_place(attempt, self.suite, grading.settings({'timeout_s': 5}), IMAGE_ID, self.runner(self.passed()))
        rows = [json.loads(line) for line in (attempt / 'requests.jsonl').read_text(encoding='utf-8').splitlines()]
        self.assertEqual([row.get('grade_status') for row in rows], [None, 'passed', 'not_run'])
        self.assertTrue(all('output' in row for row in rows))      # the local attempt keeps the programs it tested
        self.assertEqual((summary['image_id'], summary['per_call_timeout_s'], summary['graded_rows'], summary['not_run_rows'], summary['grader_errors']),
                         (IMAGE_ID, 5, 1, 1, 0))
        self.assertIn('--network', summary['container_limits'])
        self.assertEqual(read_json(attempt / 'metadata.json')['grading'], summary)
        self.assertEqual([path.name for path in attempt.iterdir() if path.name.endswith('.writing')], [])

    def test_late_grading_writes_a_new_attempt_that_names_the_graded_one(self):
        from llm_eval.experiments.code_generation.metrics import report_supplement
        attempt = self.attempt()
        before = sha256_file(attempt / 'requests.jsonl')
        result = self.late(attempt, self.runner(self.passed()))
        self.assertEqual(result['status'], 'succeeded')
        self.assertEqual(sha256_file(attempt / 'requests.jsonl'), before)      # the graded attempt is evidence: it is not changed
        rows = [json.loads(line) for line in (self.dir / 'graded/requests.jsonl').read_text(encoding='utf-8').splitlines()]
        self.assertEqual([row.get('grade_status') for row in rows], [None, 'passed', 'not_run'])
        self.assertTrue(all('output' not in row for row in rows))
        self.assertEqual(rows[1]['elapsed_s'], 2.0)      # the generation timing travels with the graded row
        metadata = read_json(self.dir / 'graded/metadata.json')
        settings = metadata['experiment_settings']
        self.assertEqual((settings['graded_job_id'], settings['graded_attempt_id'], settings['graded_requests_sha256']), ('job-1', 'attempt-1', before))
        self.assertEqual((settings['tier'], settings['placement_verdict']), ('small', 'in_vram'))
        self.assertEqual((metadata['grading']['image_id'], metadata['grading']['graded_rows']), (IMAGE_ID, 1))
        records = [{'job_id': 'g', 'attempt_id': 'a', 'record_type': 'request', 'data': row} for row in rows]
        records.append({'job_id': 'g', 'attempt_id': 'a', 'record_type': 'metadata', 'data': metadata})
        job = report_supplement(records)[0]['jobs'][0]
        self.assertEqual((job['kind'], job['graded_job_id'], job['tier'], job['placement_verdict'], job['tests_pass_tasks'], job['distinct_tasks']),
                         ('grade', 'job-1', 'small', 'in_vram', 1, 6))

    def test_late_grading_refuses_what_it_cannot_trust(self):
        with self.assertRaisesRegex(ValueError, 'does not exist'):
            self.late(self.dir / 'nowhere', self.runner())
        attempt = self.attempt(outputs=False)
        with self.assertRaisesRegex(ValueError, 'save_outputs'):
            self.late(attempt, self.runner())
        write_json(attempt / 'job.json', {'job_id': 'job-1', 'experiment_id': 'summarization', 'mode': 'evaluate'})
        with self.assertRaisesRegex(ValueError, 'code-generation'):
            self.late(attempt, self.runner())
        write_json(attempt / 'job.json', {'job_id': 'job-1', 'experiment_id': 'code-generation', 'mode': 'fixture'})
        with self.assertRaisesRegex(ValueError, 'generate attempt'):      # a fixture is graded by its own grade block
            self.late(attempt, self.runner())
        write_json(attempt / 'job.json', {'job_id': 'job-1', 'experiment_id': 'code-generation', 'mode': 'generate'})
        write_json(attempt / 'metadata.json', {'suite_sha256': 'd' * 64})
        with self.assertRaisesRegex(ValueError, 'another suite'):
            self.late(attempt, self.runner())
        write_json(attempt / 'metadata.json', {'suite_sha256': sha256_file(SUITE), 'identity': {'harness': 'ollama', 'model': 'other'}})
        with self.assertRaisesRegex(ValueError, 'identity must be that of the graded attempt'):      # no result under another model's name
            self.late(attempt, self.runner())

    def test_late_grading_takes_only_known_forms_from_the_attempt(self):
        attempt = self.attempt()
        write_json(attempt / 'result.json', {'status': 'succeeded', 'placement': {
            'tier': 'small | x', 'lane': '<b>', 'verdict': 'in_vram |\n\n# Heading', 'weight_gib': 'heavy'}})
        metadata = read_json(attempt / 'metadata.json')
        write_json(attempt / 'metadata.json', dict(metadata, planned_tasks=['not a task'], benchmark='<script>', measurement_sha256='x'))
        self.assertEqual(self.late(attempt, self.runner(self.passed()))['status'], 'succeeded')
        graded = read_json(self.dir / 'graded/metadata.json')
        settings = graded['experiment_settings']
        self.assertEqual((settings['tier'], settings['lane'], settings['placement_verdict'], settings['weight_gib'],
                          settings['graded_measurement_sha256']), ('small', 'control', None, None, None))      # the tier the job declared
        self.assertEqual((graded['benchmark'], len(graded['planned_tasks'])), ('original-code-v1', 6))      # from the suite, not the attempt

    def test_late_grading_refuses_rows_and_job_ids_it_cannot_use(self):
        attempt = self.attempt()
        rows = (attempt / 'requests.jsonl').read_text(encoding='utf-8')
        (attempt / 'requests.jsonl').write_text(rows + json.dumps({'task_id': 'another-task', 'status': 'ok'}) + '\n', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'not requests of this suite'):
            self.late(attempt, self.runner())
        (attempt / 'requests.jsonl').write_text(rows, encoding='utf-8')
        write_json(attempt / 'job.json', {'job_id': 'job | 1', 'experiment_id': 'code-generation', 'mode': 'generate'})
        with self.assertRaisesRegex(ValueError, 'job_id'):
            self.late(attempt, self.runner())

    def test_grader_failure_fails_the_job_not_the_program(self):
        result = self.late(self.attempt(), self.runner({'kind': 'no_result', 'exit_code': 125}))
        self.assertEqual((result['status'], result['grading']['grader_errors']), ('failed', 1))


@unittest.skipUnless(hasattr(signal, 'SIGALRM'), 'the container entry point is POSIX-only: it runs in a Linux container')
class ContainerEntryPointTests(unittest.TestCase):
    """run_tests.py is what the container runs. Here it runs programs written in this repository only, never a model's."""
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)
        self.tests = self.dir / 'tests.json'
        write_json(self.tests, {'calls': [{'args': [1, 2], 'expected': 3}, {'args': [1.5, 1.5], 'expected': 3.0},
                                          {'args': [[1], [2]], 'expected': [1, 2]}, {'args': ['a', 1], 'raises': 'TypeError'}]})

    def script(self, code, entry='add', timeout=2):
        solution = self.dir / 'solution.py'
        solution.write_text(code, encoding='utf-8')
        return subprocess.run([sys.executable, '-s', '-P', str(RUN_TESTS), str(solution), str(self.tests), entry, str(timeout)],
                              capture_output=True, text=True, timeout=180, env=dict(os.environ, PYTHONHASHSEED='0'))

    def run_tests(self, code, entry='add', timeout=2):
        done = self.script(code, entry, timeout)
        self.assertEqual(done.returncode, 0, done.stderr)
        lines = done.stdout.splitlines()
        self.assertEqual((lines[0], len(lines)), ('{"started": true}', 2))      # the start line and one result, whatever the program printed
        return json.loads(lines[1])

    def test_counts_results_exceptions_and_wrong_types(self):
        self.assertEqual(self.run_tests('def add(a, b):\n    return a + b\n'), {'total': 4, 'passed': 4, 'failures': [], 'load_error': None})
        wrong = self.run_tests('def add(a, b):\n    print("noise")\n    return 3\n')
        self.assertEqual((wrong['passed'], [f['kind'] for f in wrong['failures']]), (2, ['wrong_result', 'no_exception']))      # 3 equals 3.0
        self.assertEqual(self.run_tests('def add(a, b):\n    return str(a + b)\n')['passed'], 1)      # '3' is not 3
        raised = self.run_tests('def add(a, b):\n    raise KeyError(a)\n')
        self.assertEqual((raised['passed'], raised['failures'][0]['kind']), (0, 'exception:KeyError'))

    def test_an_expected_exception_is_matched_as_except_would_match_it(self):
        guard = 'def add(a, b):\n    if isinstance(a, str):\n        raise {0}(a)\n    return a + b\n'
        subclass = self.run_tests('class Refused(TypeError):\n    pass\n' + guard.format('Refused'))
        self.assertEqual(subclass['passed'], 4)      # a subclass of TypeError is a TypeError
        namesake = self.run_tests('class TypeError(Exception):\n    pass\n' + guard.format('TypeError'))
        self.assertEqual((namesake['passed'], namesake['failures'][0]['kind']), (3, 'exception:TypeError'))      # a class of the same name is not

    def test_load_errors_exits_and_hangs_are_contained(self):
        self.assertEqual(self.run_tests('def other():\n    pass\n')['load_error'], 'NameError')
        self.assertEqual(self.run_tests('def add(a, b)\n')['load_error'], 'SyntaxError')
        self.assertEqual(self.run_tests('import sys\nsys.exit(0)\n')['load_error'], 'SystemExit')
        self.assertEqual(self.run_tests('while True:\n    pass\n', timeout=1)['load_error'], 'CallTimeout')
        hung = self.run_tests('def add(a, b):\n    while True:\n        pass\n', timeout=1)
        self.assertEqual((hung['passed'], {f['kind'] for f in hung['failures']}), (0, {'timeout'}))
        quits = self.run_tests('def add(a, b):\n    raise SystemExit(0)\n')
        self.assertEqual((quits['passed'], quits['failures'][0]['kind']), (0, 'exception:SystemExit'))
        swallowed = self.run_tests('def add(a, b):\n    while True:\n        try:\n            while True:\n                pass\n'
                                   '        except Exception:\n            continue\n', timeout=1)
        self.assertEqual({f['kind'] for f in swallowed['failures']}, {'timeout'})      # `except Exception` does not swallow the limit
        named = self.run_tests('def add(a, b):\n    raise type("report | <b>text</b>", (Exception,), {})()\n')
        self.assertEqual({f['kind'] for f in named['failures']}, {'exception:other'})      # a class name is not passed on as text

    def test_a_program_that_ends_the_script_leaves_the_start_line_alone(self):
        done = self.script('import os\ndef add(a, b):\n    os._exit(3)\n')
        self.assertEqual((done.returncode, done.stdout), (3, '{"started": true}\n'))      # the harness counts this against the program

    @unittest.skipUnless(sys.platform.startswith('linux'), 'the address-space limit is enforced on Linux, where the container runs')
    def test_a_program_that_fills_memory_fails_its_calls(self):
        programs = {'large objects': 'def add(a, b):\n    data = []\n    while True:\n        data.append("x" * 1048576)\n',
                    'small objects': 'def add(a, b):\n    parts = []\n    while True:\n        parts.append(str(len(parts)) + "x")\n',
                    'kept in a global': '_memo = {}\ndef add(a, b):\n    n = 0\n    while True:\n        _memo[(str(a), n)] = [n]\n        n += 1\n',
                    # an object that fills memory again while the failed call lets go of it: the program is not called again
                    'taken back': ('_keep = []\nclass Greedy:\n    def __del__(self):\n        try:\n            while True:\n'
                                   '                _keep.append(str(len(_keep)) + "y")\n        except MemoryError:\n            pass\n'
                                   'def add(a, b):\n    hold = Greedy()\n    while True:\n        _keep.append(str(len(_keep)) + "x")\n')}
        for name, code in programs.items():
            with self.subTest(program=name):      # the script keeps a reserve, so that it can still record the failure
                filled = self.run_tests(code, timeout=60)
                self.assertEqual((filled['passed'], {f['kind'] for f in filled['failures']}), (0, {'exception:MemoryError'}))
        at_load = self.run_tests('_data = []\nwhile True:\n    _data.append(str(len(_data)) + "z")\n', timeout=60)
        self.assertEqual(at_load['load_error'], 'MemoryError')

    def test_one_program_gets_one_result(self):
        write_json(self.tests, {'calls': [{'args': [['b', 'a', 'c', 'd', 'e', 'f'], 3], 'expected': ['a', 'b', 'c']}]})
        by_set_order = 'def add(words, k):\n    return list(set(words))[:k]\n'
        self.assertEqual(len({json.dumps(self.run_tests(by_set_order)) for _ in range(4)}), 1)      # the hash seed is fixed
        dockerfile = (ROOT / 'containers/code-generation/Dockerfile').read_text(encoding='utf-8')
        self.assertIn('PYTHONHASHSEED=0', dockerfile)
        self.assertIn('ENTRYPOINT ["python", "-s", "-P", "/opt/grader/run_tests.py"]', dockerfile)      # -I would ignore the seed

    def test_reference_solutions_pass_their_hidden_tests(self):
        from llm_eval.experiments.code_generation.workload import load_suite
        for task in load_suite(SUITE)['tasks']:
            with self.subTest(task=task['id']):
                done = subprocess.run([sys.executable, '-s', '-P', str(RUN_TESTS), task['_solution_path'], task['_tests_path'], task['entry_point'], '5'],
                                      capture_output=True, text=True, timeout=60, env=dict(os.environ, PYTHONHASHSEED='0'))
                result = json.loads(done.stdout.splitlines()[-1])
                self.assertEqual((result['passed'], result['failures'], result['load_error']), (result['total'], [], None))


class Model(BaseHTTPRequestHandler):
    """A loopback server that answers each task with its reference solution: as an OpenAI-compatible stream, or in
    Ollama's own protocol on /api/chat, where a request without messages asks only for the model to be loaded."""
    protocol_version = 'HTTP/1.1'
    replies, seen, options, fail, refuse_load = {}, [], [], False, False

    def log_message(self, *args):
        pass

    def reply(self, status, body, kind):
        self.send_response(status)
        self.send_header('Content-Type', kind)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Connection', 'close')
        self.end_headers()
        self.wfile.write(body)
        self.close_connection = True

    def do_POST(self):
        payload = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        ollama = self.path == '/api/chat'
        load = ollama and not payload['messages']
        self.seen.append('load' if load else 'chat')
        self.options.append(payload.get('options'))
        if self.fail or (load and self.refuse_load):
            return self.reply(500, b'{"error": "model requires more system memory than is available"}', 'application/json')
        if load:
            return self.reply(200, json.dumps({'model': payload['model'], 'done': True, 'done_reason': 'load'}).encode(), 'application/json')
        prompt = payload['messages'][-1]['content']
        answer = next((reply for signature, reply in self.replies.items() if signature in prompt), 'no code')
        if ollama:
            events = [{'message': {'role': 'assistant', 'content': answer}, 'done': False},
                      {'message': {'role': 'assistant', 'content': ''}, 'done': True, 'done_reason': 'stop', 'prompt_eval_count': 120, 'eval_count': 40}]
            return self.reply(200, ''.join(json.dumps(event) + '\n' for event in events).encode(), 'application/x-ndjson')
        events = [{'choices': [{'delta': {'content': answer}}]},
                  {'choices': [{'delta': {}, 'finish_reason': 'stop'}], 'usage': {'prompt_tokens': 120, 'completion_tokens': 40}}]
        self.reply(200, (''.join('data: ' + json.dumps(event) + '\n\n' for event in events) + 'data: [DONE]\n\n').encode(), 'text/event-stream')


class GenerateTests(unittest.TestCase):
    def setUp(self):
        from llm_eval.experiments.code_generation.workload import fixture_response, load_suite
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)
        self.handler = type('PerTestModel', (Model,), {'seen': [], 'options': [], 'replies': {
            f'def {task["entry_point"]}(': fixture_response(task) for task in load_suite(SUITE)['tasks']}})
        self.server = ThreadingHTTPServer(('127.0.0.1', 0), self.handler)
        thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        thread.start()
        self.addCleanup(thread.join)
        self.addCleanup(self.server.server_close)
        self.addCleanup(self.server.shutdown)
        self.state = self.dir / 'state.json'
        write_json(self.state, {'plan': {'platform': 'llama.cpp', 'os_id': 'ubuntu-26.04-native'}, 'python': sys.executable})

    def case(self, tier='small', gib=4.4, **changes):
        write_json(self.dir / 'model.lock.json', lock_of(gib))
        case = {'identity': {'harness': 'llama.cpp', 'model': 'fixture-coder'}, 'suite': str(SUITE), 'synthetic': False,
                'save_outputs': True, 'repeats': 1, 'warmups': 0, 'max_output_tokens': 512,
                'config': {'platform': 'llama.cpp', 'protocol': 'openai',
                           'endpoint': f'http://127.0.0.1:{self.server.server_port}/v1/chat/completions',
                           'model_id': 'fixture-coder', 'served_model': 'fixture-coder', 'model_revision': 'a' * 40,
                           'model_sha256': f'{1:064x}', 'template_sha256': 'c' * 64, 'backend_version': 'protocol-test',
                           'quantization': 'Q4_K_M', 'context_tokens': 4096, 'timeout_s': 5, 'os_id': 'ubuntu-26.04-native',
                           'hardware_profile': 'msi-raider-18-hx-ai', 'placement_notes': 'Protocol fixture server; scripted GPU readings'},
                'installation_state': str(self.state),
                'placement': {'tier': tier, 'artifact_root': str(self.dir / 'model'), 'artifact_lock': str(self.dir / 'model.lock.json'),
                              'launch': {'model_file': 'model.gguf', 'gpu_layers': 999 if tier in ('small', 'medium', 'large') else 24}}}
        case.update(changes)
        return case

    def run_case(self, case, used=(1000.0, 6200.0), log=LOG_FULL, failure=None, image=None):
        from llm_eval.experiments import code_generation as plugin
        from llm_eval.experiments.code_generation import grade as grading
        self.events, loaded = [], []

        def snapshot():
            return [{'index': '0', 'name': GPU_NAME, 'driver_version': '999.99', 'total_mib': 24463.0,
                     'used_mib': used[1] if loaded else used[0], 'utilization_pct': 0.0, 'power_w': None, 'temperature_c': None, 'sm_clock_mhz': None}]

        @contextlib.contextmanager
        def backend(config, state, workdir):
            self.events.append('backend start')
            self.launched = dict(config)
            workdir.mkdir(parents=True)
            (workdir / 'backend.log').write_text(log, encoding='utf-8')
            if failure:
                raise failure
            config['backend_pid'] = 4242
            loaded.append(True)
            try:
                yield
            finally:
                loaded.clear()
                self.events.append('backend stop')

        def runner(solution, tests, entry_point, timeout, count):
            self.events.append('grade ' + entry_point)
            return {'kind': 'result', 'total': count, 'passed': count, 'failures': [], 'load_error': None}
        job = {'job_id': 'job-1', 'experiment_id': 'code-generation', 'mode': 'generate', 'parameters': case}
        self.out = self.dir / 'attempt'
        with patch('llm_eval.telemetry.gpu_snapshot', side_effect=snapshot), patch('llm_eval.launch.managed_backend', side_effect=backend), \
                patch('llm_eval.artifacts.verify_artifact', return_value=1) as self.verified, \
                patch.object(grading, 'image_id', side_effect=image or (lambda name: IMAGE_ID)), \
                patch.object(grading, 'docker_runner', return_value=runner):
            return plugin.execute(job, self.out, ROOT)

    def rows(self):
        return [json.loads(line) for line in (self.out / 'requests.jsonl').read_text(encoding='utf-8').splitlines()]

    def test_small_tier_is_measured_inside_vram_through_a_managed_backend(self):
        result = self.run_case(self.case())
        self.assertEqual(result['status'], 'succeeded')
        placement = result['placement']
        self.assertEqual((placement['tier'], placement['lane'], placement['verdict'], placement['placement'], placement['conforms']),
                         ('small', 'control', 'in_vram', 'all_layers_on_gpu', True))
        self.assertEqual((placement['baseline_used_mib'], placement['peak_used_mib'], placement['gpu_rise_mib']), (1000.0, 6200.0, 5200.0))
        self.assertEqual(self.events, ['backend start', 'backend stop'])
        self.assertEqual((self.launched['artifact_root'], self.launched['launch']['gpu_layers'], self.launched['artifact_lock']),
                         (str(self.dir / 'model'), 999, str(self.dir / 'model.lock.json')))
        self.verified.assert_called_once()
        self.assertEqual(self.verified.call_args.args[2:], (False, 24))      # an in-VRAM tier does not ask for weights beyond VRAM
        rows = self.rows()
        self.assertEqual(len(rows), 6)
        self.assertTrue(all(row['status'] == 'ok' and row['static_pass'] and row['output'].startswith('```python') for row in rows))
        self.assertTrue(all(row['grade_status'] is None and row['completion_tokens'] == 40 for row in rows))
        metadata = read_json(self.out / 'metadata.json')
        self.assertEqual(metadata['experiment_settings']['placement']['tier'], 'small')
        self.assertEqual(metadata['config']['backend_pid'], 4242)
        self.assertNotIn('launch', metadata['config'])
        self.assertGreaterEqual(len(read_json(self.out / 'placement/telemetry.json')), 3)      # the samples the record is computed from
        self.assertTrue({'disk_read_load_gib', 'disk_read_run_gib', 'sampled_swap_activity'} <= set(placement))
        self.assertEqual(self.handler.seen, ['chat'] * 6)

    def test_a_server_that_answers_no_request_gets_no_placement_verdict(self):
        self.handler.fail = True
        result = self.run_case(self.case('xlarge', 40), used=(1000.0, 21000.0), log=LOG_SPLIT)
        self.assertEqual((result['status'], result['reason'], result['placement']['verdict'], result['placement']['conforms']),
                         ('failed', 'no_served_requests', 'load_failed', False))      # ready, and then nothing: there is no run to place
        self.assertEqual(({row['status'] for row in self.rows()}, len(self.rows())), ({'error'}, 6))      # the failed requests are kept

    def test_ollama_loads_the_model_before_the_first_request(self):
        case = self.case('2xlarge', 100, identity={'harness': 'ollama', 'model': 'fixture-coder'})
        case['config'].update(platform='ollama', protocol='ollama', endpoint=f'http://127.0.0.1:{self.server.server_port}/api/chat')
        result = self.run_case(case, used=(1000.0, 21000.0), log='')
        self.assertEqual((result['status'], result['placement']['lane']), ('succeeded', 'disk'))
        self.assertEqual((self.handler.seen[:2], self.handler.seen.count('load'), len(self.rows())), (['load', 'chat'], 1, 6))
        self.assertTrue(all(row['status'] == 'ok' and row['completion_tokens'] == 40 for row in self.rows()))
        # Ollama loads the model again when a load option differs, and that load would fall into the measured run
        for setting in (None, 'disabled'):
            with self.subTest(setting=setting):
                shutil.rmtree(self.out)
                self.handler.options.clear()
                case['config'].update({'speculative_decoding': setting} if setting else {})
                self.assertEqual(self.run_case(case, used=(1000.0, 21000.0), log='')['status'], 'succeeded')
                load, *chats = [{k: sent.get(k) for k in ('num_ctx', 'draft_num_predict')} for sent in self.handler.options]
                self.assertEqual(load, {'num_ctx': 4096, 'draft_num_predict': 0 if setting else None})
                self.assertEqual(chats, [load] * 6)
        shutil.rmtree(self.out)
        self.handler.refuse_load = True      # Ollama loads on request: a refusal is a load failure, found before the suite runs
        refused = self.run_case(case, used=(1000.0, 21000.0), log='')
        self.assertEqual((refused['status'], refused['reason'], refused['placement']['verdict'], refused['placement']['error_type']),
                         ('failed', 'model_load_failed', 'load_failed', 'ModelLoadRefused'))
        self.assertEqual((self.rows(), self.events), ([], ['backend start', 'backend stop']))

    def test_a_graded_run_tests_the_programs_after_the_backend_stopped(self):
        from llm_eval.experiments.code_generation.metrics import report_supplement
        result = self.run_case(self.case(grade={'timeout_s': 5}))
        self.assertEqual(result['status'], 'succeeded')
        self.assertEqual(self.events[:2], ['backend start', 'backend stop'])
        self.assertEqual(len(self.events), 8)
        rows = self.rows()
        self.assertTrue(all(row['grade_status'] == 'passed' and row['tests_pass'] and row['quality_basis'] == 'hidden_tests' for row in rows))
        record = read_json(self.out / 'metadata.json')['grading']
        self.assertEqual((record['image_id'], record['graded_rows'], record['per_call_timeout_s']), (IMAGE_ID, 6, 5))
        self.assertEqual(result['grading'], record)
        data, markdown = report_supplement(
            [{'job_id': 'job-1', 'attempt_id': 'a', 'record_type': 'request', 'data': row} for row in rows]
            + [{'job_id': 'job-1', 'attempt_id': 'a', 'record_type': 'metadata', 'data': read_json(self.out / 'metadata.json')},
               {'job_id': 'job-1', 'attempt_id': 'a', 'record_type': 'metadata', 'data': result}])
        self.assertEqual((data['jobs'][0]['pass_at_1'], data['jobs'][0]['tier'], data['jobs'][0]['placement_verdict']), (1, 'small', 'in_vram'))
        self.assertIn('| job-1 | generate | small | in_vram | 6 | 6/6 | 6/6 | 6/6 |', markdown)

    def test_a_missing_grading_image_stops_the_job_before_the_model_is_loaded(self):
        def missing(name):
            raise ValueError('Cannot resolve the grading image ' + name)
        with self.assertRaisesRegex(ValueError, 'grading image'):
            self.run_case(self.case(grade={}), image=missing)
        self.assertEqual(self.events, [])

    def test_a_run_that_cannot_end_inside_vram_starts_no_server(self):
        from llm_eval.experiments.code_generation.metrics import report_supplement
        result = self.run_case(self.case(), used=(None, None))      # no reading to judge the run by
        self.assertEqual((result['status'], result['reason'], result['placement']['verdict']), ('failed', 'gpu_memory_unobserved', 'not_in_vram'))
        self.assertEqual(self.events, [])
        self.verified.assert_not_called()      # and the artifact was not hashed for nothing
        self.assertEqual(len(read_json(self.out / 'metadata.json')['planned_tasks']), 6)
        shutil.rmtree(self.out)
        result = self.run_case(self.case('large', 18.5), used=(9000.0, 9000.0))      # 18.5 GiB do not fit beside 9 GiB in use
        self.assertEqual((result['reason'], self.events), ('artifact_exceeds_free_vram', []))
        data, _ = report_supplement([{'job_id': 'job-1', 'attempt_id': 'a', 'record_type': 'metadata', 'data': read_json(self.out / 'metadata.json')},
                                     {'job_id': 'job-1', 'attempt_id': 'a', 'record_type': 'metadata', 'data': result}])
        self.assertEqual((data['jobs'][0]['tier'], data['jobs'][0]['placement_verdict'], data['jobs'][0]['failed_or_missing_tasks']),
                         ('large', 'not_in_vram', 6))

    def test_a_line_separator_in_a_reply_does_not_split_its_row(self):
        signature = 'def collapse_spaces('
        self.handler.replies[signature] = self.handler.replies[signature].replace('```python\n', '```python\n# first\u2028second\n')
        result = self.run_case(self.case())
        self.assertEqual(result['status'], 'succeeded')
        text = (self.out / 'requests.jsonl').read_text(encoding='utf-8')
        self.assertNotIn('\u2028', text)      # written escaped, so the report builder reads one row for one line
        self.assertEqual(len(text.splitlines()), 6)
        self.assertTrue(any('\u2028' in row['output'] for row in self.rows()))      # and the reply itself is unchanged

    def test_a_run_that_left_vram_fails_its_tier(self):
        result = self.run_case(self.case(), used=(1000.0, 3000.0), log='load_tensors: offloaded 10/29 layers to GPU\n')
        self.assertEqual((result['status'], result['reason'], result['placement']['verdict']), ('failed', 'layers_on_cpu', 'not_in_vram'))
        self.assertEqual(len(self.rows()), 6)      # the measurements are kept; the tier claim is not

    def test_offloaded_tier_requires_weights_beyond_vram_and_reports_paging(self):
        result = self.run_case(self.case('xlarge', 40), used=(1000.0, 21000.0), log=LOG_SPLIT)
        self.assertEqual((result['status'], result['placement']['lane'], result['placement']['verdict'][:10]), ('succeeded', 'offload', 'offloaded_'))
        self.assertEqual(self.verified.call_args.args[2:], (True, 24))      # the model-offloading rule: weights must exceed VRAM
        self.assertEqual((self.launched['launch']['gpu_layers'], self.launched['load_timeout_s']), (24, 900))

    def test_a_backend_that_cannot_load_the_tier_keeps_the_denominators(self):
        from llm_eval.experiments.code_generation.metrics import report_supplement
        result = self.run_case(self.case('2xlarge', 100), log='error loading model: failed to allocate\n', failure=RuntimeError('exited'))
        self.assertEqual((result['status'], result['reason'], result['placement']['verdict'], result['placement']['error_type']),
                         ('failed', 'model_load_failed', 'load_failed', 'RuntimeError'))
        metadata = read_json(self.out / 'metadata.json')
        self.assertEqual(len(metadata['planned_tasks']), 6)
        self.assertEqual(self.rows(), [])
        data, _ = report_supplement([{'job_id': 'job-1', 'attempt_id': 'a', 'record_type': 'metadata', 'data': metadata},
                                     {'job_id': 'job-1', 'attempt_id': 'a', 'record_type': 'metadata', 'data': result}])
        self.assertEqual((data['jobs'][0]['distinct_tasks'], data['jobs'][0]['failed_or_missing_tasks'], data['jobs'][0]['placement_verdict']),
                         (6, 6, 'load_failed'))

    def test_a_slow_load_is_a_tier_result_and_a_wrong_case_is_not(self):
        case = self.case('2xlarge', 100)
        case['placement']['load_timeout_s'] = 7200
        result = self.run_case(case, failure=TimeoutError('Backend startup deadline exceeded'))
        self.assertEqual((result['placement']['verdict'], result['placement']['reason'], result['placement']['error_type']),
                         ('load_failed', 'backend_start_failed', 'TimeoutError'))
        self.assertEqual(self.launched['load_timeout_s'], 7200)
        shutil.rmtree(self.out)
        with self.assertRaisesRegex(ValueError, 'already in use'):      # a fault of the setup is an error, never a result
            self.run_case(self.case('2xlarge', 100), failure=ValueError('Selected port is already in use'))
        self.assertFalse((self.out / 'metadata.json').exists())
        state = self.state
        self.state = self.dir / 'absent-state.json'
        with self.assertRaisesRegex(ValueError, 'No installation state'):
            self.run_case(self.case())
        self.state = state

    def test_unresolved_examples_and_missing_locks_never_start_a_backend(self):
        for key, value in (('model_revision', 'REPLACE_WITH_EXACT_MODEL_REVISION'), ('backend_version', 'unknown'), ('served_model', 'latest')):
            case = self.case()
            case['config'][key] = value      # every value the shared request loop would refuse, before a model is loaded
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, 'placeholders'):
                self.run_case(case)
        case = self.case()
        case['placement']['launch']['model_file'] = 'REPLACE_WITH_WEIGHT_FILE_NAME.gguf'
        with self.assertRaisesRegex(ValueError, 'placeholders'):
            self.run_case(case)
        case = self.case()
        case['placement']['artifact_lock'] = str(self.dir / 'absent.lock.json')
        with self.assertRaisesRegex(ValueError, 'must exist at run time'):
            self.run_case(case)
        self.assertEqual(self.events, [])

    def test_validation_separates_the_modes(self):
        from llm_eval.experiments import code_generation as plugin
        plugin.validate(self.case(), ROOT, 'generate')
        for change, message in (({'save_outputs': False}, 'save_outputs'), ({'synthetic': True}, 'synthetic'), ({'grade': {'network': 'host'}}, 'Unknown fields')):
            with self.subTest(change=change):
                with self.assertRaisesRegex(ValueError, message):
                    plugin.validate(self.case(**change), ROOT, 'generate')
        case = self.case()
        del case['placement']
        with self.assertRaises(ValueError):
            plugin.validate(case, ROOT, 'generate')
        fixture = {'identity': {'harness': 'fixture', 'model': 'original-code-v1'}, 'suite': str(SUITE), 'synthetic': True}
        plugin.validate(fixture, ROOT, 'fixture')
        with self.assertRaisesRegex(ValueError, 'no placement'):
            plugin.validate(dict(fixture, placement=self.case()['placement']), ROOT, 'fixture')
        with self.assertRaisesRegex(ValueError, 'no installation state'):
            plugin.validate(dict(fixture, installation_state=str(self.state)), ROOT, 'fixture')
        with self.assertRaisesRegex(ValueError, 'save_outputs'):
            plugin.validate(dict(fixture, grade={}), ROOT, 'fixture')
        grade = {'identity': {'harness': 'llama.cpp', 'model': 'm'}, 'suite': str(SUITE), 'output_manifest': str(self.dir / 'a/requests.jsonl')}
        plugin.validate(grade, ROOT, 'grade')
        for change in ({'output_manifest': str(self.dir / 'a/metadata.json')}, {'synthetic': True}, {'placement': {}}, {'grade': {'image': '-v'}}):
            with self.subTest(change=change):
                with self.assertRaises(ValueError):
                    plugin.validate(dict(grade, **change), ROOT, 'grade')
        self.assertEqual(plugin.setup_platforms(self.case(), 'generate'), ['llama.cpp'])
        self.assertEqual((plugin.setup_platforms(fixture, 'fixture'), plugin.setup_platforms(grade, 'grade')), ([], []))
        self.assertEqual((plugin.host_requirements({}, 'generate'), plugin.host_requirements({}, 'grade')),
                         ({'gpu': True, 'docker': False}, {'gpu': False, 'docker': True}))
        self.assertEqual(plugin.host_requirements({'grade': {}}, 'fixture'), {'gpu': False, 'docker': True})      # grading needs Docker
        self.assertEqual(len(plugin.input_files(fixture, ROOT, 'fixture')), 13)      # the suite, six test files, six solutions


class CampaignTests(unittest.TestCase):
    def test_registered_with_a_preset_and_an_index_line(self):
        from llm_eval.experiments import REGISTRY
        from llm_eval.orchestration.quickstart import PRESETS
        from llm_eval.reporting.recommend import EXPERIMENTS
        from llm_eval.reporting.task_scores import SUPPLEMENTS, describe
        self.assertEqual(REGISTRY['code-generation'], 'llm_eval.experiments.code_generation')
        self.assertEqual(PRESETS['code-generation'], 'campaigns/code-generation-smoke.json')
        self.assertEqual(EXPERIMENTS['code-generation'][0], 'Code generation')
        self.assertEqual(SUPPLEMENTS['code-generation'], 'jobs')
        graded = {'graded_tasks': 6, 'tests_pass_tasks': 5, 'distinct_tasks': 6, 'static_pass_tasks': 6, 'tier': 'xlarge', 'placement_verdict': 'offloaded_resident'}
        self.assertEqual(describe('code-generation', graded),
                         '5/6 tasks pass hidden tests, static checks 6/6, tier xlarge (offloaded_resident)')
        self.assertEqual(describe('code-generation', {'graded_tasks': 0, 'distinct_tasks': 6, 'static_pass_tasks': 4}),
                         'hidden tests not run, static checks 4/6, tier n/a (placement not recorded)')

    def test_readiness_asks_for_docker_when_a_job_grades(self):
        from llm_eval import readiness
        job = {'hardware_config_id': 'a', 'hardware': {'os_id': 'ubuntu-26.04-native', 'hardware_profile': 'msi-raider-18-hx-ai'},
               'target': {'transport': 'local'}, 'experiment_id': 'code-generation', 'mode': 'fixture',
               'parameters': {'synthetic': True, 'grade': {}}}
        arguments = readiness.parser().parse_args(['--campaign', 'c.json'])
        with patch('llm_eval.orchestration.planner.compile_campaign', return_value={'jobs': [job]}):
            graded = readiness.select(arguments, ROOT)
            job['parameters'] = {'synthetic': True}
            plain = readiness.select(arguments, ROOT)
        self.assertEqual((graded['needs_docker'], graded['needs_gpu'], plain['needs_docker']), (True, False, False))
        self.assertTrue({'docker-cli', 'docker-daemon'} <= {check.id for check in readiness.build_checks(ROOT, graded)})
        self.assertFalse({'docker-cli', 'docker-daemon'} & {check.id for check in readiness.build_checks(ROOT, plain)})
        smoke = readiness.select(readiness.parser().parse_args(['--campaign', str(ROOT / 'campaigns/code-generation-smoke.json')]), ROOT)
        self.assertFalse(smoke['needs_docker'])      # the fixture campaign grades nothing

    def test_fixture_scheduler_report_and_redaction(self):
        from llm_eval.orchestration.planner import compile_campaign
        from llm_eval.orchestration.scheduler import initialize, run_campaign
        from llm_eval.reporting.publish import validate_bundle
        with tempfile.TemporaryDirectory() as temp:
            # Exercise the real worker subprocess. The synthetic flag bypasses only hardware preflight.
            inventory = read_json(ROOT / 'configs/targets/local.example.json')
            inventory['targets']['raider']['lock_root'] = str(Path(temp) / 'locks')
            write_json(Path(temp) / 'inventory.json', inventory)
            campaign = read_json(ROOT / 'campaigns/code-generation-smoke.json')
            campaign['inventory'] = 'inventory.json'
            write_json(Path(temp) / 'campaign.json', campaign)
            plan = compile_campaign(Path(temp) / 'campaign.json', ROOT)
            job = plan['jobs'][0]
            self.assertEqual(sum(Path(item['path']).parent.name in ('tests', 'solutions') for item in job['input_files']), 12)
            directory = initialize(plan, Path(temp) / 'runs')
            self.assertEqual(run_campaign(directory), 0)
            self.assertEqual(run_campaign(directory), 0)
            experiment = directory / 'experiments' / plan['experiments'][0]['experiment_run_id']
            spec, manifest, _ = validate_bundle(experiment / 'report')
            destination = experiment / 'report/bundle' / spec['report_path']
            data = read_json(destination / 'code-generation-summary.json')['jobs'][0]
            self.assertEqual((data['kind'], data['distinct_tasks'], data['static_pass_rate'], data['format_valid_tasks']), ('fixture', 6, 1, 6))
            self.assertEqual((data['graded_tasks'], data['pass_at_1'], data['tier']), (0, None, None))
            self.assertEqual(data['timing_all_measured_repetitions']['requests'], 0)
            self.assertTrue(manifest['synthetic'])
            raw = gzip.decompress((destination / 'raw/measurements.jsonl.gz').read_bytes()).decode()
            rows = [json.loads(line)['data'] for line in raw.splitlines() if json.loads(line)['record_type'] == 'request']
            self.assertEqual(len(rows), 12)
            self.assertTrue(all(row['elapsed_s'] is None and 'output' not in row for row in rows))
            self.assertNotIn('def collapse_spaces', raw)      # a published bundle holds hashes, never programs
            attempt = next((directory / 'experiments').glob('*/jobs/*/*/requests.jsonl'))
            self.assertIn('def collapse_spaces', attempt.read_text(encoding='utf-8'))      # the local attempt keeps them for grading
            state = read_json(directory / 'campaign.json')
            self.assertEqual(len(state['jobs'][job['job_id']]['attempts']), 1)


def cases_script():
    """scripts/code_generation_cases.py as a module: it is a script, not part of the package."""
    spec = importlib.util.spec_from_file_location('code_generation_cases', ROOT / 'scripts/code_generation_cases.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ExampleTests(unittest.TestCase):
    def test_matrix_names_one_primary_model_for_every_tier_and_known_origins(self):
        from llm_eval.core.contracts import identifier
        from llm_eval.experiments.code_generation import placement as tiers
        from llm_eval.reporting.index import origins
        script = cases_script()
        matrix = read_json(EXPERIMENT / 'matrix.json')
        self.assertEqual(tuple(matrix['tiers']), tiers.TIERS)
        self.assertEqual(sorted(model['tier'] for model in matrix['models'] if model.get('primary')), sorted(tiers.TIERS))
        labels = [script.label(model) for model in matrix['models']]
        self.assertEqual(len(labels), len(set(labels)))
        known = origins(ROOT)
        for model in matrix['models']:
            with self.subTest(model=script.label(model)):
                identifier(script.label(model))
                self.assertIn(script.label(model), known)      # a model without an origin shows as "not recorded"
                self.assertIn(model['id'], known)
        self.assertEqual({harness['platform'] for harness in matrix['harnesses']}, set(tiers.FULL_GPU))
        ports = [harness['endpoint'].split(':')[2].split('/')[0] for harness in matrix['harnesses']]
        self.assertEqual(len(ports), len(set(ports)))
        self.assertNotIn('11434', ports)      # the port of an Ollama the owner may run: a managed server never takes it

    def test_checked_in_examples_are_what_the_matrix_generates(self):
        script = cases_script()
        with contextlib.redirect_stdout(None):
            self.assertEqual(script.main(['--check']), 0)
        files = script.examples(read_json(EXPERIMENT / 'matrix.json'))
        self.assertEqual(len(files), 38)      # 25 cases, the manifest, three inventories and nine campaigns
        aliases = read_json(EXPERIMENT / 'experiment.json')['cases']
        self.assertEqual(len(aliases), 27)
        self.assertEqual((aliases['fixture'], aliases['grade']), ('cases/fixture.json', 'cases/grade.example.json'))
        self.assertEqual({data['parameters']['config']['speculative_decoding'] for data in files.values() if 'parameters' in data}, {'disabled'})

    def test_every_os_example_plans_every_tier_on_every_harness(self):
        from llm_eval.orchestration.planner import compile_campaign
        expected = {'in-vram': ({'small', 'medium', 'large'}, 15), 'xlarge': ({'xlarge'}, 5), '2xlarge': ({'2xlarge'}, 5)}
        for hardware in ('raider-windows', 'raider-wsl', 'raider-ubuntu'):
            for group, (tier_names, count) in expected.items():
                with self.subTest(hardware=hardware, group=group):
                    jobs = compile_campaign(ROOT / f'configs/examples/code-generation/{hardware}/campaign-{group}.json', ROOT)['jobs']
                    self.assertEqual(len(jobs), count)
                    self.assertTrue(all(job['status'] == 'planned' and job['mode'] == 'generate' and job['hardware_config_id'] == hardware for job in jobs))
                    self.assertEqual({job['parameters']['placement']['tier'] for job in jobs}, tier_names)
                    self.assertEqual({job['parameters']['identity']['harness'] for job in jobs},
                                     {'llama.cpp', 'ik_llama.cpp', 'koboldcpp', 'lmstudio', 'ollama'})
                    self.assertTrue(all(job['parameters']['save_outputs'] for job in jobs))
                    images = {job['parameters'].get('grade', {}).get('image') for job in jobs}      # beyond VRAM a later job grades
                    self.assertEqual(images, {'llm-eval-code-grader'} if group == 'in-vram' else {None})
                    suite_files = [item for job in jobs[:1] for item in job['input_files'] if Path(item['path']).parent.name in ('tests', 'solutions')]
                    self.assertEqual(len(suite_files), 12)
                    self.assertTrue(all(item['sha256'] == sha256_file(item['path']) for item in suite_files))

    def test_example_cases_refuse_to_run_until_their_pins_are_resolved(self):
        from llm_eval.experiments import code_generation as plugin
        from llm_eval.orchestration.planner import compile_campaign
        jobs = compile_campaign(ROOT / 'configs/examples/code-generation/raider-windows/campaign-in-vram.json', ROOT)['jobs']
        for job in jobs[:5]:
            with self.subTest(case=job['case_id']), tempfile.TemporaryDirectory() as directory:
                with patch('llm_eval.launch.managed_backend', side_effect=AssertionError('an unresolved example starts no backend')):
                    with self.assertRaisesRegex(ValueError, 'placeholders'):
                        plugin.execute(job, Path(directory) / 'attempt', ROOT)
                self.assertEqual(list(Path(directory).iterdir()), [])

    def test_operator_copy_holds_every_model_with_the_pinned_values(self):
        """Every count and name follows the matrix, so that a review of the models changes the matrix and not this test."""
        from llm_eval.orchestration.planner import compile_campaign
        script = cases_script()
        matrix = read_json(EXPERIMENT / 'matrix.json')
        models, harnesses = matrix['models'], len(matrix['harnesses'])
        beyond = next(model for model in models if model['tier'] == 'xlarge')      # a file beyond VRAM takes its split from the pins
        disk = next(model for model in models if model['tier'] == '2xlarge')
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory) / 'copy'
            pins = Path(directory) / 'pins.json'
            write_json(pins, {'models_dir': directory + '/models', 'locks_dir': directory + '/locks',
                              'models': {script.label(beyond): {'model_revision': 'a' * 40, 'model_sha256': 'b' * 64, 'template_sha256': 'c' * 64,
                                                                'model_file': 'weights.gguf', 'gpu_layers': 31}},
                              'harnesses': {'llamacpp': {'backend_version': 'b7000'}}})
            with contextlib.redirect_stdout(None):
                self.assertEqual(script.main(['--out', str(out), '--hardware-config', 'raider-wsl', '--pins', str(pins)]), 0)
            self.assertEqual(len(list(out.glob('*.json'))), len(models) * harnesses + 4)      # every model on every harness, three campaigns, one inventory
            case = read_json(out / f'llamacpp-xlarge-{script.label(beyond)}.json')['parameters']
            self.assertEqual((case['config']['model_revision'], case['config']['backend_version'], case['placement']['launch']),
                             ('a' * 40, 'b7000', {'model_file': 'weights.gguf', 'threads': 16, 'gpu_layers': 31}))
            self.assertEqual(Path(case['suite']), SUITE)
            self.assertNotIn('request_options', case['config'])
            for model in models:      # a file the catalog pins lies in the catalog's directory, every other in one named by its label
                root = read_json(out / f'llamacpp-{model["tier"]}-{script.label(model)}.json')['parameters']['placement']['artifact_root']
                self.assertEqual(root, directory + '/models/' + model.get('artifact', script.label(model)))
            for model in models:      # Ollama's reasoning switch is in a case exactly when the matrix sets it for the model
                config = read_json(out / f'ollama-{model["tier"]}-{script.label(model)}.json')['parameters']['config']
                self.assertEqual(config.get('request_options'), {'think': model['think']} if 'think' in model else None)
            slow = read_json(out / f'lmstudio-2xlarge-{script.label(disk)}.json')['parameters']
            self.assertEqual((slow['placement']['launch']['gpu_offload'], slow['placement']['load_timeout_s'], slow['repeats'], slow['warmups']),
                             (0.15, 7200, 1, 0))
            jobs = {group: compile_campaign(out / f'campaign-{group}.json', ROOT)['jobs'] for group in script.GROUPS}
            self.assertEqual({group: len(found) for group, found in jobs.items()},
                             {group: harnesses * sum(model['tier'] in tiers for model in models) for group, tiers in script.GROUPS.items()})
            self.assertTrue(all(job['status'] == 'planned' and job['hardware']['os_id'] == 'windows-11-wsl2-ubuntu-26.04'
                                for found in jobs.values() for job in found))

    def test_reasoning_switch_goes_to_ollama_only_when_the_matrix_sets_one(self):
        script = cases_script()
        matrix = read_json(EXPERIMENT / 'matrix.json')
        harnesses = {harness['id']: harness for harness in matrix['harnesses']}
        model = dict(matrix['models'][0], think='low')

        def config(harness, entry):
            return script.case(matrix, harnesses[harness], entry, 'case', 'suite.json', 'models', 'locks', {})['parameters']['config']
        self.assertEqual(config('ollama', model)['request_options'], {'think': 'low'})
        self.assertEqual(config('ollama', dict(model, think=False))['request_options'], {'think': False})
        self.assertNotIn('request_options', config('ollama', matrix['models'][0]))      # unset: the model's own default
        self.assertNotIn('request_options', config('llamacpp', model))      # the other harnesses take no such field from a case

    def test_tiers_beyond_vram_leave_grading_to_a_later_job(self):
        """Beyond VRAM the memory of the host is what a job measures, so its case holds no grade block: the job then needs
        no container daemon, and readiness asks for none."""
        from llm_eval.experiments import code_generation as plugin
        from llm_eval.experiments.code_generation import placement as tiers
        script = cases_script()
        matrix = read_json(EXPERIMENT / 'matrix.json')
        late = {tier for tier, settings in matrix['tiers'].items() if settings.get('late_grading')}
        self.assertEqual(late, set(tiers.TIERS) - set(tiers.IN_VRAM))
        harness = matrix['harnesses'][0]
        for model in matrix['models']:
            with self.subTest(model=script.label(model)):
                case = script.case(matrix, harness, model, 'case', str(SUITE), 'models', 'locks', {})['parameters']
                self.assertEqual('grade' in case, model['tier'] in tiers.IN_VRAM)
                self.assertTrue(case['save_outputs'])      # what a later grade job tests
                self.assertEqual(plugin.host_requirements(case, 'generate'), {'gpu': True, 'docker': model['tier'] in tiers.IN_VRAM})

    def campaign_to_grade(self, directory, script, matrix):
        """An operator-owned copy and beside it a finished campaign as the scheduler leaves it: one job beyond VRAM with an
        old and a new attempt, one job that graded itself, one whose server answered no request and one that never ran."""
        from llm_eval.experiments.code_generation.metrics import score
        from llm_eval.experiments.code_generation.workload import fixture_response, load_suite
        out, runs = Path(directory) / 'copy', Path(directory) / 'runs/campaign-20261220T101500Z-1A2B3C4D'
        with contextlib.redirect_stdout(None):
            self.assertEqual(script.main(['--out', str(out), '--hardware-config', 'raider-windows']), 0)
        suite = load_suite(SUITE)
        rows = [{'task_id': task['id'], 'category': task['category'], 'warmup': False, 'repetition': 0, 'status': 'ok', 'synthetic': False,
                 'elapsed_s': 2.0, 'output': fixture_response(task), **score(fixture_response(task), task)} for task in suite['tasks']]
        beyond = next(model for model in matrix['models'] if model['tier'] == 'xlarge')
        inside = next(model for model in matrix['models'] if model['tier'] == 'small')
        late, own = f'llamacpp-xlarge-{script.label(beyond)}', f'llamacpp-small-{script.label(inside)}'
        jobs = {}

        def attempt(job_id, case_id, name, saved, separator='/'):
            relative = separator.join(('experiments', 'code-code-generation-1', 'jobs', job_id, name))
            folder = runs / 'experiments/code-code-generation-1/jobs' / job_id / name
            folder.mkdir(parents=True)
            parameters = read_json(out / f'{case_id}.json')['parameters']
            write_json(folder / 'job.json', {'job_id': job_id, 'experiment_id': 'code-generation', 'mode': 'generate', 'case_id': case_id,
                                             'hardware_config_id': 'raider-windows', 'parameters': parameters})
            write_json(folder / 'metadata.json', {'experiment_id': 'code-generation', 'benchmark': suite['id'], 'synthetic': False,
                                                  'identity': parameters['identity'], 'suite_sha256': sha256_file(SUITE),
                                                  'planned_tasks': [{'task_id': task['id']} for task in suite['tasks']]})
            write_json(folder / 'result.json', {'status': 'succeeded', 'placement': {'tier': parameters['placement']['tier'], 'verdict': 'offloaded_unknown',
                                                                                     'weight_gib': 34.75}})
            (folder / 'requests.jsonl').write_text(''.join(json.dumps(row) + '\n' for row in rows) if saved else '', encoding='utf-8')
            jobs.setdefault(job_id, {'status': 'succeeded', 'attempts': []})['attempts'].append({'attempt_id': name, 'output': relative})
        attempt('job-late', late, 'old', True)
        attempt('job-late', late, 'new', True, separator='\\')      # the journal of a Windows host writes its paths with backslashes
        attempt('job-own', own, 'only', True)
        attempt('job-refused', late.replace('llamacpp', 'koboldcpp'), 'only', False)
        jobs['job-planned'] = {'status': 'planned', 'attempts': []}
        write_json(runs / 'campaign.json', {'schema_version': 2, 'jobs': jobs})
        return out, runs, late

    def test_grade_cases_of_a_finished_campaign_name_its_latest_ungraded_attempts(self):
        from llm_eval.experiments import code_generation as plugin
        from llm_eval.orchestration.planner import compile_campaign
        script = cases_script()
        matrix = read_json(EXPERIMENT / 'matrix.json')
        with tempfile.TemporaryDirectory() as directory:
            out, runs, late = self.campaign_to_grade(directory, script, matrix)
            inventory = (out / 'inventory.json').read_bytes()
            said = io.StringIO()
            with contextlib.redirect_stdout(said):
                self.assertEqual(script.main(['--out', str(out), '--grade-from', str(runs)]), 0)
            self.assertEqual(sorted(line for line in said.getvalue().splitlines() if line.startswith('not graded:')),
                             [f'not graded: {runs.name}/job-own: its own job graded it', f'not graded: {runs.name}/job-planned: it has no attempt',
                              f'not graded: {runs.name}/job-refused: its latest attempt saved no reply to test'])
            self.assertIn('Wrote 2 files', said.getvalue())
            self.assertEqual((out / 'inventory.json').read_bytes(), inventory)      # it may hold the operator's attestation by now
            case = read_json(out / f'grade-1a2b3c4d-{late}.json')
            manifest = runs / 'experiments/code-code-generation-1/jobs/job-late/new/requests.jsonl'
            self.assertEqual(case, {'id': f'grade-1a2b3c4d-{late}', 'parameters': {
                'suite': SUITE.as_posix(), 'output_manifest': manifest.resolve().as_posix(), 'grade': matrix['grade'], 'synthetic': False,
                'identity': {'harness': 'llama.cpp', 'model': late.split('-xlarge-')[1]}}})
            jobs = compile_campaign(out / 'campaign-grade-1a2b3c4d.json', ROOT)['jobs']
            self.assertEqual([(job['mode'], job['status'], job['hardware_config_id'], job['case_id']) for job in jobs],
                             [('grade', 'planned', 'raider-windows', f'grade-1a2b3c4d-{late}')])
            self.assertEqual(plugin.host_requirements(jobs[0]['parameters'], 'grade'), {'gpu': False, 'docker': True})

            def passes(solution, tests, entry_point, timeout, count):
                return {'kind': 'result', 'total': count, 'passed': count, 'failures': [], 'load_error': None}
            with patch('llm_eval.experiments.code_generation.grade.image_id', return_value=IMAGE_ID), \
                    patch('llm_eval.experiments.code_generation.grade.docker_runner', return_value=passes):
                result = plugin.execute(jobs[0], Path(directory) / 'graded', ROOT)      # the plugin takes the case as written
            self.assertEqual((result['status'], result['grading']['graded_rows'], result['grading']['grader_errors']), ('succeeded', 6, 0))
            settings = read_json(Path(directory) / 'graded/metadata.json')['experiment_settings']
            self.assertEqual((settings['graded_job_id'], settings['graded_attempt_id'], settings['tier'], settings['placement_verdict']),
                             ('job-late', 'new', 'xlarge', 'offloaded_unknown'))

    def test_grade_cases_need_a_campaign_directory_and_an_operator_copy(self):
        script = cases_script()
        matrix = read_json(EXPERIMENT / 'matrix.json')
        with tempfile.TemporaryDirectory() as directory:
            out, runs, _ = self.campaign_to_grade(directory, script, matrix)
            state = read_json(runs / 'campaign.json')
            write_json(runs / 'campaign.json', dict(state, jobs={key: value for key, value in state['jobs'].items() if key != 'job-late'}))
            said = io.StringIO()
            with contextlib.redirect_stdout(said):
                self.assertEqual(script.main(['--out', str(out), '--grade-from', str(runs)]), 1)      # nothing is left to grade
            self.assertIn('Nothing to grade', said.getvalue())
            self.assertEqual(list(out.glob('*grade*')), [])
            for arguments in (['--out', str(out), '--grade-from', str(runs), '--hardware-config', 'raider-windows'],
                              ['--grade-from', str(runs)],
                              ['--out', str(Path(directory) / 'elsewhere'), '--grade-from', str(runs)],      # no inventory.json there
                              ['--out', str(out), '--grade-from', str(Path(directory) / 'runs')],            # holds no campaign.json
                              ['--out', str(out), '--grade-from', str(out)],
                              ['--out', str(out), '--grade-from', str(runs), '--each'],
                              ['--out', str(out), '--grade-from', str(runs), '--cases', '*']):
                with self.subTest(arguments=arguments[1:]), contextlib.redirect_stderr(io.StringIO()):
                    with self.assertRaises(SystemExit) as stopped:
                        script.main(arguments)
                    self.assertEqual(stopped.exception.code, 2)

    def test_one_grade_campaign_can_cover_several_campaigns_and_leaves_probes_out(self):
        from llm_eval.orchestration.planner import compile_campaign
        script = cases_script()
        matrix = read_json(EXPERIMENT / 'matrix.json')
        with tempfile.TemporaryDirectory() as directory:
            out, runs, late = self.campaign_to_grade(directory, script, matrix)
            other = runs.with_name('campaign-20261221T080000Z-9f8e7d6c')
            shutil.copytree(runs, other)
            probe = runs.with_name('campaign-20261219T080000Z-0a0b0c0d')      # a probe of the same case: never graded
            shutil.copytree(runs, probe)
            for folder in (probe / 'experiments/code-code-generation-1/jobs/job-late').iterdir():
                write_json(folder / 'job.json', dict(read_json(folder / 'job.json'), case_id='probe-' + late))
            said = io.StringIO()
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit):      # two campaigns need a name
                script.main(['--out', str(out), '--grade-from', str(runs), str(other)])
            with contextlib.redirect_stdout(said):
                self.assertEqual(script.main(['--out', str(out), '--grade-from', str(runs), str(other), str(probe), '--campaign', 'xlarge']), 0)
            self.assertIn(f'not graded: {probe.name}/job-late: it is a probe', said.getvalue())
            jobs = compile_campaign(out / 'campaign-grade-xlarge.json', ROOT)['jobs']
            self.assertEqual(sorted(job['case_id'] for job in jobs), [f'grade-1a2b3c4d-{late}', f'grade-9f8e7d6c-{late}'])
            self.assertEqual({Path(job['parameters']['output_manifest']).parents[5].name for job in jobs}, {runs.name, other.name})

    def test_part_of_a_copy_runs_as_one_campaign_as_one_campaign_per_case_or_as_probes(self):
        from llm_eval.experiments.code_generation import placement as tiers
        from llm_eval.orchestration.planner import compile_campaign
        script = cases_script()
        matrix = read_json(EXPERIMENT / 'matrix.json')
        harnesses = [harness['id'] for harness in matrix['harnesses']]
        beyond = [model for model in matrix['models'] if model['tier'] == 'xlarge']
        disk = next(model for model in matrix['models'] if model['tier'] == '2xlarge' and model.get('primary'))
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory) / 'copy'

            def run(*arguments):
                with contextlib.redirect_stdout(io.StringIO()) as said:
                    self.assertEqual(script.main(['--out', str(out), *arguments]), 0)
                return said.getvalue()

            def cases(name):
                return read_json(out / f'campaign-{name}.json')['phases'][0]['experiments'][0]['cases']
            run('--hardware-config', 'raider-windows')
            first = f'llamacpp-2xlarge-{script.label(disk)}'
            self.assertIn('Wrote 1 files', run('--cases', first, '--campaign', '2xlarge-first'))
            self.assertEqual(cases('2xlarge-first'), [first + '.json'])      # `llamacpp-*` is not `ik-llamacpp-*`
            run('--cases', '*-xlarge-*', '--each')
            own = sorted(path.name for path in out.glob('campaign-*-xlarge-*.json'))
            self.assertEqual(own, sorted(f'campaign-{harness}-xlarge-{script.label(model)}.json' for harness in harnesses for model in beyond))
            job = compile_campaign(out / own[0], ROOT)['jobs']
            self.assertEqual([(found['mode'], found['status'], found['hardware_config_id']) for found in job], [('generate', 'planned', 'raider-windows')])
            run('--cases', '*-xlarge-*', '--each')      # written again: a campaign of a case is no case, so nothing new matches
            self.assertEqual(sorted(path.name for path in out.glob('campaign-*-xlarge-*.json')), own)
            run('--cases', '*-large-*', 'llamacpp-xlarge-*', '--campaign', 'mixed')
            mixed = cases('mixed')      # in the order of the group campaigns: tier, model, harness
            self.assertEqual(mixed[0].split('-large-')[0], harnesses[0])
            self.assertEqual([name for name in mixed if '-xlarge-' in name], [f'llamacpp-xlarge-{script.label(model)}.json' for model in beyond])
            said = run('--cases', 'llamacpp-xlarge-*', 'llamacpp-small-*', first, '--campaign', 'probes', '--probe')
            self.assertIn(f'Wrote {len(beyond) + sum(model["tier"] == "small" for model in matrix["models"]) + 2} files', said)
            self.assertEqual(read_json(out / f'probe-{first}.json')['parameters']['config']['timeout_s'], script.PROBE_TIMEOUT_S)
            self.assertEqual(read_json(out / f'{first}.json')['parameters']['config']['timeout_s'], matrix['tiers']['2xlarge']['timeout_s'])
            self.assertTrue(all(name.startswith('probe-llamacpp-') for name in cases('probes')))
            self.assertTrue(all(found['status'] == 'planned' for found in compile_campaign(out / 'campaign-probes.json', ROOT)['jobs']))
            for name in cases('probes'):
                with self.subTest(case=name):
                    probe, measured = read_json(out / name), read_json(out / name[len('probe-'):])
                    self.assertEqual(probe['id'], 'probe-' + measured['id'])
                    parameters, source = probe['parameters'], measured['parameters']
                    self.assertEqual((parameters['repeats'], parameters['warmups'], parameters['max_output_tokens']), (1, 0, script.PROBE_TOKENS))
                    self.assertNotIn('grade', parameters)      # a probe is read for its placement record, never for its replies
                    same = [key for key in source if key not in ('repeats', 'warmups', 'max_output_tokens', 'grade', 'config')]
                    self.assertEqual({key: parameters[key] for key in same}, {key: source[key] for key in same})
                    limit = min(source['config']['timeout_s'], script.PROBE_TIMEOUT_S)      # a 2xlarge case allows a request twelve hours
                    self.assertEqual(parameters['config'], dict(source['config'], timeout_s=limit))
                    self.assertEqual('grade' in source, parameters['placement']['tier'] in tiers.IN_VRAM)
            for arguments in (['--cases', 'probe-*', '--campaign', 'again'], ['--cases', 'nothing-*', '--each'],
                              ['--cases', '*', '--campaign', 'xlarge'], ['--cases', '*', '--campaign', 'grade-x'],
                              ['--cases', '*', '--campaign', 'Upper'], ['--cases', '*'], ['--cases', '*', '--campaign', 'a', '--each'],
                              ['--campaign', 'a'], ['--each'], ['--probe'], ['--cases', '*', '--each', '--hardware-config', 'raider-windows']):
                with self.subTest(arguments=arguments), contextlib.redirect_stderr(io.StringIO()):
                    with self.assertRaises(SystemExit) as stopped:
                        script.main(['--out', str(out), *arguments])
                    self.assertEqual(stopped.exception.code, 2)

    def test_generating_a_copy_again_keeps_the_inventory_the_operator_wrote_into(self):
        script = cases_script()
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory) / 'copy'

            def generate(hardware):
                with contextlib.redirect_stdout(io.StringIO()) as said:
                    self.assertEqual(script.main(['--out', str(out), '--hardware-config', hardware]), 0)
                return said.getvalue()
            self.assertNotIn('Kept', generate('raider-wsl'))
            inventory = read_json(out / 'inventory.json')
            inventory['targets']['raider']['lock_root'] = '/mnt/c/Users/someone/.cache/llm-eval/locks'
            inventory['hardware_configs']['raider-wsl']['attestation'] = {'paging': 'none', 'power_mode': 'Best Performance'}
            write_json(out / 'inventory.json', inventory)
            self.assertIn('Kept the inventory.json that is there', generate('raider-wsl'))
            self.assertEqual(read_json(out / 'inventory.json'), inventory)
            self.assertNotIn('Kept', generate('raider-windows'))      # another OS is another inventory
            self.assertEqual(list(read_json(out / 'inventory.json')['hardware_configs']), ['raider-windows'])

    def test_every_model_of_the_matrix_has_recorded_benchmark_evidence(self):
        matrix = read_json(EXPERIMENT / 'matrix.json')
        evidence = read_json(EXPERIMENT / 'model-evidence.json')
        self.assertEqual(sorted(evidence['models']), sorted({model['id'] for model in matrix['models']}))
        for name, source in evidence['sources'].items():
            with self.subTest(source=name):
                self.assertTrue(source['url'].startswith('https://'))
                self.assertRegex(source['sha256'], r'^[0-9a-f]{64}$')      # the bytes that were read, so that a score can be checked again
                self.assertTrue(source['measure'] and source['read'])
        for name, entry in evidence['models'].items():
            with self.subTest(model=name):
                for score in entry.get('scores', []):
                    self.assertIn(score['source'], evidence['sources'])
                    self.assertTrue(score['row'] and score['values'])
                for page in entry.get('pages', []):      # a figure a person read on a page that has no data file
                    self.assertTrue(page['name'] and page['values'] and page['url'].startswith('https://'))
                    self.assertRegex(page['read_on'], r'^\d{4}-\d{2}-\d{2}$')
                    self.assertRegex(page['sha256'], r'^[0-9a-f]{64}$')
                for claim in entry.get('unverified', []):
                    self.assertTrue(claim['claim'] and claim['seen'] and claim['url'].startswith('https://'))
                self.assertTrue(entry.get('scores') or entry.get('pages') or entry.get('unverified'))
        for model in matrix['models']:      # a primary model rests on a score of its own that was read at its source
            if model.get('primary'):
                with self.subTest(primary=model['id']):
                    entry = evidence['models'][model['id']]
                    self.assertTrue([score for score in entry.get('scores', []) if 'sibling' not in score] or entry.get('pages'))


class DocumentTests(unittest.TestCase):
    DIAGRAM = ROOT / 'diagrams/code-generation-tiers.md'

    def test_tier_diagram_matches_its_renderer_and_the_tier_rule(self):
        from llm_eval.experiments.code_generation import placement as tiers
        source = self.DIAGRAM.read_text(encoding='utf-8')
        bounds = tiers.boundaries(BOUNDS)
        self.assertEqual([bounds['small'][1], bounds['medium'][1], bounds['large'][1], bounds['xlarge']], [6.0, 12.0, 18.7, [24, 74]])
        self.assertEqual(tiers.boundaries(dict(BOUNDS, ram_budget_gib=46))['xlarge'][1], 68)
        for text in ('up to 6 GiB', 'up to 12 GiB', 'up to 18.7 GiB', 'above 24 GiB', 'up to 74 GiB (68 under WSL2)', 'above 74 GiB'):
            self.assertIn(text, source)      # the sizes the Raider profile gives the tier rule
        for verdict in tiers.VERDICTS:      # every verdict a record can carry is named in the diagram
            self.assertIn(verdict, source)
        self.assertTrue(self.DIAGRAM.with_suffix('.png').read_bytes().startswith(b'\x89PNG\r\n\x1a\n'))
        if importlib.util.find_spec('matplotlib') is None:
            self.skipTest('matplotlib is not installed (the reporting extra); the rendering was not compared')
        # Re-render into a temporary copy: the Mermaid source byte for byte, the PNG pixel for pixel within a small
        # tolerance (font rasterisation differs slightly between matplotlib builds).
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp)
            (copy / 'scripts').mkdir()
            (copy / 'diagrams').mkdir()
            shutil.copy(ROOT / 'scripts/render_code_generation_diagram.py', copy / 'scripts')
            done = subprocess.run([sys.executable, str(copy / 'scripts/render_code_generation_diagram.py')], capture_output=True, text=True, timeout=300)
            self.assertEqual(done.returncode, 0, done.stderr)
            self.assertEqual((copy / 'diagrams/code-generation-tiers.md').read_bytes(), self.DIAGRAM.read_bytes())
            import matplotlib.image
            committed = matplotlib.image.imread(str(self.DIAGRAM.with_suffix('.png')))
            rendered = matplotlib.image.imread(str(copy / 'diagrams/code-generation-tiers.png'))
            self.assertEqual(committed.shape, rendered.shape)
            self.assertLess(float(abs(committed - rendered).mean()), 0.02)

    def test_documents_name_the_experiment_where_a_reader_looks_for_it(self):
        expected = {'README.md': ('[Code generation](experiments/code-generation/README.md) · [Decision models]',
                                  '| [Code generation](experiments/code-generation/README.md) | Does the program pass its hidden tests'),
                    'docs/METHODOLOGY.md': ('| Code generation | Tasks that pass their hidden tests per minute',
                                            'runs the hidden tests of its own suite in an isolated container',
                                            '`xlarge` in the offload lane and `2xlarge` in the disk lane'),
                    'docs/TEST_DATA.md': ('| [Code generation](../experiments/code-generation/README.md) |',),
                    'docs/VISUAL_GUIDE.md': ('| Code generation |', '(../diagrams/code-generation-tiers.md)'),
                    'docs/MODEL_CANDIDATES.md': ('## Code generation\n',),
                    'docs/PLATFORMS.md': ('## Code generation tiers\n',),
                    'docs/SECURITY.md': ('## Code generation grading\n',),
                    'docs/READINESS.md': ('| Code generation grading | Docker CLI and daemon access',),
                    'docs/WORKFLOWS.md': ('`containers/livebench` and `containers/code-generation`',),
                    '.github/dependabot.yml': ('    directory: /containers/code-generation\n',),
                    '.github/workflows/experiment-smoke.yml': ('          - code-generation\n',),
                    'experiments/code-generation/README.md': ('(../../diagrams/code-generation-tiers.png)', '## The grading lane\n',
                                                              '**Five of the eleven harnesses of the catalog are measured.**'),
                    'configs/examples/code-generation/README.md': ('scripts/code_generation_cases.py --out',)}
        for name, texts in expected.items():
            content = (ROOT / name).read_text(encoding='utf-8')
            for text in texts:
                with self.subTest(document=name, text=text):
                    self.assertIn(text, content)
            if name.endswith('.md'):
                self.assertNotIn('```mermaid', content, name)      # Mermaid sources live under diagrams/

    def test_candidate_table_lists_the_models_of_the_matrix_in_their_tiers(self):
        matrix = read_json(EXPERIMENT / 'matrix.json')
        section = (ROOT / 'docs/MODEL_CANDIDATES.md').read_text(encoding='utf-8').split('## Code generation\n')[1].split('\n## ')[0]
        rows = [line for line in section.splitlines() if line.startswith('| ') and not line.startswith(('| Tier', '|---'))]
        self.assertEqual([row.split('|')[1].strip() for row in rows], [model['tier'] for model in matrix['models']])
        for row, model in zip(rows, matrix['models']):
            with self.subTest(model=model['id'], quantization=model['quantization']):
                self.assertIn(model['quantization'], row)
                if 'as above' not in row:
                    self.assertIn('https://huggingface.co/' + model['source'], row)


if __name__ == '__main__':
    unittest.main()
