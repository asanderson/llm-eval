"""Entity mentions, strict matching, frozen inputs, the dataset helper and campaign exports; no model or GPU."""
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
EXPERIMENT = ROOT / 'experiments/entity-recognition'
SUITE = EXPERIMENT / 'workloads/original-v1.json'
TYPES = [{'id': 'person', 'description': 'A person'}, {'id': 'location', 'description': 'A place'}]


def task(text, gold):
    return {'id': 't', 'category': 'basic', 'text': text, 'gold': gold, 'types': ['person', 'location'],
            'entity_types': TYPES, 'types_sha256': 'b' * 64, 'text_sha256': 'a' * 64,
            'fixture_response': '{"entities": []}'}


def reply(*pairs):
    return json.dumps({'entities': [{'text': text, 'type': kind} for text, kind in pairs]})


class EntityTests(unittest.TestCase):
    def test_matching_is_strict_on_text_and_type_and_counts_each_occurrence(self):
        from llm_eval.experiments.entity_recognition.entities import match
        text = 'Jordan met Jordan Lee in Jordan, and Jordan Lee left.'
        gold = [('Jordan', 'person'), ('Jordan Lee', 'person'), ('Jordan', 'location'), ('Jordan Lee', 'person')]
        types = ['person', 'location']
        same = match(list(reversed(gold)), gold, types, text)
        self.assertEqual((same['true_positives'], same['exact_match']), (4, True))
        counts = match([('Jordan', 'person'), ('Jordan', 'person'), ('Jordan Lee', 'person'), ('jordan', 'location'),
                        ('Amman', 'location'), ('Jordan', 'country')], gold, types, text)
        self.assertEqual((counts['true_positives'], counts['false_positives'], counts['false_negatives']), (2, 4, 2))
        self.assertEqual((counts['unknown_type_mentions'], counts['unsupported_mentions']), (1, 2))
        self.assertEqual((counts['text_true_positives'], counts['text_false_positives'],
                          counts['text_false_negatives']), (3, 3, 1))
        self.assertEqual(counts['by_type'], [{'type': 'person', 'tp': 2, 'fp': 1, 'fn': 1},
                                             {'type': 'location', 'tp': 0, 'fp': 2, 'fn': 1}])
        self.assertFalse(counts['exact_match'])


