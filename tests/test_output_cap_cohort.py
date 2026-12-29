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
JSON_LANE = {'think': False, 'format': 'json'}
# How a measured request ended, as a request row records it.
REPLIES = {'right': {'status': 'ok', 'quality_pass': True}, 'wrong': {'status': 'ok', 'quality_pass': False},
           'cut': {'status': 'invalid', 'finish_reason': 'length', 'quality_pass': False},
           'invalid': {'status': 'invalid', 'finish_reason': 'stop', 'quality_pass': False},
           'error': {'status': 'error', 'quality_pass': False}}
LOW = {'a': ['cut', 'cut'], 'b': ['cut', 'right'], 'c': ['right', 'wrong'], 'd': ['invalid', 'error']}
HIGH = {'a': ['right', 'cut'], 'b': ['wrong', 'right'], 'c': ['right', 'right'], 'd': ['right', 'right']}
DONE = {task: ['right', 'right'] for task in 'abcd'}
CLASSES = ('correct', 'wrong', 'cap_exhausted', 'invalid_output_contract', 'error', 'unscored')


def script():
    spec = importlib.util.spec_from_file_location('output_cap_cohort', ROOT / 'scripts/output_cap_cohort.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def counted(**found):
    return {**dict.fromkeys(CLASSES, 0), **found}


class OutputCapCohortTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.cohort = script()

    def publish(self, name, cap, replies, *, created='2026-12-26T10:00:00+00:00', model='toy-json', options=JSON_LANE, context=8192,
                experiment='categorization', status='failed', version=None, seed=1):
        """One bundle with one job at output cap `cap`. `replies` maps each task to its measured replies, one per repetition."""
        bundle = self.root / 'docs/results' / experiment / name
        (bundle / 'raw').mkdir(parents=True)
        config = {'platform': 'ollama', 'model_id': model, 'context_tokens': context, 'request_options': options,
                  **({'backend_version': version} if version else {})}
        job = {'job_id': name, 'mode': 'single-label', 'case_id': name, 'hardware_config_id': 'raider-windows',
               'hardware': {'os_id': 'windows-11-native'},
               'parameters': {'max_output_tokens': cap, 'seed': seed, 'suite': f'[local path of {name}]', 'config': config}}
        (bundle / 'resolved-config.json').write_text(json.dumps({'jobs': [job]}), encoding='utf-8', newline='\n')
        (bundle / 'manifest.json').write_text(json.dumps({
            'experiment_id': experiment, 'publication_id': name, 'created_utc': created, 'synthetic': False,
            'coverage': [{'job_id': name, 'status': status}]}), encoding='utf-8', newline='\n')
        records = [{'record_type': 'metadata', 'data': {'suite_sha256': 'd' * 64}},
                   {'record_type': 'request', 'data': {'task_id': 'a', 'category': 'text', 'benchmark': 'toy', 'warmup': True,
                                                       'repetition': 0, 'synthetic': False, **REPLIES['cut']}}]      # a warmup counts nowhere
        for task, trials in replies.items():
            records += [{'record_type': 'request', 'data': {'task_id': task, 'category': 'text', 'benchmark': 'toy', 'warmup': False,
                                                            'repetition': repetition, 'synthetic': False, **REPLIES[reply]}}
                        for repetition, reply in enumerate(trials)]
        lines = [json.dumps({'job_id': name, 'attempt_id': 'a1', 'latest_attempt': True, **record}) for record in records]
        (bundle / 'raw/measurements.jsonl.gz').write_bytes(gzip.compress(('\n'.join(lines) + '\n').encode('utf-8')))

    def archive(self):
        self.publish('low', 128, LOW)
        self.publish('old', 512, {task: ['cut', 'cut'] for task in 'abcd'}, created='2026-12-26T09:00:00+00:00')      # superseded by `high`
        self.publish('high', 512, HIGH, created='2026-12-27T10:00:00+00:00')
        self.publish('plain', 512, DONE, options={}, status='succeeded')      # the same model ID in the plain lane
        self.publish('wide', 512, DONE, context=16384, status='succeeded')      # another context
        self.publish('other', 128, {**DONE, 'a': ['cut', 'right']}, model='other-json')      # one cap only

    def test_runs_that_differ_in_the_cap_only_are_paired_and_the_cut_requests_followed(self):
        self.archive()
        group, = self.cohort.compare(self.root)
        self.assertEqual({key: group[key] for key in ('experiment', 'mode', 'hardware', 'os', 'harness', 'model', 'lane', 'context')},
                         {'experiment': 'categorization', 'mode': 'single-label', 'hardware': 'raider-windows', 'os': 'windows-11-native',
                          'harness': 'ollama', 'model': 'toy-json', 'lane': 'json', 'context': 8192})
        self.assertEqual((group['caps'], group['suites']), ([128, 512], ['d' * 64]))
        low, high = group['runs']
        self.assertEqual((low['job_id'], low['report'], low['status']), ('low', 'categorization/low', 'failed'))
        self.assertEqual(high['job_id'], 'high')      # the newest job at the cap, not `old`
        self.assertEqual(low['requests'], counted(correct=2, wrong=1, cap_exhausted=3, invalid_output_contract=1, error=1))
        self.assertEqual(high['requests'], counted(correct=6, wrong=1, cap_exhausted=1))
        # Of the three requests cut at 128, one is correct at 512, one wrong, one still cut.
        self.assertEqual(group['cut_at_lowest_cap'], 3)
        self.assertEqual(group['movement'], [{'output_cap': 512, **counted(correct=1, wrong=1, cap_exhausted=1)}])
        self.assertEqual(self.cohort.compare(self.root, 'summarization'), [])
        self.assertEqual(self.cohort.compare(self.root, 'categorization'), [group])

    def test_a_third_cap_joins_the_group_and_every_higher_cap_is_compared_with_the_lowest(self):
        self.archive()
        self.publish('top', 1024, DONE, created='2026-12-28T10:00:00+00:00', status='succeeded')
        group, = self.cohort.compare(self.root)
        self.assertEqual((group['caps'], [run['job_id'] for run in group['runs']]), ([128, 512, 1024], ['low', 'high', 'top']))
        self.assertEqual(group['movement'], [{'output_cap': 512, **counted(correct=1, wrong=1, cap_exhausted=1)},
                                             {'output_cap': 1024, **counted(correct=3)}])

    def test_another_request_option_or_parameter_is_another_configuration_and_the_server_version_is_shown(self):
        self.publish('low', 128, LOW)
        self.publish('thinking', 512, DONE, options={'format': 'json'}, status='succeeded')      # the JSON lane too, without `think`
        self.publish('seeded', 512, DONE, seed=2, status='succeeded')
        self.assertEqual(self.cohort.compare(self.root), [])      # neither differs from `low` in the cap only
        self.publish('later', 512, HIGH, version='0.41.0', created='2026-12-27T10:00:00+00:00')      # a later server version does pair
        group, = self.cohort.compare(self.root)
        self.assertEqual([(run['job_id'], run['backend_version']) for run in group['runs']], [('low', None), ('later', '0.41.0')])
        self.assertFalse(group['same_server_version'])
        text = self.printed()
        self.assertIn('| 512 | 8 | 6 | 1 | 1 | 0 | 0 | 0 | failed | 0.41.0 | later | docs/results/categorization/later |', text)
        self.assertIn('The runs of this group differ in the server version', text)

    def test_the_worklist_names_the_configurations_still_cut_at_their_highest_cap(self):
        self.archive()
        rows = self.cohort.worklist(self.root)
        self.assertEqual([(row['model'], row['lane'], row['context'], row['output_cap'], row['cut_at_cap'], row['requests'], row['job_id'])
                          for row in rows],
                         [('other-json', 'json', 8192, 128, 1, 8, 'other'), ('toy-json', 'json', 8192, 512, 1, 8, 'high')])
        self.assertEqual(rows[1]['report'], 'categorization/high')
        self.publish('top', 1024, DONE, created='2026-12-28T10:00:00+00:00', status='succeeded')      # a run at a higher cap covers it
        self.assertEqual([row['job_id'] for row in self.cohort.worklist(self.root)], ['other'])
        self.assertEqual(self.cohort.worklist(self.root, 'summarization'), [])

    def printed(self, *arguments):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(self.cohort.main(['--root', str(self.root), *arguments]), 0)
        return out.getvalue()

    def test_the_command_prints_the_groups_the_worklist_or_json(self):
        self.archive()
        text = self.printed()
        self.assertIn('## categorization · single-label · ollama · toy-json · raider-windows · windows-11-native', text)
        self.assertIn('JSON lane · 8192 context tokens · suite dddddddddddd · output caps 128, 512', text)
        self.assertIn('| Output cap | Requests | Correct | Wrong | Cut at cap | Invalid | Error | Unscored | Job status | Server version | '
                      'Job | Report |', text)
        self.assertIn('| 128 | 8 | 2 | 1 | 3 | 1 | 1 | 0 | failed | – | low | docs/results/categorization/low |', text)
        self.assertIn('| 512 | 8 | 6 | 1 | 1 | 0 | 0 | 0 | failed | – | high | docs/results/categorization/high |', text)
        self.assertNotIn('differ in the server version', text)
        self.assertIn('Of the 3 requests cut at output cap 128:', text)
        self.assertIn('| At output cap | Correct | Wrong | Still cut at cap | Invalid | Error | Unscored |', text)
        self.assertIn('| 512 | 1 | 1 | 1 | 0 | 0 | 0 |', text)
        self.assertNotIn('other-json', text)      # a configuration at one cap is no group
        self.assertEqual(text.count('\n## '), 1)
        self.assertEqual(json.loads(self.printed('--json'))[0]['movement'][0]['cap_exhausted'], 1)
        listed = self.printed('--worklist')
        self.assertIn('| Experiment | Mode | Hardware | System | Server | Model | Lane | Context | Output cap | Cut at cap / requests | Job | Report |',
                      listed)
        self.assertIn('| categorization | single-label | raider-windows | windows-11-native | ollama | other-json | json | 8192 | 128 | 1 / 8 | '
                      'other | docs/results/categorization/other |', listed)
        self.assertIn('| toy-json | json | 8192 | 512 | 1 / 8 | high |', listed)
        self.assertEqual([row['job_id'] for row in json.loads(self.printed('--worklist', '--json'))], ['other', 'high'])
        self.assertIn('No published configuration ran at two output caps.', self.printed('--experiment', 'summarization'))
        self.assertIn('No published configuration has requests cut at its highest output cap.',
                      self.printed('--worklist', '--experiment', 'summarization'))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):      # the option name of the reporting commands works too
            self.assertEqual(self.cohort.main(['--project-root', str(self.root), '--worklist']), 0)
        self.assertEqual(out.getvalue(), listed)

    def test_the_script_only_reads(self):
        self.archive()
        before = {path.relative_to(self.root).as_posix(): path.read_bytes() for path in sorted(self.root.rglob('*')) if path.is_file()}
        self.printed()
        self.printed('--worklist')
        after = {path.relative_to(self.root).as_posix(): path.read_bytes() for path in sorted(self.root.rglob('*')) if path.is_file()}
        self.assertEqual(after, before)

    def test_the_script_runs_from_a_checkout_whose_package_is_not_installed(self):
        environment = {key: value for key, value in os.environ.items() if key != 'PYTHONPATH'}
        done = subprocess.run([sys.executable, str(ROOT / 'scripts/output_cap_cohort.py'), '--root', str(self.root)],
                              capture_output=True, text=True, env=environment, cwd=self.root, timeout=120)
        self.assertEqual(done.returncode, 0, done.stderr)
        self.assertIn('No published configuration ran at two output caps.', done.stdout)


if __name__ == '__main__':
    unittest.main()
