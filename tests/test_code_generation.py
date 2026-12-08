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


if __name__ == '__main__':
    unittest.main()