class WorkloadTests(unittest.TestCase):
    def write_suite(self, base, rows, types=TYPES):
        path = base / 'texts.jsonl'
        path.write_bytes(''.join(json.dumps(row) + '\n' for row in rows).encode('utf-8'))
        suite = {'schema_version': 1, 'id': 'tiny-v1', 'origin': 'Original test', 'license': 'CC0-1.0',
                 'entity_types': types, 'texts': {'file': 'texts.jsonl', 'sha256': sha256_file(path)}}
        write_json(base / 'suite.json', suite)
        return base / 'suite.json'

    def test_reply_contract_is_one_strict_json_object(self):
        from llm_eval.experiments.entity_recognition.workload import score
        sample = task('Mara Quill lives in Lisbon.', [('Mara Quill', 'person'), ('Lisbon', 'location')])
        good = score(reply(('Mara Quill', 'person'), ('Lisbon', 'location')), sample)
        self.assertEqual((good['exact_match'], good['quality_pass'], good['answer_error']), (True, True, None))
        self.assertNotIn('status', good)
        for text in ('Mara Quill (person)', '```json\n{"entities": []}\n```', '{"entities": [], "note": "x"}',
                     '{"entities": {"text": "Lisbon", "type": "location"}}', '{"entities": [{"text": "Lisbon"}]}',
                     '{"entities": [{"text": " ", "type": "location"}]}', '{"entities": [{"text": 5, "type": "x"}]}',
                     '{"entities": [{"text": "Lisbon", "type": "location", "start": 20}]}',
                     '{"entities": [], "entities": []}', '{"entities": [NaN]}', '[{"entities": []}]',
                     '{"entities": ["Lisbon"]}', '{"entities": [{"text": "Lisbon", "type": null}]}'):
            with self.subTest(text=text):
                result = score(text, sample)
                self.assertEqual((result['status'], result['error_type'], result['answer_error']),
                                 ('invalid', 'InvalidEntities', 'invalid_output_contract'))
                self.assertEqual((result['true_positives'], result['false_negatives']), (0, 2))
        missing = score(None, sample)
        self.assertEqual((missing['false_negatives'], missing['exact_match'], missing['answer_error']),
                         (2, False, 'missing_response'))
        self.assertNotIn('status', missing)

    def test_whitespace_is_collapsed_but_case_is_kept(self):
        from llm_eval.experiments.entity_recognition.workload import score
        sample = task('Mara  Quill\nlives in Lisbon.', [('Mara Quill', 'person'), ('Lisbon', 'location')])
        result = score(reply((' Mara Quill ', 'person'), ('LISBON', 'location')), sample)
        self.assertEqual((result['true_positives'], result['false_positives'], result['unsupported_mentions']),
                         (1, 1, 1))

    def test_a_text_without_entities_is_exact_only_with_an_empty_list(self):
        from llm_eval.experiments.entity_recognition.workload import score
        sample = task('The meeting moved to Tuesday.', [])
        self.assertTrue(score('{"entities": []}', sample)['exact_match'])
        wrong = score(reply(('Tuesday', 'person')), sample)
        self.assertEqual((wrong['exact_match'], wrong['false_positives']), (False, 1))
        self.assertFalse(score(None, sample)['exact_match'])

    def test_gold_mentions_and_fixture_responses_never_enter_messages(self):
        from llm_eval.experiments.entity_recognition.workload import messages
        sample = task('Mara Quill lives in Lisbon.', [('Mara Quill', 'person')])
        before = messages(sample, {})
        changed = deepcopy(sample)
        changed['gold'] = [('Lisbon', 'location')]
        changed['fixture_response'] = 'DO NOT COPY THIS ANSWER'
        self.assertEqual(messages(changed, {}), before)
        self.assertEqual(before[1]['content'], 'Text:\n\nMara Quill lives in Lisbon.')
        self.assertIn('- location: A place', before[0]['content'])

    def test_suite_validates_types_mentions_and_file_bytes(self):
        from llm_eval.experiments.entity_recognition.workload import load_suite
        row = {'id': 't1', 'category': 'basic', 'text': 'Ana flew to Oslo and back to Oslo.',
               'entities': [{'text': 'Ana', 'type': 'person'}, {'text': 'Oslo', 'type': 'location'},
                            {'text': 'Oslo', 'type': 'location'}]}
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            suite = load_suite(self.write_suite(base, [row]))
            self.assertEqual((len(suite['tasks']), suite['types']), (1, ['person', 'location']))
            self.assertEqual(len(suite['tasks'][0]['gold']), 3)
            oslo = {'text': 'Oslo', 'type': 'location'}
            changes = {
                'undeclared type': ([dict(row, entities=[{'text': 'Ana', 'type': 'company'}])], TYPES),
                'not in the text': ([dict(row, entities=[{'text': 'Bergen', 'type': 'location'}])], TYPES),
                'listed too often': ([dict(row, entities=[oslo, oslo, oslo])], TYPES),
                'duplicate text': ([row, row], TYPES),
                'duplicate type': ([row], TYPES + TYPES[:1]),
                'bad type id': ([row], [{'id': 'Person', 'description': 'x'}]),
                'bad category': ([dict(row, category='Basic')], TYPES),
                'extra field': ([dict(row, source='x')], TYPES),
                'mention keys': ([dict(row, entities=[{'text': 'Ana', 'type': 'person', 'start': 0}])], TYPES),
            }
            for change, (rows, types) in changes.items():
                with self.subTest(change=change), self.assertRaises(ValueError):
                    load_suite(self.write_suite(base, rows, types))
            path = self.write_suite(base, [row])
            (base / 'texts.jsonl').write_bytes((json.dumps(row) + '\n').replace('Ana', 'Eva').encode())
            with self.assertRaisesRegex(ValueError, 'SHA256'):
                load_suite(path)
            suite = read_json(path)
            suite['texts']['file'] = '../texts.jsonl'
            write_json(path, suite)
            with self.assertRaises(ValueError):
                load_suite(path)

    def test_bundled_suite_matches_its_design(self):
        from collections import Counter
        from llm_eval.experiments.entity_recognition.workload import load_suite
        suite = load_suite(SUITE)
        self.assertEqual((len(suite['tasks']), suite['license']), (24, 'CC0-1.0'))
        self.assertEqual(suite['types'], ['person', 'organization', 'location', 'product'])
        self.assertEqual(set(Counter(task['category'] for task in suite['tasks']).values()), {4})
        self.assertEqual(sum(len(task['gold']) for task in suite['tasks']), 65)
        self.assertNotIn(b'\r\n', (SUITE.parent / 'original-v1/texts.jsonl').read_bytes())


