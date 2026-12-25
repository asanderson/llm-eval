"""Report questions, answer matching, frozen inputs, the dataset helper and campaign exports; no model or GPU."""
from contextlib import redirect_stdout
from copy import deepcopy
import gzip
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from llm_eval.common import read_json, sha256_file, write_json


ROOT = Path(__file__).resolve().parents[1]
EXPERIMENT = ROOT / 'experiments/financial-analysis'
SUITE = EXPERIMENT / 'workloads/original-v1.json'


def task(answer, *, category='lookup'):
    return {'id': 'q', 'category': category, 'question': 'What was revenue in 2025?', 'answer': answer,
            'document_id': 'd', 'document': '|  | 2025 |\n|---|---|\n| Revenue | 48,200 |',
            'document_sha256': 'a' * 64, 'fixture_response': '{"answer": 48200}'}


class AnswerTests(unittest.TestCase):
    def test_numbers_match_within_one_percent_of_any_accepted_value(self):
        from llm_eval.experiments.financial_analysis.answers import number_matches
        self.assertTrue(number_matches(9.6, [9.635533, 0.096355]))
        self.assertTrue(number_matches(0.0964, [9.635533, 0.096355]))
        self.assertFalse(number_matches(9.5, [9.635533]))
        self.assertTrue(number_matches(0.004, [0]))
        self.assertFalse(number_matches(0.006, [0]))
        self.assertFalse(number_matches(-0.6, [0.6]))
        for value in (True, '9.6', None, float('inf'), float('nan'), 10 ** 400, [9.6]):
            with self.subTest(value=value):
                self.assertFalse(number_matches(value, [9.6]))

    def test_text_answers_are_normalized_sets_with_token_f1(self):
        from llm_eval.experiments.financial_analysis.answers import span_f1, span_matches, span_tokens
        self.assertEqual(span_tokens('The Island Routes, 1,200'), ['island', 'routes', '1200.0'])
        gold = ['Cloud subscriptions', 'Support and services']
        self.assertTrue(span_matches(['support and services.', 'the cloud subscriptions'], gold))
        self.assertFalse(span_matches(['Cloud subscriptions'], gold))
        self.assertAlmostEqual(span_f1(['Cloud subscriptions'], gold), 0.5)
        self.assertAlmostEqual(span_f1('Cloud subscriptions and support', gold), 1 / 3)
        self.assertTrue(span_matches(2025, ['2025']))
        for reply, answer, same in ((-0.6, '-0.6', True), (0.6, '-0.6', False), (-2088, '(2,088)', True), ('$ (2,088)', '(2,088)', True), (2088, '(2,088)', True),
                                    (2088, '-2,088', False), ([19, 41], '(19)', False), ('Annual Report 2019', 'Annual Report (2019)', True),
                                    (6.14, '6.14 per cent', True), ('2018–2019', '2018-2019', True), ('the Company’s cash', "Company's cash", True),
                                    (0.1, '$.10', True), (10, '$.10', False), (1234, '€1,234', True), ('US$1,234', '1,234', True), ('5.3 percent', '5.3%', True),
                                    ('−5', '-5', True), ('(5.3%)', -5.3, True), (0, '-0', True), ('2018-2019', '2018', False)):
            with self.subTest(reply=reply, answer=answer):
                self.assertEqual(span_matches(reply, [str(answer)]), same)
        self.assertTrue(span_matches([19, 41], ['(19)', '(41)']))      # shares forfeited, printed as in accounts
        self.assertEqual([span_f1(reply, ['(2,088)']) for reply in (2088, -2088, 2089)], [1.0, 1.0, 0.0])
        self.assertEqual((span_matches('$1.5 million', ['$1.5 million'] * 2), span_f1('$1.5 million', ['$1.5 million'] * 2)), (True, 1.0))
        eight = [f'item {n}' for n in range(8)]
        self.assertAlmostEqual(span_f1(eight, eight[::-1]), 1.0)
        self.assertAlmostEqual(span_f1(eight[:7], eight[::-1]), 7 / 8)

    def test_gold_answers_are_checked(self):
        from llm_eval.experiments.financial_analysis.answers import check_gold
        for gold in ({'type': 'number', 'values': []}, {'type': 'number', 'values': [True]},
                     {'type': 'number', 'values': [1], 'value': 1}, {'type': 'boolean', 'value': 1},
                     {'type': 'span', 'values': ['...']}, {'type': 'none', 'values': []}, {'type': 'date'}, []):
            with self.subTest(gold=gold), self.assertRaises(ValueError):
                check_gold(gold)


