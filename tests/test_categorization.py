"""Content labels, frozen evidence, and campaign exports; no model or GPU required."""
from copy import deepcopy
import gzip
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from llm_eval.common import read_json, sha256_file, write_json


ROOT = Path(__file__).resolve().parents[1]
EXPERIMENT = ROOT / 'experiments/categorization'


def task(labels, *, mode='single-label'):
    return {
        'id': 't', 'category': 'transcript', 'mode': mode,
        'taxonomy': {'id': 'topics-v1', 'unknown_label': 'unknown', 'classes': [
            {'id': 'billing', 'description': 'Invoices and payments'},
            {'id': 'delivery', 'description': 'Shipment progress'},
            {'id': 'unknown', 'description': 'Outside these topics'}]},
        'input': {'kind': 'transcript', 'sha256': 'a' * 64},
        'content': 'The parcel did not arrive.', 'expected_labels': labels,
        'fixture_response': '{"labels":["delivery"],"abstain":false}',
    }


class ClassificationTests(unittest.TestCase):
    def test_strict_canonical_ids_abstention_and_unknown(self):
        from llm_eval.experiments.categorization.workload import score
        sample = task(['delivery'])
        good = score('{"labels":["delivery"],"abstain":false}', sample)
        self.assertTrue(good['classification_exact_match'])
        self.assertEqual(good['predicted_labels'], ['delivery'])
        abstained = score('{"labels":[],"abstain":true}', sample)
        self.assertTrue(abstained['abstained'])
        self.assertTrue(abstained['prediction_valid'])
        self.assertFalse(abstained['quality_pass'])
        unknown = score('{"labels":["unknown"],"abstain":false}', task(['unknown']))
        self.assertTrue(unknown['quality_pass'])
        self.assertFalse(unknown['abstained'])
        for text in (
            'delivery', '```json\n{"labels":["delivery"],"abstain":false}\n```',
            '{"labels":["Delivery"],"abstain":false}',
            '{"labels":["billing","delivery"],"abstain":false}',
            '{"labels":["delivery","delivery"],"abstain":false}',
            '{"labels":["delivery"],"abstain":true}',
            '{"labels":[],"abstain":false}',
            '{"labels":["delivery"],"abstain":0}',
            '{"labels":["delivery"],"abstain":false,"rationale":"delivery"}',
            '{"labels":["billing"],"labels":["delivery"],"abstain":false}',
            '{"labels":["delivery"],"abstain":false,"x":NaN}',
        ):
            with self.subTest(text=text):
                result = score(text, sample)
                self.assertEqual(result['status'], 'invalid')
                self.assertEqual(result['predicted_labels'], [])
                self.assertFalse(result['quality_pass'])
        missing = score(None, sample)
        self.assertEqual(missing['expected_labels'], ['delivery'])
        self.assertFalse(missing['quality_pass'])

    def test_multilabel_is_a_set_but_unknown_is_exclusive(self):
        from llm_eval.experiments.categorization.workload import score
        sample = task(['billing', 'delivery'], mode='multi-label')
        self.assertTrue(score('{"labels":["delivery","billing"],"abstain":false}', sample)['quality_pass'])
        self.assertFalse(score('{"labels":["delivery"],"abstain":false}', sample)['quality_pass'])
        self.assertEqual(score('{"labels":["unknown","delivery"],"abstain":false}', sample)['status'], 'invalid')

    def test_gold_labels_and_fixture_answers_never_enter_messages(self):
        from llm_eval.experiments.categorization.workload import messages
        sample = task(['billing'])
        before = messages(sample, {})
        changed = deepcopy(sample)
        changed['expected_labels'] = ['delivery']
        changed['fixture_response'] = 'DO NOT COPY THIS ANSWER'
        self.assertEqual(messages(changed, {}), before)
        self.assertIn(sample['content'], before[1]['content'])
        self.assertNotIn('expected_labels', json.dumps(before))
        self.assertNotIn('fixture_response', json.dumps(before))
        self.assertIn('unknown', before[0]['content'])