class MetricTests(unittest.TestCase):
    def row(self, name, gold, text, *, status='ok', repetition=0, category='basic'):
        from llm_eval.experiments.entity_recognition.workload import score
        source = ' '.join(value for value, _ in gold) or 'No names here.'
        return {'task_id': name, 'category': category, 'status': status, 'warmup': False,
                'repetition': repetition, 'elapsed_s': 2, 'synthetic': False,
                **score(text, dict(task(source, gold), id=name))}

    def test_failures_keep_their_gold_mentions_as_false_negatives(self):
        from llm_eval.experiments.entity_recognition.metrics import ner_metrics
        both = [('Ana', 'person'), ('Oslo', 'location')]
        late = self.row('e', both, reply(*both))
        late['status'] = 'invalid'  # as when the runner finds the reply over the output cap
        rows = [self.row('a', both, reply(*both)),
                self.row('b', both, reply(('Ana', 'person'), ('Oslo', 'person'))),
                self.row('b', both, reply(*both), repetition=1),
                self.row('c', both, None, status='error'),
                self.row('d', both, 'not JSON'),
                late,
                self.row('f', [], '{"entities": []}', category='no-entity'),
                {**self.row('a', both, reply(*both)), 'warmup': True}]
        result = ner_metrics(rows)
        self.assertEqual((result['texts'], result['measured_requests'], result['gold_mentions']), (6, 7, 10))
        self.assertEqual((result['true_positives'], result['false_positives'], result['false_negatives']), (3, 1, 7))
        self.assertAlmostEqual(result['precision'], 3 / 4)
        self.assertAlmostEqual(result['recall'], 3 / 10)
        self.assertAlmostEqual(result['micro_f1'], 6 / 14)
        self.assertEqual(result['by_type']['person'], {'support': 5, 'predicted': 3, 'precision': 2 / 3,
                                                       'recall': 2 / 5, 'f1': 4 / 8})
        self.assertAlmostEqual(result['macro_f1'], (4 / 8 + 2 / 6) / 2)
        self.assertAlmostEqual(result['text_only_f1'], 8 / 14)
        self.assertEqual((result['exact_texts'], result['invalid_replies'], result['errors']), (2, 2, 1))
        self.assertEqual(result['by_category']['no-entity'], {'texts': 1, 'exact': 1})
        self.assertEqual(result['timing_all_measured_repetitions']['elapsed_s']['requests'], 4)

    def test_types_named_like_private_fields_survive_the_report_filter(self):
        from llm_eval.experiments.entity_recognition.metrics import ner_metrics
        from llm_eval.experiments.entity_recognition.workload import score
        from llm_eval.reporting.experiment import sanitize
        names = ['person', 'host', 'username']
        sample = dict(task('Ana logs in on db1 as ana77', [('Ana', 'person'), ('db1', 'host'), ('ana77', 'username')]), types=names,
                      entity_types=[{'id': name, 'description': name} for name in names])
        row = {'task_id': 'a', 'category': 'basic', 'status': 'ok', 'repetition': 0, **score(reply(('Ana', 'person')), sample)}
        result = ner_metrics([sanitize(row, set())])
        self.assertEqual({name: values['support'] for name, values in result['by_type'].items()}, dict.fromkeys(names, 1))
        self.assertAlmostEqual(result['macro_f1'], 1 / 3)

    def test_missing_planned_texts_and_the_report_table(self):
        from llm_eval.experiments.entity_recognition.metrics import ner_report, report_supplement
        from llm_eval.experiments.entity_recognition.workload import score
        both = [('Ana', 'person'), ('Oslo', 'location')]
        planned = [{'task_id': name, 'category': 'basic', **score(None, dict(task('Ana Oslo', both), id=name))}
                   for name in ('a', 'b')]
        records = [{'job_id': 'j', 'attempt_id': 'new', 'record_type': 'request', 'latest_attempt': True,
                    'data': self.row('a', both, reply(*both))},
                   {'job_id': 'j', 'attempt_id': 'new', 'record_type': 'metadata', 'latest_attempt': True,
                    'source_file': 'metadata.json', 'data': {'planned_tasks': planned, 'synthetic': False}},
                   {'job_id': 'j', 'attempt_id': 'old', 'record_type': 'request', 'latest_attempt': False,
                    'data': self.row('b', both, reply(*both))}]
        report = ner_report(records)[0]
        self.assertEqual((report['texts'], report['missing_texts'], report['recall']), (2, 1, 0.5))
        _, markdown = report_supplement(records)
        self.assertIn('| j | - | 2 | 0.6667 | 1 | 0.5 | 0.6667 | 0.6667 | 1/2 | 0 / 0 | 0 (0) / 0 / 1 |', markdown)
        self.assertIn('(entity-recognition-summary.json)', markdown)
        self.assertEqual(report_supplement([]), (None, ''))

    def cut_malformed_and_whole(self):
        both = [('Ana', 'person'), ('Oslo', 'location')]
        whole = reply(*both)
        return [{**self.row('cut', both, whole[:20]), 'finish_reason': 'length'},
                {**self.row('malformed', both, 'Ana, Oslo'), 'finish_reason': 'stop'},
                {**self.row('whole-at-cap', both, whole), 'finish_reason': 'length'},
                {**self.row('whole-at-cap', both, whole[:20], repetition=1), 'finish_reason': 'length'}]

    def test_invalid_replies_cut_for_length_are_counted_apart(self):
        from llm_eval.experiments.entity_recognition.metrics import ner_metrics
        result = ner_metrics(self.cut_malformed_and_whole())
        self.assertEqual((result['invalid_replies'], result.get('truncated_replies')), (2, 1))
        self.assertEqual((result['texts'], result['exact_texts'], result['false_negatives']), (3, 1, 4))

    def test_report_table_shows_how_many_invalid_replies_were_cut_for_length(self):
        from llm_eval.experiments.entity_recognition.metrics import report_supplement
        records = [{'job_id': 'j', 'attempt_id': 'a', 'record_type': 'request', 'latest_attempt': True, 'data': row}
                   for row in self.cut_malformed_and_whole()]
        markdown = report_supplement(records)[1]
        self.assertIn('| Invalid (truncated) / error / missing |', markdown)
        self.assertIn('| 2 (1) / 0 / 0 |', markdown)
        self.assertIn('cut for length (finish reason `length`), as when a reply reaches the output cap', markdown)