class WorkloadTests(unittest.TestCase):
    def write_suite(self, base, documents, questions):
        files = {}
        for name, rows in (('documents', documents), ('questions', questions)):
            path = base / f'{name}.jsonl'
            path.write_bytes(''.join(json.dumps(row) + '\n' for row in rows).encode('utf-8'))
            files[name] = {'file': f'{name}.jsonl', 'sha256': sha256_file(path)}
        suite = {'schema_version': 1, 'id': 'tiny-v1', 'origin': 'Original test', 'license': 'CC0-1.0', **files}
        write_json(base / 'suite.json', suite)
        return base / 'suite.json'

    def test_reply_contract_is_one_strict_json_object(self):
        from llm_eval.experiments.financial_analysis.workload import score
        sample = task({'type': 'number', 'values': [48200, 48200000]})
        self.assertTrue(score('{"answer": 48200}', sample)['answer_correct'])
        self.assertTrue(score('{"answer": 48200000.0, "steps": "thousands to dollars"}', sample)['answer_correct'])
        wrong = score('{"answer": 44050}', sample)
        self.assertEqual((wrong['answer_correct'], wrong['prediction_valid'], wrong['answer_error']),
                         (False, True, None))
        self.assertNotIn('status', wrong)
        self.assertFalse(score('{"answer": "48,200"}', sample)['answer_correct'])
        self.assertTrue(score('{"answer": 48200, "steps": null}', sample)['answer_correct'])
        for text in ('48200', '```json\n{"answer": 48200}\n```', '{"answer": 48200, "unit": "USD"}',
                     '{"answer": 1, "answer": 48200}', '{"answer": NaN}', '{"answer": 48200, "steps": 3}',
                     '{"steps": "no answer"}', '[{"answer": 48200}]', 'The answer is 48200.'):
            with self.subTest(text=text):
                result = score(text, sample)
                self.assertEqual((result['status'], result['error_type'], result['answer_error']),
                                 ('invalid', 'InvalidAnswer', 'invalid_output_contract'))
                self.assertFalse(result['quality_pass'])
        missing = score(None, sample)
        self.assertEqual((missing['answer_type'], missing['answer_error'], missing['quality_pass']),
                         ('number', 'missing_response', False))
        self.assertNotIn('status', missing)

    def test_booleans_unanswerables_and_abstentions(self):
        from llm_eval.experiments.financial_analysis.workload import score
        yes = task({'type': 'boolean', 'value': True}, category='comparison')
        self.assertTrue(score('{"answer": true}', yes)['answer_correct'])
        for text in ('{"answer": 1}', '{"answer": "yes"}', '{"answer": false}'):
            with self.subTest(text=text):
                self.assertFalse(score(text, yes)['answer_correct'])
        unanswerable = task({'type': 'none'}, category='unanswerable')
        declined = score('{"answer": null}', unanswerable)
        self.assertEqual((declined['answer_correct'], declined['abstained']), (True, False))
        self.assertFalse(score('{"answer": 0}', unanswerable)['answer_correct'])
        abstained = score('{"answer": null}', task({'type': 'number', 'values': [1]}))
        self.assertEqual((abstained['answer_correct'], abstained['abstained'], abstained['answer_kind']),
                         (False, True, 'null'))

    def test_gold_answers_and_fixture_responses_never_enter_messages(self):
        from llm_eval.experiments.financial_analysis.workload import messages
        sample = task({'type': 'number', 'values': [48200]})
        before = messages(sample, {})
        changed = deepcopy(sample)
        changed['answer'] = {'type': 'number', 'values': [777777]}
        changed['fixture_response'] = 'DO NOT COPY THIS ANSWER'
        self.assertEqual(messages(changed, {}), before)
        self.assertIn('| Revenue | 48,200 |', before[1]['content'])
        self.assertIn(sample['question'], before[1]['content'])
        self.assertIn('null', before[0]['content'])

    def test_suite_validates_fields_ids_gold_and_file_bytes(self):
        from llm_eval.experiments.financial_analysis.workload import load_suite
        document = {'id': 'd1', 'text_before': ['Amounts in millions.'], 'table': [['', '2025'], ['Revenue', '12']],
                    'text_after': []}
        question = {'id': 'q1', 'document': 'd1', 'category': 'lookup', 'question': 'What was revenue?',
                    'answer': {'type': 'number', 'values': [12]}}
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            path = self.write_suite(base, [document], [question])
            suite = load_suite(path)
            self.assertEqual((len(suite['tasks']), suite['documents']), (1, 1))
            self.assertIn('| Revenue | 12 |', suite['tasks'][0]['document'])
            changes = {
                'unknown document': ([document], [dict(question, document='d2')]),
                'duplicate question': ([document], [question, question]),
                'duplicate document': ([document, document], [question]),
                'bad gold': ([document], [dict(question, answer={'type': 'number', 'values': ['12']})]),
                'bad category': ([document], [dict(question, category='Lookup')]),
                'bad id': ([document], [dict(question, id='-q1')]),
                'extra field': ([document], [dict(question, source='x')]),
                'empty row': ([dict(document, table=[['', '2025'], []])], [question]),
                'empty question': ([document], [dict(question, question=' ')]),
            }
            for change, (documents, questions) in changes.items():
                with self.subTest(change=change), self.assertRaises(ValueError):
                    load_suite(self.write_suite(base, documents, questions))
            path = self.write_suite(base, [document], [question])
            (base / 'questions.jsonl').write_bytes((json.dumps(question) + '\n').replace('12', '13').encode())
            with self.assertRaisesRegex(ValueError, 'SHA256'):
                load_suite(path)
            suite = read_json(path)
            suite['questions']['file'] = '../questions.jsonl'
            write_json(path, suite)
            with self.assertRaises(ValueError):
                load_suite(path)

    def test_duplicate_json_keys_are_refused(self):
        from llm_eval.experiments.financial_analysis.workload import load_suite
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            path = self.write_suite(base, [{'id': 'd1', 'text_before': ['x'], 'table': [], 'text_after': []}],
                                    [{'id': 'q1', 'document': 'd1', 'category': 'lookup', 'question': 'x?',
                                      'answer': {'type': 'none'}}])
            self.assertEqual(len(load_suite(path)['tasks']), 1)
            raw = b'{"id": "d1", "id": "d2", "text_before": ["x"], "table": [], "text_after": []}\n'
            (base / 'documents.jsonl').write_bytes(raw)
            suite = read_json(path)
            suite['documents']['sha256'] = sha256_file(base / 'documents.jsonl')
            write_json(path, suite)
            with self.assertRaisesRegex(ValueError, 'Duplicate JSON key'):
                load_suite(path)

    def test_tables_render_as_markdown(self):
        from llm_eval.experiments.financial_analysis.workload import render_table
        self.assertEqual(render_table([['A', 'B|C'], ['x  y']]), '| A | B\\|C |\n|---|---|\n| x y |  |')

    def test_bundled_suite_matches_its_design(self):
        from collections import Counter
        from llm_eval.experiments.financial_analysis.workload import load_suite
        suite = load_suite(SUITE)
        self.assertEqual((len(suite['tasks']), suite['documents'], suite['license']), (24, 4, 'CC0-1.0'))
        self.assertEqual(Counter(task['answer']['type'] for task in suite['tasks']),
                         {'number': 14, 'boolean': 4, 'none': 4, 'span': 2})
        self.assertEqual(set(Counter(task['category'] for task in suite['tasks']).values()), {4})
        for name in ('documents', 'questions'):
            self.assertNotIn(b'\r\n', (SUITE.parent / f'original-v1/{name}.jsonl').read_bytes())


