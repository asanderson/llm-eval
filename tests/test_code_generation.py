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

    def record(self, tier, gib, used, log, ps=None, baseline=1000.0, os_id='ubuntu-26.04-native', **sample):
        from llm_eval.experiments.code_generation import placement as tiers
        case = self.case(tier, gib, os_id=os_id)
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

    def test_disk_tier_reports_what_was_read_from_disk(self):
        streamed = self.record('2xlarge', 100, (1000.0, 21000.0), LOG_SPLIT, disk=(0, 900 * GIB))
        self.assertEqual((streamed['verdict'], streamed['lane'], streamed['disk_read_gib'], streamed['conforms']),
                         ('disk_streamed', 'disk', 900.0, True))
        blind = self.record('2xlarge', 100, (1000.0, 21000.0), LOG_SPLIT, disk=(None, None))
        self.assertEqual((blind['verdict'], blind['disk_read_gib']), ('disk_unobserved', None))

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

    def run_tests(self, code, entry='add', timeout=2):
        solution = self.dir / 'solution.py'
        solution.write_text(code, encoding='utf-8')
        done = subprocess.run([sys.executable, '-s', '-P', str(RUN_TESTS), str(solution), str(self.tests), entry, str(timeout)],
                              capture_output=True, text=True, timeout=60, env=dict(os.environ, PYTHONHASHSEED='0'))
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertEqual(len(done.stdout.splitlines()), 1)      # one JSON line, whatever the program printed
        return json.loads(done.stdout)

    def test_counts_results_exceptions_and_wrong_types(self):
        self.assertEqual(self.run_tests('def add(a, b):\n    return a + b\n'), {'total': 4, 'passed': 4, 'failures': [], 'load_error': None})
        wrong = self.run_tests('def add(a, b):\n    print("noise")\n    return 3\n')
        self.assertEqual((wrong['passed'], [f['kind'] for f in wrong['failures']]), (2, ['wrong_result', 'no_exception']))      # 3 equals 3.0
        self.assertEqual(self.run_tests('def add(a, b):\n    return str(a + b)\n')['passed'], 1)      # '3' is not 3
        raised = self.run_tests('def add(a, b):\n    raise KeyError(a)\n')
        self.assertEqual((raised['passed'], raised['failures'][0]['kind']), (0, 'exception:KeyError'))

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

    @unittest.skipUnless(sys.platform.startswith('linux'), 'the address-space limit is enforced on Linux, where the container runs')
    def test_a_program_that_fills_memory_fails_its_calls(self):
        filled = self.run_tests('def add(a, b):\n    data = []\n    while True:\n        data.append("x" * 1048576)\n', timeout=20)
        self.assertEqual({f['kind'] for f in filled['failures']}, {'exception:MemoryError'})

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
                result = json.loads(done.stdout)
                self.assertEqual((result['passed'], result['failures'], result['load_error']), (result['total'], [], None))


class Model(BaseHTTPRequestHandler):
    """A loopback server that answers each task with its reference solution, as an OpenAI-compatible stream."""
    protocol_version = 'HTTP/1.1'
    replies = {}

    def log_message(self, *args):
        pass

    def do_POST(self):
        payload = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
        prompt = payload['messages'][-1]['content']
        answer = next((reply for signature, reply in self.replies.items() if signature in prompt), 'no code')
        events = [{'choices': [{'delta': {'content': answer}}]},
                  {'choices': [{'delta': {}, 'finish_reason': 'stop'}], 'usage': {'prompt_tokens': 120, 'completion_tokens': 40}}]
        body = (''.join('data: ' + json.dumps(event) + '\n\n' for event in events) + 'data: [DONE]\n\n').encode()
        self.send_response(200)
        self.send_header('Content-Type', 'text/event-stream')
        self.send_header('Connection', 'close')
        self.end_headers()
        self.wfile.write(body)
        self.close_connection = True


class GenerateTests(unittest.TestCase):
    def setUp(self):
        from llm_eval.experiments.code_generation.workload import fixture_response, load_suite
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)
        self.handler = type('PerTestModel', (Model,), {'replies': {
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
        self.assertEqual((plugin.host_requirements({}, 'generate'), plugin.host_requirements({}, 'grade')), ({'gpu': True}, {'gpu': False}))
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
                    self.assertTrue(all(job['parameters']['save_outputs'] and job['parameters']['grade']['image'] == 'llm-eval-code-grader' for job in jobs))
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
        from llm_eval.orchestration.planner import compile_campaign
        script = cases_script()
        with tempfile.TemporaryDirectory() as directory:
            out = Path(directory) / 'copy'
            pins = Path(directory) / 'pins.json'
            write_json(pins, {'models_dir': directory + '/models', 'locks_dir': directory + '/locks',
                              'models': {'laguna-xs21-q8_0': {'model_revision': 'a' * 40, 'model_sha256': 'b' * 64, 'template_sha256': 'c' * 64,
                                                               'model_file': 'Laguna-XS-2.1-Q8_0.gguf', 'gpu_layers': 31}},
                              'harnesses': {'llamacpp': {'backend_version': 'b7000'}}})
            with contextlib.redirect_stdout(None):
                self.assertEqual(script.main(['--out', str(out), '--hardware-config', 'raider-wsl', '--pins', str(pins)]), 0)
            self.assertEqual(len(list(out.glob('*.json'))), 89)      # 17 models on five harnesses, three campaigns, one inventory
            case = read_json(out / 'llamacpp-xlarge-laguna-xs21-q8_0.json')['parameters']
            self.assertEqual((case['config']['model_revision'], case['config']['backend_version'], case['placement']['launch']),
                             ('a' * 40, 'b7000', {'model_file': 'Laguna-XS-2.1-Q8_0.gguf', 'threads': 16, 'gpu_layers': 31}))
            self.assertEqual(case['placement']['artifact_root'], directory + '/models/laguna-xs21')      # the catalog's artifact directory
            self.assertEqual(Path(case['suite']), SUITE)
            self.assertNotIn('request_options', case['config'])
            self.assertEqual(read_json(out / 'ollama-medium-gpt-oss-20b-mxfp4.json')['parameters']['config']['request_options'], {'think': 'low'})
            self.assertEqual(read_json(out / 'ollama-small-rnj1-8b-q4_k_m.json')['parameters']['config']['request_options'], {'think': False})
            disk = read_json(out / 'lmstudio-2xlarge-laguna-s21-q8_0.json')['parameters']
            self.assertEqual((disk['placement']['launch']['gpu_offload'], disk['placement']['load_timeout_s'], disk['repeats'], disk['warmups']),
                             (0.15, 7200, 1, 0))
            jobs = {group: compile_campaign(out / f'campaign-{group}.json', ROOT)['jobs'] for group in ('in-vram', 'xlarge', '2xlarge')}
            self.assertEqual({group: len(found) for group, found in jobs.items()}, {'in-vram': 50, 'xlarge': 20, '2xlarge': 15})
            self.assertTrue(all(job['status'] == 'planned' and job['hardware']['os_id'] == 'windows-11-wsl2-ubuntu-26.04'
                                for found in jobs.values() for job in found))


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
        for verdict in ('in_vram', 'not_in_vram', 'offloaded_resident', 'offloaded_paging', 'offloaded_unknown', 'disk_streamed',
                        'disk_unobserved', 'load_failed'):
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
                    '.github/workflows/experiment-smoke.yml': ('          - code-generation\n',),
                    'experiments/code-generation/README.md': ('(../../diagrams/code-generation-tiers.png)', '## The grading lane\n'),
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