class MetricTests(unittest.TestCase):
    def row(self, name, expected, predicted=None, *, status='ok', abstain=False, repetition=1, mode='single-label'):
        from llm_eval.experiments.categorization.workload import score
        sample = task(expected, mode=mode)
        text = json.dumps({'labels': predicted or [], 'abstain': abstain}) if predicted is not None or abstain else None
        return {'task_id': name, 'status': status, 'warmup': False, 'repetition': repetition,
                'elapsed_s': 2, 'synthetic': False, **score(text, sample)}

    def test_fixed_taxonomy_f1_and_first_failure_are_not_hidden_by_retries(self):
        from llm_eval.experiments.categorization.metrics import classification_metrics
        rows = [self.row('a', ['billing'], ['billing']),
                self.row('b', ['delivery'], ['billing']),
                self.row('c', ['unknown'], status='error'),
                self.row('c', ['unknown'], ['unknown'], repetition=2),
                {**self.row('a', ['billing'], ['billing']), 'warmup': True, 'repetition': 0}]
        result = classification_metrics(rows)
        self.assertEqual((result['unique_tasks'], result['measured_requests']), (3, 4))
        self.assertAlmostEqual(result['accuracy'], 1 / 3)
        self.assertAlmostEqual(result['micro_f1'], 2 / 5)
        self.assertAlmostEqual(result['macro_f1'], 2 / 9)
        self.assertEqual(result['errors'], 1)
        self.assertEqual(result['accepted_tasks'], 2)
        self.assertEqual(result['timing_all_measured_repetitions']['elapsed_s']['requests'], 3)
        self.assertIn({'expected': 'unknown', 'predicted': '<error>', 'count': 1}, result['confusion'])

    def test_multilabel_partial_credit_and_abstentions_keep_denominators(self):
        from llm_eval.experiments.categorization.metrics import classification_metrics
        rows = [self.row('a', ['billing', 'delivery'], ['billing'], mode='multi-label'),
                self.row('b', ['delivery'], ['billing', 'delivery'], mode='multi-label'),
                self.row('c', ['unknown'], abstain=True, mode='multi-label')]
        result = classification_metrics(rows)
        self.assertEqual(result['accuracy'], 0)
        self.assertAlmostEqual(result['micro_f1'], 4 / 7)
        self.assertAlmostEqual(result['macro_f1'], 4 / 9)
        self.assertIsNone(result['confusion'])
        self.assertEqual(result['abstentions'], 1)
        self.assertEqual(result['accepted_accuracy'], 0)
        self.assertEqual(result['accepted_tasks'], 2)

    def test_missing_planned_tasks_and_superseded_attempts(self):
        from llm_eval.experiments.categorization.metrics import classification_report
        rows = [self.row('a', ['billing'], ['billing'])]
        planned = [self.row('a', ['billing'], status='missing'), self.row('b', ['delivery'], status='missing')]
        records = [{'job_id': 'j', 'attempt_id': 'a', 'record_type': 'request', 'latest_attempt': True, 'data': rows[0]},
                   {'job_id': 'j', 'attempt_id': 'a', 'record_type': 'metadata', 'latest_attempt': True,
                    'source_file': 'metadata.json', 'data': {'planned_tasks': planned, 'synthetic': False}},
                   {'job_id': 'j', 'attempt_id': 'old', 'record_type': 'request', 'latest_attempt': False,
                    'data': self.row('b', ['delivery'], ['delivery'])}]
        report = classification_report(records)[0]
        self.assertEqual((report['unique_tasks'], report['missing_tasks'], report['accuracy']), (2, 1, .5))
        self.assertIn({'expected': 'delivery', 'predicted': '<missing>', 'count': 1}, report['confusion'])

    def reply(self, name, text, finish_reason):
        from llm_eval.experiments.categorization.workload import score
        return {'task_id': name, 'status': 'ok', 'warmup': False, 'repetition': 0, 'elapsed_s': 2, 'synthetic': False,
                **score(text, task(['billing'])), 'finish_reason': finish_reason}

    def cut_malformed_and_whole(self):
        whole = '{"labels":["billing"],"abstain":false}'
        return [self.reply('cut', whole[:12], 'length'), self.reply('malformed', 'billing', 'stop'),
                self.reply('whole-at-cap', whole, 'length')]

    def test_invalid_output_cut_for_length_is_counted_apart(self):
        from llm_eval.experiments.categorization.metrics import classification_metrics
        result = classification_metrics(self.cut_malformed_and_whole())
        self.assertEqual((result['invalid_predictions'], result.get('truncated_predictions')), (2, 1))
        self.assertEqual(result['accuracy'], 1 / 3)

    def test_report_table_shows_how_many_invalid_outputs_were_cut_for_length(self):
        from llm_eval.experiments.categorization.metrics import report_supplement
        records = [{'job_id': 'j', 'attempt_id': 'a', 'record_type': 'request', 'latest_attempt': True, 'data': row}
                   for row in self.cut_malformed_and_whole()]
        markdown = report_supplement(records)[1]
        self.assertIn('| Invalid (truncated) / error / missing |', markdown)
        self.assertIn('| 2 (1) / 0 / 0 |', markdown)
        self.assertIn('cut for length (finish reason `length`), as when a reply reaches the output cap', markdown)