class MetricTests(unittest.TestCase):
    def row(self, name, answer, text, *, status='ok', repetition=0, category='lookup'):
        from llm_eval.experiments.financial_analysis.workload import score
        sample = dict(task(answer, category=category), id=name)
        return {'task_id': name, 'category': category, 'status': status, 'warmup': False,
                'repetition': repetition, 'elapsed_s': 2, 'synthetic': False, **score(text, sample)}

    def test_first_repetition_counts_and_failures_stay_in_denominators(self):
        from llm_eval.experiments.financial_analysis.metrics import qa_metrics
        number, spans = {'type': 'number', 'values': [10]}, {'type': 'span', 'values': ['A b', 'C d']}
        rows = [self.row('a', number, '{"answer": 10}'),
                self.row('b', number, '{"answer": 12}'),
                self.row('b', number, '{"answer": 10}', repetition=1),
                self.row('c', {'type': 'boolean', 'value': True}, None, status='error', category='comparison'),
                self.row('d', {'type': 'none'}, '{"answer": null}', category='unanswerable'),
                self.row('e', {'type': 'none'}, '{"answer": 5}', category='unanswerable'),
                self.row('f', spans, '{"answer": ["a b"]}'),
                self.row('g', {'type': 'number', 'values': [1]}, 'not JSON'),
                {**self.row('a', number, '{"answer": 10}'), 'warmup': True}]
        result = qa_metrics(rows)
        self.assertEqual((result['questions'], result['measured_requests'], result['correct']), (7, 8, 2))
        self.assertAlmostEqual(result['accuracy'], 2 / 7)
        self.assertEqual((result['answerable_questions'], result['answerable_accuracy']), (5, 1 / 5))
        self.assertEqual((result['unanswerable_declined'], result['unanswerable_answered']), (1, 1))
        self.assertEqual((result['span_questions'], result['span_f1_mean']), (1, 0.5))
        self.assertEqual((result['invalid_answers'], result['errors'], result['missing_questions']), (1, 1, 0))
        self.assertEqual(result['by_answer_type']['number'], {'questions': 3, 'correct': 1, 'accuracy': 1 / 3})
        self.assertEqual(result['by_category']['unanswerable']['correct'], 1)
        self.assertEqual(result['timing_all_measured_repetitions']['elapsed_s']['requests'], 6)
        self.assertEqual(result['first_request_status'], {'error': 1, 'invalid': 1, 'ok': 5})

    def test_missing_planned_questions_and_superseded_attempts(self):
        from llm_eval.experiments.financial_analysis.metrics import qa_report, report_supplement
        from llm_eval.experiments.financial_analysis.workload import score
        number = {'type': 'number', 'values': [10]}
        current = self.row('a', number, '{"answer": 10}')
        planned = [{'task_id': name, 'category': 'lookup', **score(None, dict(task(number), id=name))}
                   for name in ('a', 'b')]
        records = [{'job_id': 'j', 'attempt_id': 'new', 'record_type': 'request', 'latest_attempt': True,
                    'data': current},
                   {'job_id': 'j', 'attempt_id': 'new', 'record_type': 'metadata', 'latest_attempt': True,
                    'source_file': 'metadata.json', 'data': {'planned_tasks': planned, 'synthetic': False}},
                   {'job_id': 'j', 'attempt_id': 'old', 'record_type': 'request', 'latest_attempt': False,
                    'data': self.row('b', number, '{"answer": 10}')}]
        report = qa_report(records)[0]
        self.assertEqual((report['questions'], report['missing_questions'], report['accuracy']), (2, 1, 0.5))
        _, markdown = report_supplement(records)
        self.assertIn('| j | - | 2 | 0.5 | 1/2 | - | - | - | 0 (0) / 0 / 1 |', markdown)
        self.assertIn('(financial-analysis-summary.json)', markdown)
        self.assertEqual(report_supplement([]), (None, ''))

    def cut_malformed_and_whole(self):
        number, whole = {'type': 'number', 'values': [10]}, '{"answer": 10}'
        return [{**self.row('cut', number, whole[:9]), 'finish_reason': 'length'},
                {**self.row('malformed', number, 'The answer is 10.'), 'finish_reason': 'stop'},
                {**self.row('whole-at-cap', number, whole), 'finish_reason': 'length'},
                {**self.row('whole-at-cap', number, whole[:9], repetition=1), 'finish_reason': 'length'}]

    def test_invalid_answers_cut_for_length_are_counted_apart(self):
        from llm_eval.experiments.financial_analysis.metrics import qa_metrics
        result = qa_metrics(self.cut_malformed_and_whole())
        self.assertEqual((result['invalid_answers'], result.get('truncated_answers')), (2, 1))
        self.assertEqual((result['questions'], result['correct']), (3, 1))

    def test_report_table_shows_how_many_invalid_answers_were_cut_for_length(self):
        from llm_eval.experiments.financial_analysis.metrics import report_supplement
        records = [{'job_id': 'j', 'attempt_id': 'a', 'record_type': 'request', 'latest_attempt': True, 'data': row}
                   for row in self.cut_malformed_and_whole()]
        markdown = report_supplement(records)[1]
        self.assertIn('| Invalid (truncated) / error / missing |', markdown)
        self.assertIn('| 2 (1) / 0 / 0 |', markdown)
        self.assertIn('cut for length (finish reason `length`), as when a reply reaches the output cap', markdown)


