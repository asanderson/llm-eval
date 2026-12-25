import json
from pathlib import Path
import tempfile
import unittest

from llm_eval.common import read_json, sha256_file, write_json
from llm_eval.experiments.summarization import input_files, messages, validate
from llm_eval.experiments.summarization.metrics import aggregate, report_supplement, rouge_l, score, tokens
from llm_eval.experiments.summarization.workload import load_suite


ROOT = Path(__file__).resolve().parents[1]


class SummaryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.source = self.root / 'source.json'
        write_json(self.source, {'segments': [
            {'id': 's1', 'text': 'Mina will send the revised plan by Friday.', 'start_ms': 0, 'end_ms': 3000},
            {'id': 's2', 'text': 'The release was delayed. No customer data was lost.', 'start_ms': 3000, 'end_ms': 6000}]})
        self.task = {'id': 'meeting', 'category': 'meeting',
                     'source': {'path': 'source.json', 'sha256': sha256_file(self.source)},
                     'reference_summary': 'Mina will send the revised plan by Friday. The release was delayed; no customer data was lost.',
                     'key_facts': [{'id': 'owner', 'alternatives': ['Mina']},
                                   {'id': 'deadline', 'alternatives': ['by Friday', 'before Saturday']},
                                   {'id': 'impact', 'alternatives': ['no customer data was lost']}],
                     'word_budget': 40,
                     'fixture_response': {'bullets': [
                         {'text': 'Mina will send the revised plan by Friday.', 'source_ids': ['s1']},
                         {'text': 'The release was delayed; no customer data was lost.', 'source_ids': ['s2']}]}}
        self.suite = self.root / 'suite.json'
        self.write_suite()

    def write_suite(self):
        write_json(self.suite, {'schema_version': 1, 'id': 'original-test', 'license': 'CC0-1.0',
                                'provenance': 'Original test material', 'tasks': [self.task]})

    def loaded(self):
        return load_suite(self.suite)['tasks'][0]

    def case(self):
        return {'identity': {'harness': 'fixture', 'model': 'original-summaries'},
                'suite': str(self.suite), 'synthetic': True}

    def test_known_rouge_and_unicode_normalization(self):
        self.assertEqual(tokens('ＣＡＦÉ, café!'), ['café', 'café'])
        result = rouge_l('a b x', 'a b c d')
        self.assertAlmostEqual(result['precision'], 2 / 3)
        self.assertEqual(result['recall'], .5)
        self.assertAlmostEqual(result['f1'], 4 / 7)
        self.assertEqual(rouge_l('', 'reference')['f1'], 0)

    def test_perfect_fixture_and_reference_are_not_sent_to_model(self):
        task = self.loaded()
        row = score(json.dumps(task['fixture_response']), task)
        self.assertTrue(row['quality_pass'])
        self.assertEqual(row['key_facts_covered'], 3)
        self.assertEqual(row['citation_coverage'], 1)
        self.assertEqual(row['rouge_l_f1'], 1)
        task['reference_summary'] = 'SECRET_REFERENCE'
        task['key_facts'][0]['alternatives'] = ['SECRET_GOLD_FACT']
        task['fixture_response'] = {'secret': 'SECRET_FIXTURE'}
        prompt = json.dumps(messages(task, self.case()))
        self.assertIn('Mina will send', prompt)
        self.assertIn('start_ms', prompt)
        self.assertNotIn('SECRET_', prompt)

    def test_coverage_uses_token_phrases_and_is_not_an_entailment_score(self):
        task = self.loaded()
        # A negated mention still matches a lexical phrase: the report must not call
        # this a factuality check or silently claim an entailment implementation.
        response = {'bullets': [{'text': 'It is false that no customer data was lost. Minaret by Friday.',
                                 'source_ids': ['s2']}]}
        row = score(json.dumps(response), task)
        self.assertEqual(row['key_facts_covered'], 2)  # Minaret must not match Mina.
        self.assertTrue(row['human_review_pending'])
        self.assertNotIn('factuality_score', row)

    def test_unknown_citations_and_word_budget_are_separate_checks(self):
        task = self.loaded()
        task['word_budget'] = 2
        row = score(json.dumps({'bullets': [{'text': 'Mina will send the plan by Friday.',
                                            'source_ids': ['nonexistent']},
                                           {'text': 'No customer data was lost.', 'source_ids': []}]}), task)
        self.assertFalse(row['quality_pass'])
        self.assertEqual(row['unknown_citations'], 1)
        self.assertEqual(row['citation_coverage'], 0)
        self.assertFalse(row['within_word_budget'])

    def test_strict_json_failures_preserve_reference_denominators(self):
        for bad in ('prose', '{"bullets":[],"bullets":[]}', '{"bullets":NaN}',
                    '{"bullets":[]}', '{"bullets":[{"text":"x","source_ids":[],"reason":"extra"}]}'):
            with self.subTest(bad=bad):
                row = score(bad, self.loaded())
                self.assertEqual(row['status'], 'invalid')
                self.assertFalse(row['quality_pass'])
                self.assertEqual(row['key_fact_total'], 3)
                self.assertEqual(row['key_facts_covered'], 0)

    def test_hash_pinning_and_paths(self):
        paths = input_files(self.case(), ROOT, 'fixture')
        self.assertEqual(set(paths), {str(self.suite.resolve()), str(self.source.resolve())})
        self.source.write_text('{}', encoding='utf-8')
        with self.assertRaisesRegex(ValueError, 'SHA256'):
            load_suite(self.suite)
        self.task['source']['path'] = '../source.json'
        self.write_suite()
        with self.assertRaisesRegex(ValueError, 'relative'):
            load_suite(self.suite)

    def test_duplicate_segments_invalid_times_and_reference_shapes(self):
        for segments in ([{'id': 'a', 'text': 'first'}, {'id': 'a', 'text': 'second'}],
                         [{'id': 'a', 'text': 'first', 'start_ms': 100, 'end_ms': 1}],
                         [{'id': 'a', 'text': 'first', 'start_ms': True, 'end_ms': 100}]):
            with self.subTest(segments=segments):
                write_json(self.source, {'segments': segments})
                self.task['source']['sha256'] = sha256_file(self.source)
                self.write_suite()
                with self.assertRaises(ValueError):
                    load_suite(self.suite)
        self.task['key_facts'][0]['alternatives'] = []
        self.write_suite()
        with self.assertRaises(ValueError):
            load_suite(self.suite)

    def test_mode_and_synthetic_must_agree(self):
        validate(self.case(), ROOT, 'fixture')
        with self.assertRaises(ValueError):
            validate(self.case(), ROOT, 'evaluate')

    def test_first_failed_repetition_and_missing_tasks_remain_denominators(self):
        task = self.loaded()
        empty = {'task_id': task['id'], 'category': task['category'], **score(None, task)}
        wrong = dict(empty, status='error', warmup=False, repetition=0, synthetic=False)
        good = dict(empty, **score(json.dumps(task['fixture_response']), task))
        rows = [wrong, dict(good, status='ok', warmup=False, repetition=1, synthetic=False, elapsed_s=2),
                dict(good, status='ok', warmup=True, repetition=0, synthetic=False, elapsed_s=1)]
        planned = [empty, dict(empty, task_id='absent')]
        metrics = aggregate(rows, planned)
        self.assertEqual(metrics['distinct_tasks'], 2)
        self.assertEqual(metrics['distinct_sources'], 1)
        self.assertEqual(metrics['proxy_checks_passed'], 0)
        self.assertEqual(metrics['key_facts_total'], 6)
        self.assertEqual(metrics['key_fact_recall'], 0)
        self.assertEqual(metrics['failed_or_missing_tasks'], 2)
        self.assertEqual(metrics['timing_all_measured_repetitions']['requests'], 1)

    def cut_malformed_and_whole(self):
        task = self.loaded()
        empty = {'task_id': task['id'], 'category': task['category'], **score(None, task)}
        whole = json.dumps(task['fixture_response'])
        def reply(name, text, finish_reason):
            return {**empty, 'status': 'ok', **score(text, task), 'task_id': name, 'warmup': False, 'repetition': 0,
                    'synthetic': False, 'finish_reason': finish_reason}
        return [reply('cut', whole[:20], 'length'), reply('malformed', 'Mina will send the plan.', 'stop'),
                reply('whole-at-cap', whole, 'length')]

    def test_invalid_summaries_cut_for_length_are_counted_apart(self):
        metrics = aggregate(self.cut_malformed_and_whole())
        self.assertEqual((metrics.get('invalid_tasks'), metrics.get('truncated_tasks')), (2, 1))
        self.assertEqual((metrics['failed_or_missing_tasks'], metrics['proxy_checks_passed']), (2, 1))

    def test_report_table_shows_how_many_invalid_summaries_were_cut_for_length(self):
        records = [{'job_id': 'j', 'attempt_id': 'a', 'latest_attempt': True, 'record_type': 'request', 'data': row}
                   for row in self.cut_malformed_and_whole()]
        markdown = report_supplement(records)[1]
        self.assertIn('| Invalid (truncated) |', markdown)
        self.assertIn('| 2 (1) |', markdown)
        self.assertIn('cut for length (finish reason `length`), as when a reply reaches the output cap', markdown)
        self.assertIn('broke the output contract or exceeded a declared token budget', markdown)

    def lane_rows(self):
        """Three tasks, four trials each: one passes every trial, one passes the second and fourth, one never passes."""
        task = self.loaded()
        empty = {'task_id': task['id'], 'category': task['category'], **score(None, task)}
        good, bad = json.dumps(task['fixture_response']), json.dumps({'bullets': [{'text': 'Nothing happened.', 'source_ids': ['s1']}]})
        return [{**empty, 'status': 'ok', **score(good if passed else bad, task), 'task_id': name, 'warmup': False,
                 'repetition': index, 'trial_seed': 7 + index, 'synthetic': False}
                for name, outcomes in (('steady', (1, 1, 1, 1)), ('mixed', (0, 1, 0, 1)), ('never', (0, 0, 0, 0)))
                for index, passed in enumerate(outcomes)]

    def test_a_variability_lane_reports_tasks_that_pass_every_trial_and_any_trial(self):
        metrics = aggregate(self.lane_rows())
        self.assertEqual(metrics['variability'], {'varied': 'seed', 'trials_per_task': 4, 'tasks': 3, 'pass_every_trial': 1,
                                                  'pass_any_trial': 2, 'mixed_tasks': 1, 'incomplete_tasks': 0})
        self.assertEqual((metrics['distinct_tasks'], metrics['proxy_checks_passed']), (3, 1))      # quality stays the first trial
        self.assertNotIn('variability', aggregate(self.cut_malformed_and_whole()))

    def test_the_report_has_a_variability_table_only_for_lane_jobs(self):
        def records(rows, job):
            return [{'job_id': job, 'attempt_id': 'a', 'latest_attempt': True, 'record_type': 'request', 'data': row} for row in rows]
        markdown = report_supplement(records(self.lane_rows(), 'lane') + records(self.cut_malformed_and_whole(), 'plain'))[1]
        self.assertIn('### Variability lane', markdown)
        self.assertIn('| Job | Varied | Trials per task | First trial passes | Pass every trial | Pass any trial | Mixed tasks |', markdown)
        self.assertIn('| lane | seed | 4 | 1/3 | 1/3 | 2/3 | 1 |', markdown)
        self.assertNotIn('| plain | seed', markdown)
        self.assertNotIn('Variability lane', report_supplement(records(self.cut_malformed_and_whole(), 'plain'))[1])

    def test_report_ignores_superseded_attempts_and_labels_proxy_limitations(self):
        task = self.loaded()
        row = dict(score(json.dumps(task['fixture_response']), task), task_id='meeting',
                   status='ok', warmup=False, repetition=0, synthetic=True)
        records = [{'job_id': 'j', 'attempt_id': 'new', 'latest_attempt': True, 'record_type': 'request', 'data': row},
                   {'job_id': 'j', 'attempt_id': 'old', 'latest_attempt': False, 'record_type': 'request',
                    'data': dict(row, task_id='stale') }]
        data, markdown = report_supplement(records)
        self.assertEqual(data['jobs'][0]['distinct_tasks'], 1)
        self.assertIn('human review', markdown.lower())
        self.assertIn('do not establish factuality', markdown)
        self.assertIn('synthetic', markdown.lower())


    def test_the_variability_example_differs_from_the_ordinary_case_in_the_lane_settings_only(self):
        cases = ROOT / 'experiments/summarization/cases'
        lane = read_json(cases / 'ollama-inkling2-mini-vary-seed.example.json')['parameters']
        plain = read_json(cases / 'ollama-inkling2-mini.example.json')['parameters']
        validate(dict(lane, suite=str(ROOT / 'experiments/summarization/workloads/original-v1.json')), ROOT, 'evaluate')
        self.assertEqual((lane['vary'], lane['repeats'], lane['temperature'], lane.get('sampling', 'engine')), ('seed', 5, 0.7, 'engine'))
        self.assertEqual(lane['identity'], {'harness': 'ollama', 'model': plain['config']['model_id'] + '-vary-seed'})
        same = lambda case: {key: value for key, value in case.items() if key not in ('vary', 'repeats', 'temperature', 'identity')}
        self.assertEqual(same(lane), same(plain))
        registered = read_json(ROOT / 'experiments/summarization/experiment.json')['cases']
        self.assertEqual(registered['ollama-inkling2-mini-vary-seed'], 'cases/ollama-inkling2-mini-vary-seed.example.json')