class FrozenInputTests(unittest.TestCase):
    def test_suite_validates_taxonomy_labels_modes_and_source_bytes(self):
        from llm_eval.experiments.categorization.workload import load_suite
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            (base / 'input.txt').write_bytes(b'The parcel did not arrive.\n')
            suite = {'schema_version': 1, 'id': 'original-v1', 'origin': 'Original fictional test', 'license': 'CC0-1.0',
                     'taxonomy': task([])['taxonomy'], 'tasks': [{
                         'id': 'a', 'mode': 'single-label', 'category': 'transcript',
                         'input': {'kind': 'transcript', 'file': 'input.txt', 'sha256': sha256_file(base / 'input.txt')},
                         'expected_labels': ['delivery'], 'fixture_response': '{"labels":["delivery"],"abstain":false}'}]}
            path = base / 'suite.json'
            write_json(path, suite)
            self.assertEqual(load_suite(path, 'single-label')[1][0]['content'], 'The parcel did not arrive.\n')
            for change in ('bad-gold', 'duplicate-class', 'duplicate-task', 'escape', 'unknown-mode', 'hash'):
                bad = deepcopy(suite)
                if change == 'bad-gold': bad['tasks'][0]['expected_labels'] = ['invented']
                if change == 'duplicate-class': bad['taxonomy']['classes'].append(bad['taxonomy']['classes'][0])
                if change == 'duplicate-task': bad['tasks'].append(deepcopy(bad['tasks'][0]))
                if change == 'escape': bad['tasks'][0]['input']['file'] = '../input.txt'
                if change == 'unknown-mode': bad['tasks'][0]['mode'] = 'routing'
                if change == 'hash': bad['tasks'][0]['input']['sha256'] = 'f' * 64
                write_json(path, bad)
                with self.subTest(change=change), self.assertRaises(ValueError): load_suite(path, 'single-label')
            write_json(path, suite)
            (base / 'input.txt').write_bytes(b'Changed source\n')
            with self.assertRaisesRegex(ValueError, 'SHA256'): load_suite(path, 'single-label')

    def test_bundled_cases_pin_sources_and_all_os_examples_plan(self):
        from llm_eval.orchestration.planner import compile_campaign
        plan = compile_campaign(ROOT / 'campaigns/categorization-smoke.json', ROOT)
        self.assertEqual({j['mode'] for j in plan['jobs']}, {'single-label', 'multi-label'})
        for job in plan['jobs']:
            sources = [p for p in job['input_files'] if p['path'].endswith('.txt')]
            self.assertGreaterEqual(len(sources), 4)
            self.assertTrue(all(p['sha256'] == sha256_file(p['path']) for p in sources))
        for platform in ('raider-windows', 'raider-wsl', 'raider-ubuntu'):
            with self.subTest(platform=platform):
                compiled = compile_campaign(ROOT / f'configs/examples/categorization/{platform}/campaign.json', ROOT)
                self.assertEqual(len(compiled['jobs']), 6)
                self.assertEqual({j['hardware_config_id'] for j in compiled['jobs']}, {platform})
                self.assertTrue(all(j['status'] == 'planned' for j in compiled['jobs']))

    def test_the_output_cap_examples_differ_from_the_ordinary_case_in_the_cap_only(self):
        from llm_eval.experiments.categorization import validate
        plain = read_json(EXPERIMENT / 'cases/ollama-inkling2-mini.example.json')
        registered = read_json(EXPERIMENT / 'experiment.json')['cases']
        self.assertEqual(plain['parameters']['max_output_tokens'], 128)      # the first cap of the cohort
        for cap in (512, 1024):
            with self.subTest(cap=cap):
                name = f'ollama-inkling2-mini-cap{cap}'
                case = read_json(EXPERIMENT / 'cases' / (name + '.example.json'))
                self.assertEqual(case, {'id': name, 'parameters': {**plain['parameters'], 'max_output_tokens': cap}})
                self.assertEqual(registered[name], f'cases/{name}.example.json')
                for mode in ('single-label', 'multi-label'):
                    validate(dict(case['parameters'], suite=str(EXPERIMENT / 'workloads/original-v1/suite.json')), ROOT, mode)