class CampaignTests(unittest.TestCase):
    def job(self):
        from llm_eval.orchestration.planner import compile_campaign
        return compile_campaign(ROOT / 'campaigns/financial-analysis-smoke.json', ROOT)['jobs'][0]

    def test_invalid_fixture_response_fails_the_attempt_without_losing_denominators(self):
        from llm_eval.experiments.financial_analysis import execute
        from llm_eval.experiments.financial_analysis.metrics import qa_metrics
        with tempfile.TemporaryDirectory() as directory:
            with patch('llm_eval.experiments.financial_analysis.fixture_response', return_value='not JSON'):
                result = execute(self.job(), Path(directory), ROOT)
            rows = [json.loads(line) for line in (Path(directory) / 'requests.jsonl').read_text().splitlines()]
            self.assertEqual(result['status'], 'failed')
            self.assertTrue(all(row['status'] == 'invalid' and row['answer_type'] for row in rows))
            summary = qa_metrics(rows)
            self.assertEqual((summary['accuracy'], summary['invalid_answers']), (0, 24))

    def test_request_errors_are_not_declined_unanswerables(self):
        from llm_eval.experiments.financial_analysis import execute
        from llm_eval.experiments.financial_analysis.metrics import qa_metrics
        with tempfile.TemporaryDirectory() as directory:
            with patch('llm_eval.experiments.financial_analysis.fixture_response', side_effect=TimeoutError('x')):
                result = execute(self.job(), Path(directory), ROOT)
            rows = [json.loads(line) for line in (Path(directory) / 'requests.jsonl').read_text().splitlines()]
            self.assertEqual(result['status'], 'failed')
            summary = qa_metrics(rows)
            self.assertEqual((summary['accuracy'], summary['errors'], summary['unanswerable_declined']), (0, 24, 0))

    def test_fixture_campaign_exports_scores_without_invented_performance(self):
        from llm_eval.experiments.financial_analysis import execute
        from llm_eval.orchestration.planner import compile_campaign
        from llm_eval.orchestration.scheduler import initialize
        from llm_eval.reporting.experiment import build_report
        from llm_eval.reporting.publish import validate_bundle
        plan = compile_campaign(ROOT / 'campaigns/financial-analysis-smoke.json', ROOT)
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
                self.assertEqual(len(rows), 24 * 3)
                self.assertTrue(all(row['synthetic'] and row['elapsed_s'] is None for row in rows))
                self.assertTrue(all('output' not in row and len(row['document_sha256']) == 64 for row in rows))
                state['jobs'][job['job_id']] = {'status': 'succeeded', 'attempts': [
                    {'attempt_id': 'attempt-fixture', 'output': relative, 'status': 'succeeded'}]}
            write_json(campaign / 'campaign.json', state)
            for experiment in plan['experiments']:
                report = build_report(campaign / 'experiments' / experiment['experiment_run_id'])
                spec, manifest, _ = validate_bundle(report)
                destination = report / 'bundle' / spec['report_path']
                summary = read_json(destination / 'financial-analysis-summary.json')[0]
                self.assertEqual((summary['questions'], summary['correct']), (24, 20))
                self.assertEqual((summary['span_f1_mean'], summary['abstentions']), (0.75, 1))
                self.assertEqual((summary['unanswerable_declined'], summary['unanswerable_answered']), (3, 1))
                self.assertEqual(summary['by_answer_type']['number'], {'questions': 14, 'correct': 12,
                                                                       'accuracy': 12 / 14})
                self.assertEqual(summary['timing_all_measured_repetitions']['elapsed_s']['requests'], 0)
                for key in ('benchmark', 'questions', 'accuracy'):      # what the top five reads (rankings.measure)
                    self.assertIn(key, summary)
                suite = read_json(SUITE)
                self.assertEqual(summary['suite'], {key: suite[key] for key in ('id', 'origin', 'license')})
                self.assertIn('Test set `original-v1`, license CC0-1.0:', (destination / 'README.md').read_text())
                self.assertTrue(manifest['synthetic'])
                raw = gzip.decompress((destination / 'raw/measurements.jsonl.gz').read_bytes()).decode()
                for text in ('Harbor Lane Instruments', 'What was operating income', '"values"'):
                    self.assertNotIn(text, raw)
                self.assertIn('financial-analysis-summary.json', (destination / 'README.md').read_text())
                first = manifest['report_fingerprint']
                build_report(campaign / 'experiments' / experiment['experiment_run_id'])
                self.assertEqual(validate_bundle(report)[1]['report_fingerprint'], first)

    def test_results_index_and_quickstart_know_the_experiment(self):
        from llm_eval.orchestration.quickstart import PRESETS
        from llm_eval.reporting import recommend, task_scores
        self.assertEqual(PRESETS['financial-analysis'], 'campaigns/financial-analysis-smoke.json')
        self.assertEqual(recommend.EXPERIMENTS['financial-analysis'][0], 'Financial analysis')
        line = task_scores.describe('financial-analysis', {'accuracy': 0.5, 'questions': 24, 'invalid_answers': 1,
                                                           'unanswerable_declined': 3, 'unanswerable_questions': 4})
        self.assertEqual(line, 'accuracy 50.00% on 24 questions, 1 invalid, unanswerable declined 3/4')
        workflow = (ROOT / '.github/workflows/experiment-smoke.yml').read_text(encoding='utf-8')
        self.assertIn('          - financial-analysis\n', workflow)