class CampaignTests(unittest.TestCase):
    def job(self):
        from llm_eval.orchestration.planner import compile_campaign
        return compile_campaign(ROOT / 'campaigns/entity-recognition-smoke.json', ROOT)['jobs'][0]

    def test_invalid_fixture_response_fails_the_attempt_without_losing_denominators(self):
        from llm_eval.experiments.entity_recognition import execute
        from llm_eval.experiments.entity_recognition.metrics import ner_metrics
        with tempfile.TemporaryDirectory() as directory:
            with patch('llm_eval.experiments.entity_recognition.fixture_response', return_value='not JSON'):
                result = execute(self.job(), Path(directory), ROOT)
            rows = [json.loads(line) for line in (Path(directory) / 'requests.jsonl').read_text().splitlines()]
            self.assertEqual(result['status'], 'failed')
            summary = ner_metrics(rows)
            self.assertEqual((summary['micro_f1'], summary['false_negatives'], summary['invalid_replies']), (0, 65, 24))

    def test_request_errors_score_no_mention(self):
        from llm_eval.experiments.entity_recognition import execute
        from llm_eval.experiments.entity_recognition.metrics import ner_metrics
        with tempfile.TemporaryDirectory() as directory:
            with patch('llm_eval.experiments.entity_recognition.fixture_response', side_effect=TimeoutError('x')):
                result = execute(self.job(), Path(directory), ROOT)
            rows = [json.loads(line) for line in (Path(directory) / 'requests.jsonl').read_text().splitlines()]
            self.assertEqual(result['status'], 'failed')
            summary = ner_metrics(rows)
            self.assertEqual((summary['errors'], summary['exact_texts'], summary['precision']), (24, 0, None))

    def test_fixture_campaign_exports_scores_without_invented_performance(self):
        from llm_eval.experiments.entity_recognition import execute
        from llm_eval.orchestration.planner import compile_campaign
        from llm_eval.orchestration.scheduler import initialize
        from llm_eval.reporting.experiment import build_report
        from llm_eval.reporting.publish import validate_bundle
        plan = compile_campaign(ROOT / 'campaigns/entity-recognition-smoke.json', ROOT)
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
                self.assertTrue(all('output' not in row and len(row['text_sha256']) == 64 for row in rows))
                state['jobs'][job['job_id']] = {'status': 'succeeded', 'attempts': [
                    {'attempt_id': 'attempt-fixture', 'output': relative, 'status': 'succeeded'}]}
            write_json(campaign / 'campaign.json', state)
            for experiment in plan['experiments']:
                report = build_report(campaign / 'experiments' / experiment['experiment_run_id'])
                spec, manifest, _ = validate_bundle(report)
                destination = report / 'bundle' / spec['report_path']
                summary = read_json(destination / 'entity-recognition-summary.json')[0]
                self.assertEqual((summary['texts'], summary['gold_mentions'], summary['true_positives']), (24, 65, 61))
                self.assertEqual((summary['false_positives'], summary['false_negatives']), (4, 4))
                self.assertAlmostEqual(summary['micro_f1'], 122 / 130)
                self.assertAlmostEqual(summary['text_only_f1'], 126 / 130)
                self.assertEqual((summary['exact_texts'], summary['unsupported_mentions'],
                                  summary['unknown_type_mentions']), (19, 1, 1))
                self.assertEqual(summary['by_type']['location']['support'], 21)
                for key in ('benchmark', 'texts', 'micro_f1', 'exact_text_share'):      # what the top five reads (rankings.measure)
                    self.assertIn(key, summary)
                suite = read_json(SUITE)
                self.assertEqual(summary['suite'], {key: suite[key] for key in ('id', 'origin', 'license')})
                self.assertIn('Test set `original-v1`, license CC0-1.0: Original texts', (destination / 'README.md').read_text())
                self.assertEqual(summary['timing_all_measured_repetitions']['elapsed_s']['requests'], 0)
                self.assertTrue(manifest['synthetic'])
                raw = gzip.decompress((destination / 'raw/measurements.jsonl.gz').read_bytes()).decode()
                for text in ('Mara Quill', 'Fenwick Robotics', '"entities"'):
                    self.assertNotIn(text, raw)
                self.assertIn('entity-recognition-summary.json', (destination / 'README.md').read_text())
                first = manifest['report_fingerprint']
                build_report(campaign / 'experiments' / experiment['experiment_run_id'])
                self.assertEqual(validate_bundle(report)[1]['report_fingerprint'], first)

    def test_results_index_and_quickstart_know_the_experiment(self):
        from llm_eval.orchestration.quickstart import PRESETS
        from llm_eval.reporting import recommend, task_scores
        self.assertEqual(PRESETS['entity-recognition'], 'campaigns/entity-recognition-smoke.json')
        self.assertEqual(recommend.EXPERIMENTS['entity-recognition'][0], 'Entity recognition')
        line = task_scores.describe('entity-recognition', {'micro_f1': 0.5, 'texts': 24, 'precision': 0.75,
                                                           'recall': 0.375, 'invalid_replies': 2})
        self.assertEqual(line, 'micro-F1 50.00% on 24 texts, precision 75.00%, recall 37.50%, 2 invalid')
        workflow = (ROOT / '.github/workflows/experiment-smoke.yml').read_text(encoding='utf-8')
        self.assertIn('          - entity-recognition\n', workflow)


