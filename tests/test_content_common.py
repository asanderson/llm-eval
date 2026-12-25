import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from llm_eval.adapters import GREEDY_PENALTIES
from llm_eval.common import read_json, write_json
from llm_eval.experiments.content_common import execute_tasks, validate_settings


class ContentExecutionTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.suite = self.root / 'suite.json'
        write_json(self.suite, {'id': 'fixture', 'tasks': []})
        self.case = {'identity': {'harness': 'fixture', 'model': 'original-fixture'},
                     'suite': str(self.suite), 'synthetic': True, 'warmups': 1, 'repeats': 3}
        self.tasks = [{'id': 'one', 'category': 'coverage', 'fixture_response': 'correct', 'gold': 'secret-reference'}]

    def execute(self):
        job = {'experiment_id': 'test-content', 'mode': 'fixture', 'parameters': self.case,
               'hardware_config_id': 'fixture-host'}
        return execute_tasks(job, self.root / 'attempt', self.root, self.tasks, benchmark='original-v1',
                             messages=lambda task, case: [{'role': 'user', 'content': 'source text'}],
                             score=lambda text, task: {'quality_pass': text == 'correct', 'field_total': 1,
                                                      'field_correct': int(text == 'correct')},
                             fixture_response=lambda task: task['fixture_response'])

    def real_config(self):
        self.case.update(synthetic=False, identity={'harness': 'ollama', 'model': 'test-model-q8'})
        self.case['config'] = {'platform': 'ollama', 'protocol': 'ollama',
                               'endpoint': 'http://127.0.0.1:11434/api/chat', 'model_id': 'test-model',
                               'served_model': 'test:locked', 'model_revision': 'a' * 40,
                               'model_sha256': 'b' * 64, 'template_sha256': 'c' * 64,
                               'backend_version': 'test-1', 'quantization': 'Q8_0',
                               'context_tokens': 4096, 'timeout_s': 30,
                               'placement_notes': '20 GPU layers; remaining layers CPU'}

    def test_a_sample_depends_on_seed_and_ids_only_and_keeps_the_order(self):
        from llm_eval.experiments.content_common import sample_rows
        rows = [{'id': f'r-{n}'} for n in range(50)]
        first = sample_rows(rows, 5, 1)
        self.assertEqual([row['id'] for row in first], ['r-9', 'r-12', 'r-39', 'r-40', 'r-42'])      # fixed: another choice would be another suite
        self.assertEqual(sorted(sample_rows(rows[::-1], 5, 1), key=rows.index), first)
        self.assertNotEqual(sample_rows(rows, 5, 2), first)
        self.assertEqual(sample_rows(rows, 50, 1), rows)
        for count in (0, 51, -1):
            with self.subTest(count=count), self.assertRaises(ValueError):
                sample_rows(rows, count, 1)

    def test_every_test_set_of_a_report_is_named_on_one_plain_line(self):
        from llm_eval.experiments.content_common import suite_lines
        first = {'id': 's', 'license': 'MIT', 'origin': 'A copy'}
        second = {'id': 's', 'license': 'CC BY-NC 4.0\n\n## Terms', 'origin': 'From [the page](https://example.org/x) <b>'}
        self.assertEqual(suite_lines([{'suite': first}, {'suite': first}, {'suite': second}, {'suite': None}, {}]),
                         ['', 'Test set `s`, license CC BY-NC 4.0 ## Terms: From \\[the page\\](https://example.org/x) &lt;b&gt;',
                          '', 'Test set `s`, license MIT: A copy'])
        self.assertEqual(suite_lines([]), [])

    def test_the_suite_record_is_metadata_and_no_part_of_the_fingerprint(self):
        self.execute()
        without = read_json(self.root / 'attempt/metadata.json')
        self.assertNotIn('suite', without)      # the experiments that give no record write what they wrote before
        record = {'id': 'original-v1', 'origin': 'Original test', 'license': 'CC0-1.0'}
        job = {'experiment_id': 'test-content', 'mode': 'fixture', 'parameters': self.case, 'hardware_config_id': 'fixture-host'}
        execute_tasks(job, self.root / 'attempt', self.root, self.tasks, benchmark='original-v1', messages=lambda task, case: [],
                      score=lambda text, task: {'quality_pass': text == 'correct'}, fixture_response=lambda task: 'correct',
                      suite_record=record)
        recorded = read_json(self.root / 'attempt/metadata.json')
        self.assertEqual((recorded['suite'], recorded['measurement_sha256']), (record, without['measurement_sha256']))

    def test_fixture_never_calls_backend_or_records_inference_speed(self):
        with patch('llm_eval.experiments.content_common.HTTPAdapter', side_effect=AssertionError('network')):
            result = self.execute()
        self.assertEqual(result['status'], 'succeeded')
        rows = [json.loads(x) for x in (self.root / 'attempt/requests.jsonl').read_text().splitlines()]
        self.assertEqual(len(rows), 4)
        self.assertEqual([r['warmup'] for r in rows], [True, False, False, False])
        self.assertTrue(all(r['quality_pass'] and r['synthetic'] for r in rows))
        for row in rows:
            for key in ('elapsed_s', 'first_output_s', 'first_visible_s', 'prompt_tokens',
                        'completion_tokens', 'output_tokens_per_wall_second', 'backend_decode_tps'):
                self.assertIsNone(row[key])
            self.assertNotIn('output', row)
            self.assertNotIn('secret-reference', json.dumps(row))
        metadata = read_json(self.root / 'attempt/metadata.json')
        self.assertEqual(metadata['distinct_tasks'], 1)
        self.assertEqual(metadata['measured_requests'], 3)
        self.assertIsNone(metadata['telemetry'])
        self.assertEqual(read_json(self.root / 'attempt/telemetry.json'), [])
        self.assertEqual(metadata['planned_tasks'][0]['task_id'], 'one')
        self.assertEqual(metadata['planned_tasks'][0]['field_total'], 1)
        self.assertEqual(metadata['planned_tasks'][0]['field_correct'], 0)

    def test_placeholder_provenance_is_plannable_but_cannot_call_a_model(self):
        self.real_config()
        self.case['config']['model_revision'] = 'REPLACE_WITH_EXACT_REVISION'
        validate_settings(self.case, 'evaluate')
        with patch('llm_eval.experiments.content_common.HTTPAdapter', side_effect=AssertionError('network')):
            with self.assertRaisesRegex(ValueError, 'provenance'):
                self.execute()
        self.assertFalse((self.root / 'attempt/requests.jsonl').exists())

    def test_invalid_settings_fail_before_any_work(self):
        for field, bad in [('repeats', True), ('warmups', -1), ('synthetic', 'false'), ('save_outputs', 1)]:
            with self.subTest(field=field):
                case = dict(self.case, **{field: bad})
                with self.assertRaises(ValueError):
                    validate_settings(case, 'fixture')
        self.real_config()
        self.case['config']['endpoint'] = 'http://example.org/v1/chat/completions'
        with self.assertRaises(ValueError):
            validate_settings(self.case, 'evaluate')

    def test_context_and_request_overrides_cannot_change_the_workload(self):
        self.real_config()
        self.case['max_output_tokens'] = 4096
        with self.assertRaisesRegex(ValueError, 'context'):
            validate_settings(self.case, 'evaluate')
        self.case['max_output_tokens'] = 128
        self.case['config']['request_options'] = {'messages': []}
        with self.assertRaisesRegex(ValueError, 'request_options'):
            validate_settings(self.case, 'evaluate')

    def test_http_errors_remain_in_the_request_denominator(self):
        self.real_config()
        with patch('llm_eval.experiments.content_common.HTTPAdapter.generate', side_effect=TimeoutError('private path')):
            result = self.execute()
        self.assertEqual(result['status'], 'failed')
        rows = [json.loads(x) for x in (self.root / 'attempt/requests.jsonl').read_text().splitlines()]
        self.assertEqual(len(rows), 4)
        self.assertTrue(all(r['status'] == 'error' and not r['quality_pass'] for r in rows))
        self.assertTrue(all(r['field_total'] == 1 for r in rows))
        self.assertNotIn('private path', json.dumps(rows))

    def test_saved_outputs_are_explicit_and_use_existing_export_body_key(self):
        self.case['save_outputs'] = True
        self.execute()
        rows = [json.loads(x) for x in (self.root / 'attempt/requests.jsonl').read_text().splitlines()]
        self.assertEqual(rows[1]['output'], 'correct')
        from llm_eval.reporting.experiment import sanitize
        self.assertNotIn('output', sanitize(rows[1], set(), False))

    def test_invalid_callback_status_fails_attempt_without_losing_denominator(self):
        result = execute_tasks(
            {'experiment_id': 'test-content', 'mode': 'fixture', 'parameters': self.case},
            self.root / 'invalid', self.root, self.tasks, benchmark='original-v1',
            messages=lambda task, case: [{'role': 'user', 'content': 'source'}],
            score=lambda text, task: {'status': 'invalid', 'quality_pass': False,
                                     'field_total': 1, 'field_correct': 0},
            fixture_response=lambda task: 'bad classification')
        self.assertEqual(result['status'], 'failed')
        rows = [json.loads(x) for x in (self.root / 'invalid/requests.jsonl').read_text().splitlines()]
        self.assertTrue(all(row['status'] == 'invalid' for row in rows))
        self.assertTrue(all(row['field_total'] == 1 for row in rows))

    def test_plugin_settings_are_recorded_and_change_measurement_identity(self):
        self.execute()
        before = read_json(self.root / 'attempt/metadata.json')['measurement_sha256']
        self.case['vision'] = {'encoder': 'separate', 'projector_sha256': 'f' * 64}
        self.execute()
        after = read_json(self.root / 'attempt/metadata.json')
        self.assertNotEqual(before, after['measurement_sha256'])
        self.assertEqual(after['experiment_settings']['vision'], self.case['vision'])

    def test_model_report_label_cannot_disagree_with_serving_config(self):
        self.real_config()
        validate_settings(self.case, 'evaluate')  # A quantization suffix is useful.
        self.case['config']['model_id'] = 'different-model'
        with self.assertRaisesRegex(ValueError, 'identity.model'):
            validate_settings(self.case, 'evaluate')

    def test_reported_usage_above_declared_budgets_invalidates_requests(self):
        self.real_config()
        self.case.update(max_output_tokens=100, warmups=0, repeats=1)
        self.case['config']['context_tokens'] = 128
        for prompt, completion, error in ((100, 50, 'ContextBudgetExceeded'),
                                           (129, None, 'ContextBudgetExceeded'),
                                           (None, 101, 'OutputBudgetExceeded'),
                                           (128, 0, None), (None, None, None)):
            with self.subTest(prompt=prompt, completion=completion):
                response = {'text': 'correct', 'prompt_tokens': prompt, 'completion_tokens': completion}
                with patch('llm_eval.experiments.content_common.HTTPAdapter.generate', return_value=response):
                    result = self.execute()
                row = json.loads((self.root / 'attempt/requests.jsonl').read_text().strip())
                self.assertEqual(row['status'], 'invalid' if error else 'ok')
                self.assertEqual(result['status'], 'failed' if error else 'succeeded')
                self.assertEqual(row.get('error_type'), error)
                self.assertEqual(row['field_total'], 1)
                if error:
                    self.assertFalse(row['quality_pass'])

    def test_a_recorded_speculation_setting_reaches_the_server_and_the_measurement_identity(self):
        self.real_config()
        self.case.update(warmups=0, repeats=1)
        for value in ('', '  ', None, False, 0, 'off', 'Disabled'):
            with self.subTest(value=value), self.assertRaisesRegex(ValueError, 'speculative_decoding'):
                validate_settings(dict(self.case, config=dict(self.case['config'], speculative_decoding=value)), 'evaluate')
        identities = []
        for setting in (None, 'disabled', 'draft-mtp, package default'):
            if setting is not None:
                self.case['config']['speculative_decoding'] = setting
            with patch('llm_eval.experiments.content_common.HTTPAdapter') as adapter:
                adapter.return_value.generate.return_value = {'text': 'correct', 'prompt_tokens': 10, 'completion_tokens': 1}
                self.assertEqual(self.execute()['status'], 'succeeded')
            self.assertEqual(adapter.call_args[0][0].get('speculative_decoding'), setting)
            identities.append(read_json(self.root / 'attempt/metadata.json')['measurement_sha256'])
        self.assertEqual(len(set(identities)), 3)

    def test_greedy_sampling_sends_the_platform_penalties_and_changes_the_measurement_identity(self):
        self.real_config()
        self.case.update(warmups=0, repeats=1, sampling='greedy')
        validate_settings(self.case, 'evaluate')
        elsewhere = dict(self.case, identity={'harness': 'vllm', 'model': 'test-model-q8'}, config=dict(self.case['config'], platform='vllm'))
        # A penalty in request_options is refused when the job is planned, not at its first request.
        lmstudio = dict(self.case, identity={'harness': 'lmstudio', 'model': 'test-model-q8'},
                        config=dict(self.case['config'], platform='lmstudio', protocol='openai', request_options={'repeat_penalty': 1.0}))
        fixture = {'identity': {'harness': 'fixture', 'model': 'original-fixture'}, 'suite': str(self.suite), 'synthetic': True,
                   'sampling': 'greedy', 'temperature': 0.5}
        for name, case, message in (('hot', dict(self.case, temperature=0.5), 'temperature 0'),
                                    ('nucleus', dict(self.case, sampling='nucleus'), 'sampling must be'),
                                    ('elsewhere', elsewhere, 'platforms'),
                                    ('penalty-twice', lmstudio, 'request_options may not set repeat_penalty'),
                                    ('fixture-hot', fixture, 'temperature 0')):
            with self.subTest(name), self.assertRaisesRegex(ValueError, message):
                validate_settings(case, 'evaluate')
        sent, identities = [], []
        for sampling in ('greedy', 'engine'):
            self.case['sampling'] = sampling
            with patch('llm_eval.experiments.content_common.HTTPAdapter') as adapter:
                adapter.return_value.generate.return_value = {'text': 'correct', 'prompt_tokens': 10, 'completion_tokens': 1}
                self.assertEqual(self.execute()['status'], 'succeeded')
            sent.append(adapter.call_args[0][0].get('sampling'))
            metadata = read_json(self.root / 'attempt/metadata.json')
            identities.append((metadata['measurement'].get('sampling'), metadata['measurement_sha256']))
        self.assertEqual(sent, [GREEDY_PENALTIES['ollama'], None])
        self.assertEqual([i[0] for i in identities], ['greedy', None])
        self.assertNotEqual(identities[0][1], identities[1][1])

    def run_with_server(self):
        with patch('llm_eval.experiments.content_common.HTTPAdapter') as adapter:
            adapter.return_value.generate.return_value = {'text': 'correct', 'prompt_tokens': 10, 'completion_tokens': 1}
            self.assertEqual(self.execute()['status'], 'succeeded')
        seeds = [call.args[2] for call in adapter.return_value.generate.call_args_list]
        rows = [json.loads(line) for line in (self.root / 'attempt/requests.jsonl').read_text().splitlines()]
        return seeds, rows, read_json(self.root / 'attempt/metadata.json')

    def test_the_variability_lane_gives_each_measured_trial_a_seed_of_its_own(self):
        self.real_config()
        self.case.update(warmups=1, repeats=4, seed=10, temperature=0.7, vary='seed')
        validate_settings(self.case, 'evaluate')
        seeds, rows, varied = self.run_with_server()
        self.assertEqual(seeds, [10, 10, 11, 12, 13])      # the warmup, then four trials
        self.assertEqual([(row['warmup'], row['repetition'], row['trial_seed']) for row in rows],
                         [(True, 0, 10), (False, 0, 10), (False, 1, 11), (False, 2, 12), (False, 3, 13)])
        self.assertEqual(varied['measurement']['vary'], 'seed')
        del self.case['vary']      # the same case outside the lane: one seed, no new field, another measurement identity
        seeds, rows, plain = self.run_with_server()
        self.assertEqual(seeds, [10] * 5)
        self.assertTrue(all('trial_seed' not in row for row in rows))
        self.assertNotIn('vary', plain['measurement'])
        self.assertNotEqual(plain['measurement_sha256'], varied['measurement_sha256'])

    def test_the_variability_lane_needs_sampling_that_a_seed_can_change_and_four_trials(self):
        self.real_config()
        lane = dict(self.case, repeats=4, temperature=0.7, vary='seed')
        validate_settings(lane, 'evaluate')
        fixture = {'identity': {'harness': 'fixture', 'model': 'original-fixture'}, 'suite': str(self.suite), 'synthetic': True,
                   'repeats': 4, 'temperature': 0.7, 'vary': 'seed'}
        validate_settings(fixture, 'fixture')
        for name, case, message in (('cold', dict(lane, temperature=0), 'temperature above 0'),
                                    ('greedy', dict(lane, sampling='greedy'), 'temperature 0'),
                                    ('three trials', dict(lane, repeats=3), 'at least 4'),
                                    ('another factor', dict(lane, vary='restart'), 'vary must be'),
                                    ('last seed too large', dict(lane, seed=2 ** 31 - 2), 'seed'),
                                    ('cold fixture', dict(fixture, temperature=0), 'temperature above 0')):
            with self.subTest(name), self.assertRaisesRegex(ValueError, message):
                validate_settings(case, 'evaluate')

    def test_trial_outcomes_count_tasks_by_how_their_varied_trials_ended(self):
        from llm_eval.experiments.content_common import trial_outcomes

        def trials(task, *passed, status='ok'):
            return [{'task_id': task, 'warmup': False, 'repetition': index, 'trial_seed': 5 + index, 'status': status,
                     'quality_pass': value} for index, value in enumerate(passed)]
        warmup = {'task_id': 'steady', 'warmup': True, 'repetition': 0, 'trial_seed': 5, 'status': 'ok', 'quality_pass': False}
        rows = [warmup, *trials('steady', True, True, True, True), *trials('mixed', False, True, False, True),
                *trials('never', False, False, False, False), *trials('faulty', True, True, True, True, status='error'),
                *trials('cut-short', True, True)]
        self.assertEqual(trial_outcomes(rows), {'varied': 'seed', 'trials_per_task': 4, 'tasks': 5, 'pass_every_trial': 1,
                                                'pass_any_trial': 3, 'mixed_tasks': 1, 'incomplete_tasks': 1})
        plain = [{'task_id': 'steady', 'warmup': False, 'repetition': 0, 'status': 'ok', 'quality_pass': True}]
        self.assertIsNone(trial_outcomes(plain))      # repetitions outside a lane are replicates, not trials

    def test_only_an_invalid_reply_that_the_server_cut_for_length_is_truncated(self):
        from llm_eval.experiments.content_common import truncated
        self.assertTrue(truncated({'status': 'invalid', 'finish_reason': 'length'}))
        self.assertFalse(truncated({'status': 'invalid', 'finish_reason': 'stop'}))
        self.assertFalse(truncated({'status': 'invalid', 'finish_reason': None}))
        self.assertFalse(truncated({'status': 'ok', 'finish_reason': 'length'}))      # a whole answer that ended at the cap
        self.assertFalse(truncated({'status': 'error', 'finish_reason': None}))
        self.assertFalse(truncated({'status': 'missing'}))


if __name__ == '__main__':
    unittest.main()