FINQA = [
    {'id': 'ABC/2019/page_12.pdf-1', 'filename': 'ABC/2019/page_12.pdf', 'pre_text': ['revenue grew in 2019 .'],
     'post_text': ['amounts are in millions .'], 'table_ori': [['', '2019', '2018'], ['revenue', '$ 120', '$ 100']],
     'qa': {'question': 'what was the percentage change in revenue from 2018 to 2019?', 'answer': '20%',
            'program': 'subtract(120, 100), divide(#0, 100)', 'exe_ans': 0.2}},
    {'id': 'ABC/2019/page_12.pdf-2', 'filename': 'ABC/2019/page_12.pdf', 'pre_text': ['revenue grew in 2019 .'],
     'post_text': [], 'table_ori': [['', '2019', '2018'], ['revenue', '$ 120', '$ 100']],
     'qa': {'question': 'was revenue greater in 2019 than in 2018?', 'answer': 'yes',
            'program': 'greater(120, 100)', 'exe_ans': 'yes'}},
    {'id': 'ABC/2019/page_13.pdf-1', 'filename': 'ABC/2019/page_13.pdf', 'pre_text': [], 'post_text': [],
     'table_ori': [['', '2019'], ['cash', '7']],
     'qa': {'question': 'what is the answer?', 'answer': 'n/a', 'program': '', 'exe_ans': 'n/a'}},
]