BIO = '''-DOCSTART- O

Ana B-PER
Lee I-PER
visited O
Oslo B-LOC
. O

Lee I-PER
and O
Ana I-PER
met O
'''


class PrepareTests(unittest.TestCase):
    def test_bio_tags_become_spans_also_in_iob1(self):
        from llm_eval.experiments.entity_recognition.prepare import spans
        self.assertEqual(spans(['B-PER', 'I-PER', 'O', 'I-LOC', 'I-LOC', 'B-LOC', 'I-PER']),
                         [(0, 2, 'PER'), (3, 5, 'LOC'), (5, 6, 'LOC'), (6, 7, 'PER')])
        for tags in (['X-PER'], ['B-'], ['PER']):
            with self.subTest(tags=tags), self.assertRaises(ValueError):
                spans(tags)

    def test_bio_files_and_tag_first_files_read_the_same(self):
        from llm_eval.experiments.entity_recognition.prepare import read_bio, sentence
        sentences = read_bio(BIO.splitlines())
        self.assertEqual(len(sentences), 2)
        self.assertEqual(sentence(*sentences[0]), ('Ana Lee visited Oslo .', [('Ana Lee', 'PER'), ('Oslo', 'LOC')]))
        self.assertEqual(sentence(*sentences[1]), ('Lee and Ana met', [('Lee', 'PER'), ('Ana', 'PER')]))
        flipped = [' '.join(reversed(line.split())) for line in BIO.splitlines()]
        self.assertEqual(read_bio(flipped, tag_first=True), sentences)
        self.assertEqual(read_bio(['Ana\u00a0Lee\tB-PER\n']), [(['Ana\u00a0Lee'], ['B-PER'])])      # one token, not a token and a lost word
        self.assertEqual(read_bio(['B-PER\tana lee', 'O  spoke'], tag_first=True), [(['ana lee', 'spoke'], ['B-PER', 'O'])])

    def test_finer_ord_rows_are_grouped_by_document_and_sentence(self):
        from llm_eval.experiments.entity_recognition.prepare import build, read_finer_ord
        rows = [{'gold_label': '5', 'gold_token': 'Acme', 'doc_idx': '0', 'sent_idx': '0'},
                {'gold_label': '6', 'gold_token': 'Corp', 'doc_idx': '0', 'sent_idx': '0'},
                {'gold_label': '0', 'gold_token': 'rose', 'doc_idx': '0', 'sent_idx': '0'},
                {'gold_label': '1', 'gold_token': 'Ana', 'doc_idx': '0', 'sent_idx': '1'},
                {'gold_label': '0', 'gold_token': 'spoke', 'doc_idx': '0', 'sent_idx': '1'}]
        sentences = read_finer_ord(rows)
        self.assertEqual([key for key, _, _ in sentences], ['0-0', '0-1'])
        texts, types, skipped = build(sentences, 'finer-ord', {})
        self.assertEqual(texts[0]['entities'], [{'text': 'Acme Corp', 'type': 'org'}])
        self.assertEqual([item['id'] for item in types], ['org', 'per'])
        self.assertEqual(skipped, {})
        with self.assertRaisesRegex(ValueError, 'Unknown FiNER-ORD label'):
            read_finer_ord([dict(rows[0], gold_label='9')])

    def test_command_writes_a_loadable_suite_and_prints_counts_only(self):
        from llm_eval.experiments.entity_recognition.prepare import main
        from llm_eval.experiments.entity_recognition.workload import load_suite
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            (base / 'source').mkdir()
            (base / 'source/test.txt').write_text(BIO, encoding='utf-8')
            names = {'PER': {'id': 'person', 'description': 'A person'},
                     'LOC': {'id': 'location', 'description': 'A place'}, 'Loc': {'id': 'place', 'description': 'A place'}}
            (base / 'types.json').write_text(json.dumps(names), encoding='utf-8')
            printed = io.StringIO()
            with redirect_stdout(printed):
                self.assertEqual(main(['--bio', str(base / 'source/test.txt'), '--types', str(base / 'types.json'),
                                       '--output', str(base / 'suite'), '--id', 'tiny-test', '--origin', 'Test copy',
                                       '--license', 'MIT']), 0)
            summary = json.loads(printed.getvalue())
            self.assertEqual((summary['texts'], summary['mentions'], summary['types']), (2, 4, ['location', 'person']))
            self.assertEqual(summary['types_not_in_the_source'], ['Loc'])
            self.assertNotIn('Ana', printed.getvalue())
            suite = load_suite(base / 'suite/tiny-test.json')
            self.assertEqual([task['id'] for task in suite['tasks']], ['tiny-test-1', 'tiny-test-2'])
            with redirect_stdout(io.StringIO()):
                self.assertEqual(main(['--bio', str(base / 'source/test.txt'), '--output', str(base / 'suite'), '--id', 'tiny-sample',
                                       '--origin', 'Test copy.', '--license', 'MIT', '--sample', '1']), 0)
            suite = load_suite(base / 'suite/tiny-sample.json')
            self.assertEqual((len(suite['tasks']), suite['types']), (1, ['loc', 'per']))      # the types of the whole source
            self.assertEqual(suite['origin'], 'Test copy. A sample of 1 of 2 texts, seed 1.')

    def test_unknown_tags_stop_the_helper_and_skips_are_counted_by_reason(self):
        from llm_eval.experiments.entity_recognition.prepare import build
        from llm_eval.experiments.entity_recognition.workload import MAX_MENTIONS, MAX_TEXT_CHARS
        with self.assertRaisesRegex(ValueError, "Unknown tag 'S-PER'"):
            build([('t-1', ['Ana', 'spoke'], ['S-PER', 'O'])], 'tiny', {})
        sentences = [('t-1', ['Ana', 'spoke'], ['B-PER', 'O']), ('-t-2', ['Lee'], ['B-PER']),
                     ('t-3', ['x' * MAX_TEXT_CHARS, 'y'], ['O', 'O']),
                     ('t-4', ['A'] * (MAX_MENTIONS + 1), ['B-PER'] * (MAX_MENTIONS + 1)), ('t-5', [''], ['O'])]
        rows, _, skipped = build(sentences, 'tiny', {})
        self.assertEqual([row['id'] for row in rows], ['t-1'])
        self.assertEqual(skipped, {'invalid_text_id': 1, 'text_too_long': 1, 'invalid_mentions': 1, 'empty_text': 1})


class ExampleTests(unittest.TestCase):
    def test_bundled_cases_pin_inputs_and_all_os_examples_plan(self):
        from llm_eval.orchestration.planner import compile_campaign
        from llm_eval.reporting.index import origins
        plan = compile_campaign(ROOT / 'campaigns/entity-recognition-smoke.json', ROOT)
        self.assertEqual(len(plan['jobs']), 1)
        pinned = [p for p in plan['jobs'][0]['input_files'] if p['path'].endswith('.jsonl')]
        self.assertEqual(len(pinned), 1)
        self.assertEqual(pinned[0]['sha256'], sha256_file(pinned[0]['path']))
        known = origins(ROOT)
        for platform in ('raider-windows', 'raider-wsl', 'raider-ubuntu'):
            with self.subTest(platform=platform):
                compiled = compile_campaign(ROOT / f'configs/examples/entity-recognition/{platform}/campaign.json',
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