class SummaryCampaignTests(unittest.TestCase):
    def test_all_example_plans_freeze_sources(self):
        from llm_eval.orchestration.planner import compile_campaign
        paths = [ROOT / 'campaigns/summarization-smoke.json',
                 *sorted((ROOT / 'configs/examples/summarization').glob('*/campaign-*.json'))]
        self.assertEqual(len(paths), 7)
        for path in paths:
            with self.subTest(path=path.name):
                plan = compile_campaign(path, ROOT)
                self.assertEqual(len(plan['jobs']), 1)
                job = plan['jobs'][0]
                self.assertEqual(job['status'], 'planned')
                sources = [item for item in job['input_files'] if Path(item['path']).parent.name == 'sources']
                self.assertEqual(len(sources), 4)
                self.assertTrue(all(item['sha256'] == sha256_file(item['path']) for item in sources))

    def test_fixture_scheduler_report_and_redaction(self):
        from llm_eval.orchestration.planner import compile_campaign
        from llm_eval.orchestration.scheduler import initialize, run_campaign
        from llm_eval.reporting.publish import validate_bundle
        import gzip
        with tempfile.TemporaryDirectory() as temp:
            # Exercise the real worker subprocess. The synthetic flag bypasses only
            # hardware preflight, never scheduling, hashing or report generation.
            inventory = read_json(ROOT / 'configs/targets/local.example.json')
            inventory['targets']['raider']['lock_root'] = str(Path(temp) / 'locks')
            write_json(Path(temp) / 'inventory.json', inventory)
            campaign = read_json(ROOT / 'campaigns/summarization-smoke.json')
            campaign['inventory'] = 'inventory.json'
            write_json(Path(temp) / 'campaign.json', campaign)
            plan = compile_campaign(Path(temp) / 'campaign.json', ROOT)
            directory = initialize(plan, Path(temp) / 'runs')
            self.assertEqual(run_campaign(directory), 0)
            self.assertEqual(run_campaign(directory), 0)
            experiment = directory / 'experiments' / plan['experiments'][0]['experiment_run_id']
            spec, manifest, _ = validate_bundle(experiment / 'report')
            destination = experiment / 'report/bundle' / spec['report_path']
            data = read_json(destination / 'summarization-summary.json')['jobs'][0]
            self.assertEqual(data['distinct_tasks'], 4)
            self.assertEqual(data['proxy_pass_rate'], 1)
            self.assertEqual(data['rouge_l_f1_macro'], 1)
            self.assertEqual(data['timing_all_measured_repetitions']['requests'], 0)
            self.assertTrue(manifest['synthetic'])
            raw = gzip.decompress((destination / 'raw/measurements.jsonl.gz').read_bytes()).decode()
            rows = [json.loads(line)['data'] for line in raw.splitlines() if json.loads(line)['record_type'] == 'request']
            self.assertEqual(len(rows), 16)
            self.assertTrue(all(row['elapsed_s'] is None and 'output' not in row for row in rows))
            self.assertNotIn('Mina will send', raw)
            state = read_json(directory / 'campaign.json')
            self.assertEqual(len(state['jobs'][plan['jobs'][0]['job_id']]['attempts']), 1)


if __name__ == '__main__':
    unittest.main()