TATQA = [{'table': {'uid': 'table-1', 'table': [['', '2019', '2018'], ['Revenue', '1,200', '1,000']]},
          'paragraphs': [{'uid': 'p2', 'order': 2, 'text': 'Second paragraph.'},
                         {'uid': 'p1', 'order': 1, 'text': 'Amounts are in thousands.'}],
          'questions': [
              {'uid': 'q-1', 'question': 'What was revenue in 2019?', 'answer': ['1,200'], 'answer_type': 'span',
               'scale': 'thousand'},
              {'uid': 'q-2', 'question': 'What was the change in revenue?', 'answer': 200,
               'answer_type': 'arithmetic', 'scale': 'thousand'},
              {'uid': 'q-3', 'question': 'What was the percentage change?', 'answer': 20,
               'answer_type': 'arithmetic', 'scale': 'percent'},
              {'uid': 'q-4', 'question': 'Which years does the table show?', 'answer': ['2019', '2018'],
               'answer_type': 'multi-span', 'scale': ''},
              {'uid': 'q-5', 'question': 'Why?', 'answer': 'x', 'answer_type': 'free-form', 'scale': ''}]}]


class PrepareTests(unittest.TestCase):
    def test_finqa_records_become_questions_with_accepted_values(self):
        from llm_eval.experiments.financial_analysis.prepare import from_finqa
        documents, questions, skipped = from_finqa(deepcopy(FINQA))
        self.assertEqual(skipped, {'ValueError': 1})
        self.assertEqual([q['id'] for q in questions], ['ABC-2019-page_12.pdf-1', 'ABC-2019-page_12.pdf-2'])
        self.assertEqual(questions[0]['answer'], {'type': 'number', 'values': [0.2, 20.0]})
        self.assertEqual(questions[0]['category'], 'two-step')
        self.assertEqual((questions[1]['answer'], questions[1]['category']),
                         ({'type': 'boolean', 'value': True}, 'comparison'))
        self.assertEqual(documents[0]['table'], FINQA[0]['table_ori'])

    def test_finqa_percentages_are_accepted_exactly_and_disagreements_counted(self):
        from llm_eval.experiments.financial_analysis.prepare import finqa_answer, finqa_disagrees
        cases = [('14%', 0.14464, 'what percentage is it?', [0.14464, 14.0, 14.464], False),      # published as a whole number
                 ('5.7%', 0.0568, 'what percentage is it?', [0.0568, 5.7, 5.68], False),
                 ('', 1.11971, 'what is the percentage difference?', [1.11971, 111.971], False),      # nothing published
                 ('', 94.0, 'what is the total?', [94.0], False),
                 ('42%', -0.38213, 'what is the percentage change?', [-0.38213, 42.0], True),
                 ('.9%', 0.00927, 'what percentage is it?', [0.00927, 0.9, 0.927], False),      # no digit before the point
                 ('$ 94', 94.0, 'what is the total?', [94.0], False)]
        for published, executed, question, values, disagrees in cases:
            with self.subTest(published=published, executed=executed):
                qa = {'answer': published, 'exe_ans': executed, 'question': question}
                self.assertEqual(finqa_answer(qa), {'type': 'number', 'values': values})
                self.assertEqual(finqa_disagrees(qa), disagrees)

    def test_a_single_tatqa_amount_with_a_unit_word_is_a_number(self):
        from llm_eval.experiments.financial_analysis.prepare import tatqa_answer
        def answer(*values):
            return tatqa_answer({'answer': list(values), 'answer_type': 'span', 'scale': ''})
        for text, values in (('$1.9 million', [1.9, 1900000.0]), ('€1.3 billion', [1.3, 1300000000.0]), ('$ (2,088) thousand', [-2088.0, -2088000.0, 2088.0, 2088000.0]),
                             ('£59.1m', [59.1, 59100000.0]), ('£(8.1m)', [-8.1, -8100000.0, 8.1, 8100000.0]), ('RMB77 million', [77.0, 77000000.0]),
                             ('US$ 12 Million', [12.0, 12000000.0])):
            with self.subTest(text=text):
                self.assertEqual(answer(text), {'type': 'number', 'values': values})
        for values in (('2019',), ('1,200',), ('$1.9 million', '$2.3 million'), ('about $1.9 million in cash',)):
            with self.subTest(values=values):
                self.assertEqual(answer(*values), {'type': 'span', 'values': list(values)})      # a year or a copied figure stays exact text

    def test_tatqa_tables_become_documents_with_scaled_values(self):
        from llm_eval.experiments.financial_analysis.prepare import from_tatqa
        documents, questions, skipped = from_tatqa(deepcopy(TATQA))
        self.assertEqual(skipped, {'ValueError': 1})
        self.assertEqual(documents[0]['text_after'], ['Amounts are in thousands.', 'Second paragraph.'])
        answers = {q['id']: q['answer'] for q in questions}
        self.assertEqual(answers['q-1'], {'type': 'span', 'values': ['1,200']})
        self.assertEqual(answers['q-2'], {'type': 'number', 'values': [200, 200000.0]})
        self.assertEqual(answers['q-3'], {'type': 'number', 'values': [20, 0.2]})
        self.assertEqual(answers['q-4'], {'type': 'span', 'values': ['2019', '2018']})
        self.assertEqual([q['category'] for q in questions], ['span', 'arithmetic', 'arithmetic', 'multi-span'])

    def test_command_writes_a_loadable_suite_and_prints_counts_only(self):
        from llm_eval.experiments.financial_analysis.prepare import main
        from llm_eval.experiments.financial_analysis.workload import load_suite
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            (base / 'source').mkdir()
            source = base / 'source/tatqa_dataset_test_gold.json'
            source.write_text(json.dumps(TATQA), encoding='utf-8')
            printed = io.StringIO()
            with redirect_stdout(printed):
                self.assertEqual(main(['--tatqa', str(source), '--output', str(base / 'suite'), '--id', 'tatqa-test',
                                       '--origin', 'Test copy', '--license', 'CC-BY-4.0']), 0)
            summary = json.loads(printed.getvalue())
            self.assertEqual((summary['questions'], summary['documents']), (4, 1))
            self.assertEqual(summary['answer_types'], {'number': 2, 'span': 2})
            self.assertNotIn('1,200', printed.getvalue())
            suite = load_suite(base / 'suite/tatqa-test.json')
            self.assertEqual(len(suite['tasks']), 4)
            source.write_text(json.dumps(FINQA), encoding='utf-8')
            with redirect_stdout(io.StringIO()):
                self.assertEqual(main(['--finqa', str(source), '--output', str(base / 'suite'), '--id', 'finqa-sample',
                                       '--origin', 'Test copy.', '--license', 'MIT', '--sample', '1', '--seed', '7']), 0)
            suite = load_suite(base / 'suite/finqa-sample.json')
            self.assertEqual((len(suite['tasks']), suite['documents']), (1, 1))      # only the excerpt that the sample uses
            self.assertEqual(suite['origin'], 'Test copy. A sample of 1 of 2 questions, seed 7.')