class CampaignTests(unittest.TestCase):
    def test_invalid_fixture_response_fails_the_attempt_without_losing_denominators(self):
        from llm_eval.experiments.categorization import execute
        from llm_eval.experiments.categorization.metrics import classification_metrics
        from llm_eval.orchestration.planner import compile_campaign
        job = compile_campaign(ROOT / 'campaigns/categorization-smoke.json', ROOT)['jobs'][0]
        with tempfile.TemporaryDirectory() as directory:
            with patch('llm_eval.experiments.categorization.fixture_response', return_value='not JSON'):
                result = execute(job, Path(directory), ROOT)
            rows = [json.loads(line) for line in (Path(directory) / 'requests.jsonl').read_text().splitlines()]
            self.assertEqual(result['status'], 'failed')
            self.assertTrue(all(row['status'] == 'invalid' and row['expected_labels'] for row in rows))
            summary = classification_metrics(rows)
            self.assertEqual(summary['accuracy'], 0)
            self.assertEqual(summary['invalid_predictions'], summary['unique_tasks'])
            self.assertEqual(summary['micro_f1'], 0)

    def test_request_errors_keep_labels_and_do_not_become_correct_unknowns(self):
        from llm_eval.experiments.categorization import execute
        from llm_eval.experiments.categorization.metrics import classification_metrics
        from llm_eval.orchestration.planner import compile_campaign
        job = compile_campaign(ROOT / 'campaigns/categorization-smoke.json', ROOT)['jobs'][0]
        with tempfile.TemporaryDirectory() as directory:
            with patch('llm_eval.experiments.categorization.fixture_response', side_effect=TimeoutError('fixture')):
                result = execute(job, Path(directory), ROOT)
            rows = [json.loads(line) for line in (Path(directory) / 'requests.jsonl').read_text().splitlines()]
            self.assertEqual(result['status'], 'failed')
            self.assertTrue(all(row['status'] == 'error' and row['expected_labels'] for row in rows))
            summary = classification_metrics(rows)
            self.assertEqual(summary['accuracy'], 0)
            self.assertEqual(summary['errors'], summary['unique_tasks'])
            self.assertEqual(summary['unknown_predictions'], 0)

    def test_fixture_campaign_exports_metrics_without_invented_performance(self):
        from llm_eval.experiments.categorization import execute
        from llm_eval.orchestration.planner import compile_campaign
        from llm_eval.orchestration.scheduler import initialize
        from llm_eval.reporting.experiment import build_report
        from llm_eval.reporting.publish import validate_bundle
        plan = compile_campaign(ROOT / 'campaigns/categorization-smoke.json', ROOT)
        with tempfile.TemporaryDirectory() as directory:
            campaign = initialize(plan, directory)
            state = read_json(campaign / 'campaign.json')
            for job in plan['jobs']:
                relative = f"experiments/{job['experiment_run_id']}/jobs/{job['job_id']}/attempt-fixture"
                attempt = campaign / relative
                attempt.mkdir(parents=True)
                result = execute(job, attempt, ROOT)
                self.assertEqual(result['status'], 'succeeded')
                write_json(attempt / 'job.json', job)
                write_json(attempt / 'result.json', result)
                rows = [json.loads(line) for line in (attempt / 'requests.jsonl').read_text().splitlines()]
                self.assertTrue(any(row['warmup'] for row in rows))
                self.assertTrue(all(row['synthetic'] and row['elapsed_s'] is None for row in rows))
                self.assertTrue(all('output' not in row for row in rows))
                self.assertTrue(all(len(row['source_sha256']) == 64 for row in rows))
                state['jobs'][job['job_id']] = {'status': 'succeeded', 'attempts': [
                    {'attempt_id': 'attempt-fixture', 'output': relative, 'status': 'succeeded'}]}
            write_json(campaign / 'campaign.json', state)
            for experiment in plan['experiments']:
                report = build_report(campaign / 'experiments' / experiment['experiment_run_id'])
                spec, manifest, _ = validate_bundle(report)
                destination = report / 'bundle' / spec['report_path']
                summary = read_json(destination / 'categorization-summary.json')[0]
                self.assertEqual(summary['accuracy'], 1)
                self.assertEqual(summary['micro_f1'], 1)
                self.assertEqual(summary['timing_all_measured_repetitions']['elapsed_s']['requests'], 0)
                self.assertTrue(manifest['synthetic'])
                self.assertTrue((destination / 'summary.csv').is_file())
                raw = gzip.decompress((destination / 'raw/measurements.jsonl.gz').read_bytes()).decode()
                self.assertNotIn('The parcel did not arrive', raw)
                self.assertIn('taxonomy_sha256', raw)
                self.assertIn('categorization-summary.json', (destination / 'README.md').read_text())
                first_fingerprint = manifest['report_fingerprint']
                build_report(campaign / 'experiments' / experiment['experiment_run_id'])
                self.assertEqual(validate_bundle(report)[1]['report_fingerprint'], first_fingerprint)


if __name__ == '__main__':
    unittest.main()