class ExampleTests(unittest.TestCase):
    def test_bundled_cases_pin_inputs_and_all_os_examples_plan(self):
        from llm_eval.orchestration.planner import compile_campaign
        from llm_eval.reporting.index import origins
        plan = compile_campaign(ROOT / 'campaigns/financial-analysis-smoke.json', ROOT)
        self.assertEqual(len(plan['jobs']), 1)
        pinned = [p for p in plan['jobs'][0]['input_files'] if p['path'].endswith('.jsonl')]
        self.assertEqual(len(pinned), 2)
        self.assertTrue(all(p['sha256'] == sha256_file(p['path']) for p in pinned))
        known = origins(ROOT)
        for platform in ('raider-windows', 'raider-wsl', 'raider-ubuntu'):
            with self.subTest(platform=platform):
                compiled = compile_campaign(ROOT / f'configs/examples/financial-analysis/{platform}/campaign.json',
                                            ROOT)
                self.assertEqual(len(compiled['jobs']), 6)
                self.assertEqual({j['hardware_config_id'] for j in compiled['jobs']}, {platform})
                self.assertTrue(all(j['status'] == 'planned' for j in compiled['jobs']))
                for case in (j['parameters'] for j in compiled['jobs']):      # neutral penalties, no draft model, one cap for all
                    self.assertEqual((case['sampling'], case['config']['speculative_decoding']), ('greedy', 'disabled'))
                    self.assertEqual(case['max_output_tokens'], 2048)
                    self.assertIn(case['identity']['model'], known)      # a model without an origin shows as "not recorded"


if __name__ == '__main__':
    unittest.main()
