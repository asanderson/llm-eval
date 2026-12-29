"""The blind sample of summaries and the proxy calibration report. Every summary, model name, review and figure here is
made up for the test: no model ran and no review was done."""
import contextlib
import gzip
import hashlib
import io
import json
from pathlib import Path
import re
import tempfile
import unittest

from llm_eval import proxy_calibration
from llm_eval.common import digest, read_json, sha256_file, write_json
from llm_eval.experiments.summarization import calibrate
from llm_eval.experiments.summarization.metrics import score
from llm_eval.experiments.summarization.workload import load_suite

ROOT = Path(__file__).resolve().parents[1]
GEMMA, MUSE = 'gemma-test-9b', 'muse-test-30b'
TOKEN_A, TOKEN_B = '0123456789abcdef0123456789abcdef', 'fedcba9876543210fedcba9876543210'


def bullets(*pairs):
    return json.dumps({'bullets': [{'text': text, 'source_ids': list(ids)} for text, ids in pairs]}, ensure_ascii=False)


# Summaries of the meeting task. NEGATED reverses the assignment and still passes the proxy, as the phrase check allows.
GOOD = bullets(('Mina will send the revised plan by Friday.', ['s1']), ('The release was delayed; no customer data was lost.', ['s2']))
NEGATED = bullets(('Mina will not send the revised plan by Friday.', ['s1']), ('The release was delayed; no customer data was lost.', ['s2']))
MISSING = bullets(('The release was delayed.', ['s2']))
UNCITED = bullets(('Mina will send the revised plan by Friday.', []), ('No customer data was lost.', ['s2']))
# Summaries of the incident task.
GOOD_I = bullets(('The outage began at 09:00 on Tuesday.', ['i1']), ('Omar restored service at 11:30; the cause was an expired certificate.', ['i2']))
UNKNOWN_I = bullets(('The outage began at 09:00 on Tuesday.', ['i9']), ('Omar restored service at 11:30; the cause was an expired certificate.', ['i2']))
MISSING_I = bullets(('Omar restored service at 11:30.', ['i2']))
# What each made-up model answered, by task and repetition, and how reviewer A judges it. `critical`: a fail with a critical error.
ANSWERS = {(GEMMA, 'meeting', 0): (GOOD, 'pass'), (GEMMA, 'meeting', 1): (MISSING, 'fail'),
           (GEMMA, 'incident', 0): (GOOD_I, 'pass'), (GEMMA, 'incident', 1): (UNKNOWN_I, 'pass'),
           (MUSE, 'meeting', 0): (NEGATED, 'critical'), (MUSE, 'meeting', 1): (UNCITED, 'fail'),
           (MUSE, 'incident', 0): (GOOD_I, 'pass'), (MUSE, 'incident', 1): (MISSING_I, 'fail')}
PROXY_PASSES = {GOOD, NEGATED, GOOD_I}


class Tokens:
    """A stand-in for `secrets`: item ids that count up and a fixed order seed, so that a test knows the packet."""

    def __init__(self, order_seed=20261229):
        self.count, self.order_seed = 0, order_seed

    def token_hex(self, size):
        self.count += 1
        return f'{self.count:0{2 * size}x}'

    def randbits(self, bits):
        return self.order_seed


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        sources = {'meeting': [{'id': 's1', 'text': 'Mina will send the revised plan by Friday.', 'start_ms': 0, 'end_ms': 3000},
                               {'id': 's2', 'text': 'The release was delayed. No customer data was lost.', 'start_ms': 3000, 'end_ms': 6000}],
                   'incident': [{'id': 'i1', 'text': 'The outage began at 09:00 on Tuesday.'},
                                {'id': 'i2', 'text': 'Omar restored service at 11:30. The cause was an expired certificate.'}]}
        facts = {'meeting': [{'id': 'owner', 'alternatives': ['Mina']}, {'id': 'deadline', 'alternatives': ['by Friday', 'before Saturday']},
                             {'id': 'impact', 'alternatives': ['no customer data was lost']}],
                 'incident': [{'id': 'start', 'alternatives': ['at 09:00']}, {'id': 'owner', 'alternatives': ['Omar']},
                              {'id': 'cause', 'alternatives': ['expired certificate']}]}
        tasks = []
        for name, segments in sources.items():
            write_json(self.root / f'{name}.json', {'segments': segments})
            tasks.append({'id': name, 'category': name, 'source': {'path': f'{name}.json', 'sha256': sha256_file(self.root / f'{name}.json')},
                          'reference_summary': ' '.join(segment['text'] for segment in segments), 'key_facts': facts[name], 'word_budget': 40})
        self.suite = self.root / 'suite.json'
        write_json(self.suite, {'schema_version': 1, 'id': 'original-test', 'license': 'CC0-1.0', 'provenance': 'Original test material',
                                'tasks': tasks})
        self.tasks = {task['id']: task for task in load_suite(self.suite)['tasks']}
        self.files = [self.attempt(GEMMA, 'attempt-a', job='job-gemma-0001'), self.attempt(MUSE, 'attempt-b')]

    def row(self, task, text, repetition=0, warmup=False, status=None, output=True):
        """A request row as the runner writes it: the scores of the reply, its hash and, when outputs are saved, its text."""
        scored = score(text, self.tasks[task])
        value = {'task_id': task, 'category': task, 'benchmark': 'original-test', 'synthetic': False, 'warmup': warmup, 'repetition': repetition,
                 'suite_sha256': sha256_file(self.suite), **scored, 'status': status or scored.get('status', 'ok'),
                 'output_sha256': digest(text.encode('utf-8'))}
        if output:
            value['output'] = text
        return value

    def write(self, path, rows):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(''.join(json.dumps(row, ensure_ascii=False) + '\n' for row in rows), encoding='utf-8', newline='\n')
        return path

    def attempt(self, model, folder, job=None, rows=None):
        """An attempt directory with requests.jsonl and metadata.json, and job.json when the job is named."""
        directory = self.root / 'attempts' / folder
        if rows is None:
            rows = [self.row(task, text, repetition) for (name, task, repetition), (text, _) in ANSWERS.items() if name == model]
        self.write(directory / 'requests.jsonl', rows)
        write_json(directory / 'metadata.json', {'experiment_id': 'summarization', 'identity': {'harness': 'ollama', 'model': model}})
        if job:
            write_json(directory / 'job.json', {'job_id': job, 'experiment_id': 'summarization'})
        return directory / 'requests.jsonl'

    def sample(self, name='sample', **settings):
        output = self.root / name
        key = calibrate.sample(self.files, self.suite, output, **{'seed': 7, 'size': 30, 'generator': Tokens(), **settings})
        return output, key

    def review(self, key, verdicts, token=TOKEN_A, **changes):
        """A review of the packet of `key`. `verdicts` maps (model, task, repetition) to pass, fail (a key point is omitted) or
        critical (one claim reverses a fact); an output without an entry is not reviewed."""
        items = []
        for item in key['items']:
            kind = verdicts.get((item['model'], item['task_id'], item['repetition']))
            if kind is None:
                continue
            unsupported = 1 if kind == 'critical' else 0
            items.append({'item_id': item['item_id'], 'supported_claims': item['proxy']['claims'] - unsupported, 'unsupported_claims': unsupported,
                          'omissions': 1 if kind == 'fail' else 0, 'critical_errors': unsupported, 'corrections_needed': kind != 'pass',
                          'verdict': 'pass' if kind == 'pass' else 'fail'})
        return {'schema_version': 1, 'kind': 'summarization-review', 'reviewer': {'kind': 'human', 'reviewer_token': token, 'blind': True},
                'rubric_version': calibrate.RUBRIC_VERSION, 'packet_sha256': key['packet_sha256'], 'items': items, **changes}

    def loaded(self, key, review, name='review.json'):
        write_json(self.root / name, review)
        return calibrate.load_review(self.root / name, key)

    def run_main(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = calibrate.main([str(value) for value in argv])
        return code, out.getvalue(), err.getvalue()


class CandidateTests(Base):
    def test_the_made_up_answers_have_the_proxy_outcomes_that_the_tests_assume(self):
        for (model, task, repetition), (text, _) in ANSWERS.items():
            with self.subTest(model=model, task=task, repetition=repetition):
                scored = score(text, self.tasks[task])
                self.assertEqual((scored['summary_format_valid'], scored['quality_pass']), (True, text in PROXY_PASSES))
        self.assertEqual([score(text, self.tasks['meeting'])['claims'] for text in (GOOD, NEGATED, MISSING, UNCITED)], [2, 2, 1, 2])

    def test_a_requests_file_without_output_text_is_refused(self):
        bare = self.attempt(GEMMA, 'attempt-bare', rows=[self.row('meeting', GOOD, output=False), self.row('meeting', MISSING, 1, output=False)])
        with self.assertRaisesRegex(ValueError, r'^requests\.jsonl holds no output text of a measured request that succeeded: rerun the case with '
                                                r'save_outputs: true \(published bundles hold no text\)$'):
            calibrate.candidates([bare], self.suite)
        only_failed = self.attempt(GEMMA, 'attempt-failed', rows=[self.row('meeting', 'not JSON'), self.row('meeting', GOOD, warmup=True)])
        with self.assertRaisesRegex(ValueError, 'save_outputs: true'):      # a text that is no candidate does not count
            calibrate.candidates([only_failed], self.suite)
        code, out, err = self.run_main('sample', '--requests', bare, '--suite', self.suite, '--output', self.root / 'refused', '--seed', 7)
        self.assertEqual((code, out), (2, ''))
        self.assertIn('Cannot sample: requests.jsonl holds no output text', err)
        self.assertFalse((self.root / 'refused').exists())

    def test_warmups_failed_and_invalid_rows_and_repeated_outputs_are_no_candidates(self):
        rows = [self.row('meeting', GOOD, warmup=True),                    # a warmup
                self.row('meeting', GOOD, 0),                              # a candidate
                self.row('meeting', GOOD, 1), self.row('meeting', GOOD, 2),      # the same output again: counted once
                self.row('meeting', 'not JSON', 3),                        # an invalid reply
                self.row('meeting', GOOD, 4, status='error', output=False),      # a request in error
                self.row('meeting', MISSING, 5),                           # a candidate: another output of the same task
                self.row('meeting', UNCITED, 6, output=False),             # a successful request without saved text
                self.row('incident', GOOD_I, 0, status='invalid'),         # a valid summary whose request broke a token budget
                self.row('incident', '{"bullets": []}', 1, status='ok'),   # no valid summary, whatever the row says
                {**self.row('incident', GOOD_I, 2), 'synthetic': True}]    # a fixture reply: no output of a model
        path = self.attempt(GEMMA, 'attempt-mixed', job='job-mixed-0002', rows=rows)
        found, skipped, suite = calibrate.candidates([path], self.suite)
        self.assertEqual(dict(skipped), {'warmup': 1, 'duplicate_output': 2, 'not_ok': 3, 'no_output_text': 1, 'invalid_summary': 1,
                                         'synthetic': 1})
        self.assertEqual(sorted((c['task_id'], c['repetition'], c['outcome'], c['proxy']['quality_pass']) for c in found.values()),
                         [('meeting', 0, 'pass', True), ('meeting', 5, 'fail', False)])
        self.assertEqual({(c['model'], c['job_id'], c['attempt_id']) for c in found.values()}, {(GEMMA, 'job-mixed-0002', 'attempt-mixed')})
        self.assertEqual(suite['id'], 'original-test')
        candidate = next(c for c in found.values() if c['outcome'] == 'pass')
        self.assertEqual((candidate['output_sha256'], candidate['bullets']), (digest(GOOD.encode('utf-8')), json.loads(GOOD)['bullets']))
        self.assertEqual(set(candidate['proxy']), set(calibrate.PROXY_FIELDS))
        # The same output of another model is another candidate.
        other = self.attempt(MUSE, 'attempt-other', rows=[self.row('meeting', GOOD, 0)])
        self.assertEqual(len(calibrate.candidates([path, other], self.suite)[0]), 3)

    def test_the_model_of_a_row_comes_from_the_metadata_beside_it_or_from_the_operator(self):
        found = calibrate.candidates(self.files, self.suite)[0]
        self.assertEqual(len(found), 8)
        self.assertEqual({(c['model'], c['job_id'], c['attempt_id']) for c in found.values()},
                         {(GEMMA, 'job-gemma-0001', 'attempt-a'), (MUSE, None, None)})      # no job.json: job and attempt stay unknown
        self.assertEqual([record['model'] for record in calibrate.read_requests(self.files[0])], [GEMMA] * 4)
        named = calibrate.candidates(self.files, self.suite, {self.files[0].resolve(): 'renamed-test-1b'})[0]      # the operator's name wins
        self.assertEqual({c['model'] for c in named.values()}, {'renamed-test-1b', MUSE})
        lone = self.write(self.root / 'lone' / 'rows.jsonl', [self.row('meeting', GOOD)])      # no metadata beside the file
        with self.assertRaisesRegex(ValueError, r'^rows\.jsonl: the model of its rows is not known; name it with --model NAME=FILE$'):
            calibrate.candidates([lone], self.suite)
        self.assertEqual({c['model'] for c in calibrate.candidates([lone], self.suite, {lone.resolve(): GEMMA})[0].values()}, {GEMMA})

    def test_raw_report_records_plain_or_gzip_name_the_model_in_their_metadata_record(self):
        text = bullets(('Mina will send the revised plan by Friday.\u2028Next line.', ['s1']), ('No customer data was lost.', ['s2']))
        head = {'job_id': 'job-export-0003', 'attempt_id': 'attempt-x', 'latest_attempt': True}
        records = [{**head, 'record_type': 'metadata', 'source_file': 'job.json', 'data': {'job_id': 'job-export-0003', 'parameters': {'identity': {'model': MUSE}}}},
                   {**head, 'record_type': 'request', 'source_file': 'requests.jsonl', 'data': self.row('meeting', text)},
                   {**head, 'record_type': 'request', 'source_file': 'requests.jsonl', 'data': self.row('meeting', MISSING, 1)},
                   {**head, 'latest_attempt': False, 'attempt_id': 'attempt-w', 'record_type': 'request', 'source_file': 'requests.jsonl',
                    'data': self.row('meeting', UNCITED)},      # a superseded attempt
                   {**head, 'record_type': 'telemetry', 'source_file': 'telemetry.json', 'data': {'gpus': []}}]
        lines = ''.join(json.dumps(record, ensure_ascii=False) + '\n' for record in records).encode('utf-8')
        self.assertIn('\u2028'.encode('utf-8'), lines)      # the separator stands raw in a line, as a saved reply can hold it
        plain, packed = self.root / 'export' / 'measurements.jsonl', self.root / 'export' / 'measurements.jsonl.gz'
        plain.parent.mkdir()
        plain.write_bytes(lines)
        packed.write_bytes(gzip.compress(lines))
        for path in (plain, packed):
            with self.subTest(path=path.name):
                found = calibrate.candidates([path], self.suite)[0]
                self.assertEqual(sorted((c['model'], c['job_id'], c['attempt_id'], c['repetition']) for c in found.values()),
                                 [(MUSE, 'job-export-0003', 'attempt-x', 0), (MUSE, 'job-export-0003', 'attempt-x', 1)])
                self.assertIn('Mina will send the revised plan by Friday.\u2028Next line.', [c['bullets'][0]['text'] for c in found.values()])
        broken = self.root / 'export' / 'broken.jsonl'
        broken.write_bytes(lines + b'{not json}\n')
        with self.assertRaisesRegex(ValueError, r'^broken\.jsonl, line 6: not JSON$'):
            calibrate.candidates([broken], self.suite)

    def test_rows_of_another_suite_an_unknown_task_or_a_changed_output_are_refused(self):
        def refused(message, **change):
            row = {**self.row('meeting', GOOD), **change}
            path = self.attempt(GEMMA, 'attempt-odd', rows=[row])
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, '^' + re.escape(message) + '$'):
                calibrate.candidates([path], self.suite)
        refused('requests.jsonl: its rows were measured on another suite file', suite_sha256='0' * 64)
        refused('requests.jsonl: a row names a task that the suite does not hold', task_id='budget')
        refused('requests.jsonl: an output text does not match its output_sha256', output_sha256='0' * 64)


class SampleTests(Base):
    def test_the_sample_is_stratified_by_proxy_outcome_and_model(self):
        output, key = self.sample(size=4)
        self.assertEqual(sorted(path.name for path in output.iterdir()), ['key.json', 'packet.json', 'review-template.json'])
        self.assertEqual(key, read_json(output / 'key.json'))
        self.assertEqual((key['sampled_from'], key['seed'], key['size'], len(key['items']), key['skipped']), (8, 7, 4, 4, {}))
        self.assertEqual(key['sampling'], [{'outcome': outcome, 'model': model, 'candidates': 2, 'drawn': 1}
                                           for outcome in ('fail', 'pass') for model in (GEMMA, MUSE)])
        self.assertEqual(sorted((item['model'], item['proxy']['quality_pass']) for item in key['items']),
                         [(GEMMA, False), (GEMMA, True), (MUSE, False), (MUSE, True)])      # one output of each stratum
        _, every = self.sample('all')      # the default size of 30 is above the eight candidates: all of them
        self.assertEqual((len(every['items']), [row['drawn'] for row in every['sampling']]), (8, [2, 2, 2, 2]))

    def test_the_key_joins_every_item_back_to_its_request(self):
        output, key = self.sample()
        packet = read_json(output / 'packet.json')
        self.assertEqual((key['kind'], key['schema_version'], key['rubric_version'], key['suite_sha256'], key['order_seed']),
                         ('summarization-review-key', 1, calibrate.RUBRIC_VERSION, sha256_file(self.suite), 20261229))
        self.assertEqual(key['packet_sha256'], digest(packet))
        self.assertEqual([item['item_id'] for item in key['items']], [item['item_id'] for item in packet['items']])
        for entry, shown in zip(key['items'], packet['items']):
            text, _ = ANSWERS[entry['model'], entry['task_id'], entry['repetition']]
            self.assertEqual(shown['bullets'], json.loads(text)['bullets'])
            self.assertEqual(entry['output_sha256'], digest(text.encode('utf-8')))
            self.assertEqual(entry['proxy'], {field: score(text, self.tasks[entry['task_id']])[field] for field in calibrate.PROXY_FIELDS})
            self.assertEqual((entry['job_id'], entry['attempt_id']), ('job-gemma-0001', 'attempt-a') if entry['model'] == GEMMA else (None, None))
            self.assertEqual(shown['segments'], self.tasks[entry['task_id']]['_segments'])
            self.assertEqual(set(entry), set(calibrate.KEY_ITEM_KEYS))
        self.assertEqual(calibrate.load_key(output / 'key.json'), key)

    def test_the_packet_holds_nothing_that_names_a_model_a_job_or_the_proxy_outcome(self):
        output, key = self.sample()
        packet = read_json(output / 'packet.json')
        self.assertEqual((set(packet), packet['kind'], packet['schema_version'], packet['rubric_version']),
                         ({'schema_version', 'kind', 'rubric_version', 'items'}, 'summarization-review-packet', 1, calibrate.RUBRIC_VERSION))
        # No word budget: it is a condition of the proxy, and the rubric does not use it.
        self.assertEqual({tuple(sorted(item)) for item in packet['items']}, {('bullets', 'item_id', 'segments')})
        self.assertNotIn('budget', (output / 'packet.json').read_text(encoding='utf-8'))
        text = (output / 'packet.json').read_text(encoding='utf-8')
        hidden = [GEMMA, MUSE, 'gemma', 'muse', 'job-gemma-0001', 'attempt-a', 'attempt-b', 'ollama', 'proxy', 'outcome', 'model', 'task_id',
                  'repetition', 'sha256', 'seed', 'status', *calibrate.PROXY_FIELDS, *(item['output_sha256'] for item in key['items'])]
        for word in hidden:
            self.assertNotIn(word, text)
        template = read_json(output / 'review-template.json')      # the empty review file: the items of the packet and no judgment
        self.assertEqual((template['kind'], template['packet_sha256'], template['rubric_version'], template['reviewer']),
                         ('summarization-review', key['packet_sha256'], calibrate.RUBRIC_VERSION, {'kind': 'human', 'reviewer_token': '', 'blind': True}))
        self.assertEqual(template['items'], [{'item_id': item['item_id'], 'supported_claims': None, 'unsupported_claims': None, 'omissions': None,
                                              'critical_errors': None, 'corrections_needed': None, 'verdict': None} for item in packet['items']])
        with self.assertRaisesRegex(ValueError, 'reviewer_token must be 32 random hex characters'):      # an unfilled template is no review
            calibrate.load_review(output / 'review-template.json', key)

    def test_ids_and_order_come_from_the_generator_and_say_nothing_about_the_draw(self):
        first, key = self.sample('first')
        second, again = self.sample('second')
        for name in ('packet.json', 'key.json', 'review-template.json'):      # the same generator and seed: the same bytes
            self.assertEqual((first / name).read_bytes(), (second / name).read_bytes())
            self.assertNotIn(b'\r', (first / name).read_bytes())
        ids = [item['item_id'] for item in key['items']]
        self.assertEqual(sorted(ids), [f'{number:016x}' for number in range(1, 9)])
        self.assertEqual(ids, sorted(ids, key=lambda item_id: hashlib.sha256(f'20261229:{item_id}'.encode('utf-8')).hexdigest()))
        _, other = self.sample('other-order', generator=Tokens(order_seed=5))      # another order seed, the same draw
        self.assertEqual(sorted(item['output_sha256'] for item in other['items']), sorted(item['output_sha256'] for item in key['items']))
        self.assertEqual([item['item_id'] for item in other['items']],
                         sorted(ids, key=lambda item_id: hashlib.sha256(f'5:{item_id}'.encode('utf-8')).hexdigest()))
        import secrets
        _, real = self.sample('real', generator=secrets)      # the default: ids that nobody can derive from the inputs
        _, real_again = self.sample('real-again', generator=secrets)
        real_ids = {item['item_id'] for item in real['items']}
        self.assertTrue(all(re.fullmatch('[0-9a-f]{16}', item_id) for item_id in real_ids))
        self.assertFalse(real_ids & {item['item_id'] for item in real_again['items']})
        self.assertFalse(real_ids & set(ids))
        self.assertGreater(len({tuple(sorted(item['output_sha256'] for item in self.sample(f'seed-{seed}', seed=seed, size=2)[1]['items']))
                                for seed in range(12)}), 1)      # another seed draws other outputs

    def test_an_output_folder_in_the_repository_or_with_files_is_refused(self):
        from llm_eval import common
        from llm_eval.experiments.categorization import prepare
        self.assertIs(prepare.repository_root, common.repository_root)      # one rule for every helper that writes private files
        self.assertIs(calibrate.repository_root, common.repository_root)
        checkout = self.root / 'checkout'
        (checkout / 'src/llm_eval').mkdir(parents=True)
        (checkout / '.git').mkdir()
        inside = [checkout / 'review', checkout / 'configs/local/review', checkout]
        if (ROOT / '.git').exists():      # this checkout, its ignored folders included
            inside.append(ROOT / 'configs/local/summary-review-sample')
        for output in inside:
            with self.subTest(output=output.name):
                existed = output.exists()
                code, out, err = self.run_main('sample', '--requests', *self.files, '--suite', self.suite, '--output', output, '--seed', 7)
                self.assertEqual((code, out), (2, ''))
                self.assertIn('a review packet and its key stay outside the repository', err)
                self.assertEqual(output.exists(), existed)      # nothing was written
        full = self.root / 'full'
        full.mkdir()
        (full / 'notes.txt').write_text('kept', encoding='utf-8')
        for output in (full, full / 'notes.txt'):
            with self.subTest(output=output.name), self.assertRaisesRegex(ValueError, 'The output folder exists and is not empty: a drawn sample is not overwritten'):
                calibrate.sample(self.files, self.suite, output, seed=7, generator=Tokens())
        self.assertEqual(sorted(path.name for path in full.iterdir()), ['notes.txt'])
        empty = self.root / 'empty'
        empty.mkdir()
        calibrate.sample(self.files, self.suite, empty, seed=7, generator=Tokens())      # an empty folder is taken
        self.assertTrue((empty / 'packet.json').is_file())
        with self.assertRaisesRegex(ValueError, 'not overwritten'):      # and a drawn sample is never drawn over
            calibrate.sample(self.files, self.suite, empty, seed=7, generator=Tokens())

    def test_the_command_draws_with_the_operators_model_names(self):
        output = self.root / 'drawn'
        code, out, err = self.run_main('sample', '--requests', *self.files, '--model', f'renamed-test-1b={self.files[1]}', '--suite', self.suite,
                                       '--output', output, '--seed', 7, '--size', 4)
        self.assertEqual((code, err), (0, ''))
        self.assertIn('Drew 4 of 8 distinct valid outputs', out)
        self.assertIn('Give the reviewer packet.json and review-template.json. Keep key.json private.', out)
        self.assertEqual({item['model'] for item in read_json(output / 'key.json')['items']}, {GEMMA, 'renamed-test-1b'})
        for arguments, message in ((('--model', 'renamed-test-1b'), '--model takes NAME=FILE'),
                                   (('--model', f"x={self.root / 'elsewhere.jsonl'}"), '--model names a file that is not among --requests')):
            code, _, err = self.run_main('sample', '--requests', *self.files, *arguments, '--suite', self.suite, '--output', self.root / 'no', '--seed', 7)
            self.assertEqual(code, 2)
            self.assertIn(message, err)


class ReviewTests(Base):
    def setUp(self):
        super().setUp()
        self.output, self.key = self.sample()
        self.verdicts = {where: kind for where, (_, kind) in ANSWERS.items()}

    def test_a_review_of_a_part_of_the_packet_loads(self):
        review = self.loaded(self.key, self.review(self.key, self.verdicts))
        self.assertEqual((len(review['items']), review['reviewer']['reviewer_token'], review['rubric_version'], review['packet_sha256']),
                         (8, TOKEN_A, calibrate.RUBRIC_VERSION, self.key['packet_sha256']))
        negated = next(item['item_id'] for item in self.key['items'] if (item['model'], item['task_id'], item['repetition']) == (MUSE, 'meeting', 0))
        self.assertEqual(review['items'][negated], {'supported_claims': 1, 'unsupported_claims': 1, 'omissions': 0, 'critical_errors': 1,
                                                    'corrections_needed': True, 'verdict': 'fail'})
        part = self.loaded(self.key, self.review(self.key, {(GEMMA, 'meeting', 0): 'pass', (MUSE, 'incident', 1): 'fail'}))
        self.assertEqual(len(part['items']), 2)
        self.assertEqual(self.loaded(self.key, self.review(self.key, {}))['items'], {})
        judge = self.review(self.key, self.verdicts, reviewer={'kind': 'judge', 'reviewer_token': TOKEN_B, 'blind': True, 'prompt_version': 'judge-prompt-1'})
        self.assertEqual(self.loaded(self.key, judge)['reviewer']['kind'], 'judge')      # the file format takes a judge; the report does not

    def test_each_broken_rule_of_a_review_has_its_message(self):
        good = self.review(self.key, self.verdicts)
        first = good['items'][0]
        passing = next(item for item in good['items'] if item['verdict'] == 'pass')

        def items(entry, **change):
            return {**good, 'items': [{**entry, **change}]}
        reviewer = good['reviewer']
        cases = [
            ('Unknown fields: notes', {**good, 'notes': 'Looks fine to me.'}),      # no free text anywhere
            ('Unknown fields: comment', items(first, comment='The second bullet is vague.')),
            ('Missing fields: omissions', {**good, 'items': [{name: value for name, value in first.items() if name != 'omissions'}]}),
            ('Missing fields: packet_sha256', {name: value for name, value in good.items() if name != 'packet_sha256'}),
            ('Not a summarization review file v1', {**good, 'kind': 'legal-review'}),
            ('Not a summarization review file v1', {**good, 'schema_version': 2}),
            ('A review is blind and by a human or a judge', {**good, 'reviewer': {**reviewer, 'blind': False}}),
            ('A review is blind and by a human or a judge', {**good, 'reviewer': {**reviewer, 'kind': 'model'}}),
            ('reviewer_token must be 32 random hex characters from the operator registry', {**good, 'reviewer': {**reviewer, 'reviewer_token': 'Jane Example'}}),
            ('Unknown fields: name', {**good, 'reviewer': {**reviewer, 'name': 'Jane Example'}}),
            ('A judge review needs its prompt_version', {**good, 'reviewer': {**reviewer, 'kind': 'judge'}}),
            ('prompt_version must be a version string', {**good, 'reviewer': {**reviewer, 'prompt_version': 'two words'}}),
            ('Review belongs to another rubric version', {**good, 'rubric_version': 'summarization-review-0'}),
            ('Review belongs to another packet', {**good, 'packet_sha256': 'f' * 64}),
            ('Review items must be a list', {**good, 'items': {}}),
            ('Review names an item that is not in its packet', items(first, item_id='f' * 16)),
            ('Review names an item that is not in its packet', items(first, item_id=7)),
            ('Review repeats an item: ' + first['item_id'], {**good, 'items': good['items'] + [first]}),
            ('supported_claims must be a count', items(first, supported_claims=-1)),
            ('supported_claims must be a count', items(first, supported_claims='2')),
            ('unsupported_claims must be a count', items(first, unsupported_claims=True)),
            ('omissions must be a count', items(first, omissions=1.0)),
            ('critical_errors must be a count', items(first, critical_errors=None)),
            ('corrections_needed must be true or false', items(first, corrections_needed='no')),
            ('verdict must be pass or fail', items(first, verdict='maybe')),
            ('verdict must be pass or fail', items(first, verdict=None)),
            ('supported_claims and unsupported_claims must add up to the bullets of the summary', items(passing, supported_claims=passing['supported_claims'] + 1)),
            ('critical_errors cannot exceed unsupported_claims', items(passing, critical_errors=1, corrections_needed=True, verdict='fail')),
            ('corrections_needed must be true when a claim is unsupported or a key point is omitted', items(passing, omissions=1)),
            ('corrections_needed must be true when a claim is unsupported or a key point is omitted',
             items(passing, supported_claims=passing['supported_claims'] - 1, unsupported_claims=1)),
            ('verdict must be pass exactly when no correction is needed and there is no critical error', items(passing, corrections_needed=True)),
            ('verdict must be pass exactly when no correction is needed and there is no critical error', items(passing, verdict='fail')),
        ]
        for message, review in cases:
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, '^' + re.escape(message) + '$'):
                self.loaded(self.key, review)
        # A correction can be needed for a fault that the counts do not hold, such as the order of events: then the verdict is fail.
        self.assertEqual(self.loaded(self.key, items(passing, corrections_needed=True, verdict='fail'))['items'][passing['item_id']]['verdict'], 'fail')
        for text in ('not JSON', '{"kind": 1, "kind": 2}'):
            (self.root / 'broken.json').write_text(text, encoding='utf-8')
            with self.subTest(text=text), self.assertRaisesRegex(ValueError, r'^Invalid JSON: broken\.json$'):
                calibrate.load_review(self.root / 'broken.json', self.key)

    def test_a_key_of_another_shape_is_refused(self):
        for message, change in (('Not a summarization review key v1', {'kind': 'legal-review-key'}),
                                ('Malformed review key', {'items': {}}),
                                ('Malformed review key item', {'items': [{**self.key['items'][0], 'item_id': 'one'}]}),
                                ('Malformed review key item', {'items': self.key['items'][:1] * 2}),
                                ('Unknown fields: note', {'note': 'x'})):
            write_json(self.root / 'key.json', {**self.key, **change})
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, '^' + message):
                calibrate.load_key(self.root / 'key.json')


class ReportTests(Base):
    def setUp(self):
        super().setUp()
        self.output, self.key = self.sample()
        self.first = {where: kind for where, (_, kind) in ANSWERS.items()}
        # Reviewer B leaves one output out and judges one output otherwise than A.
        self.second = {**self.first, (MUSE, 'incident', 1): 'pass'}
        del self.second[GEMMA, 'incident', 0]

    def test_one_reviewer(self):
        text, data = calibrate.report(self.key, [self.loaded(self.key, self.review(self.key, self.first))])
        self.assertEqual({key: data[key] for key in proxy_calibration.FIGURES},
                         {'reviewed_items': 8, 'sampled_from': 8, 'reviewers': 1, 'raw_agreement': 0.75, 'kappa': 0.5})
        self.assertEqual((data['confusion'], data['not_agreed_items'], data['compared_items'], data['between_reviewers']),
                         ({'pass_pass': 3, 'pass_fail': 1, 'fail_pass': 1, 'fail_fail': 3}, 0, 8, None))
        self.assertEqual(data['measures'], [
            {'outcome': 'pass', 'judgments': 4, 'means': {'critical_errors': 0.25, 'omissions': 0.0, 'unsupported_claims': 0.25}},
            {'outcome': 'fail', 'judgments': 4, 'means': {'critical_errors': 0.0, 'omissions': 0.75, 'unsupported_claims': 0.0}}])
        self.assertEqual((data['experiment'], data['proxy'], data['rubric_version'], data['seed'], data['size'], data['sampled_items'], data['suite_sha256']),
                         ('summarization', 'proxy_pass_rate', calibrate.RUBRIC_VERSION, 7, 30, 8, sha256_file(self.suite)))
        self.assertEqual((data['models'], data['models_sampled'], data['sampling']),
                         (2, 2, [{'outcome': 'pass', 'candidates': 4, 'drawn': 4, 'models': 2, 'models_drawn': 2},
                                 {'outcome': 'fail', 'candidates': 4, 'drawn': 4, 'models': 2, 'models_drawn': 2}]))
        for line in ('**8 of 8 distinct valid outputs were reviewed; every other output is still awaiting human review.**',
                     '| Proxy: pass | 3 | 1 |', '| Proxy: fail | 1 | 3 |', "Raw agreement: 75.0% (6 of 8). Cohen's kappa: 0.500.",
                     '| pass | 4 | 0.25 | 0.00 | 0.25 |', '| fail | 4 | 0.00 | 0.75 | 0.00 |', '| Proxy outcome | Judgments | Critical errors | Omissions | Unsupported claims |',
                     'One reviewer judged the outputs. The comparison with the proxy covers the 8 reviewed outputs.',
                     calibrate.VERDICT_RULE, calibrate.BLIND, '<!-- Generated by python -m llm_eval.experiments.summarization.calibrate report -->'):
            self.assertIn(line, text)
        self.assertTrue(text.rstrip().endswith('records keep, re-weight or demote for this proxy in catalog/proxy-calibration.json.'))
        # The report states the limits of the blindness, and claims no public suite where the sample may come from another.
        for limit in ('The citations and the length of a summary are visible to the reviewer, and they are two of the three conditions of the proxy.',
                      'where the suite, the scorer or the request records of the sampled runs are public, a reviewer who used them could '
                      'recompute the proxy outcome of an output or match it to a model'):
            self.assertIn(limit, text)

    def test_two_reviewers_and_the_rule_for_their_disagreement(self):
        reviews = [self.loaded(self.key, self.review(self.key, self.first), 'a.json'),
                   self.loaded(self.key, self.review(self.key, self.second, TOKEN_B), 'b.json')]
        text, data = calibrate.report(self.key, reviews)
        # Eight outputs are reviewed. A and B differ on one, which is left out: seven are compared with the proxy.
        self.assertEqual({key: data[key] for key in proxy_calibration.FIGURES},
                         {'reviewed_items': 8, 'sampled_from': 8, 'reviewers': 2, 'raw_agreement': 0.714286, 'kappa': 0.416667})
        self.assertEqual((data['confusion'], data['not_agreed_items'], data['compared_items']),
                         ({'pass_pass': 3, 'pass_fail': 1, 'fail_pass': 1, 'fail_fail': 2}, 1, 7))
        self.assertEqual([(row['reviewer'], row['reviewed_items'], row['raw_agreement'], row['kappa']) for row in data['by_reviewer']],
                         [('A', 8, 0.75, 0.5), ('B', 7, 0.571429, 0.16)])
        self.assertEqual(data['between_reviewers'], {'items': 7, 'agreed': 6, 'raw_agreement': 0.857143, 'kappa': 0.72})
        self.assertEqual(data['measures'], [
            {'outcome': 'pass', 'judgments': 7, 'means': {'critical_errors': 0.285714, 'omissions': 0.0, 'unsupported_claims': 0.285714}},
            {'outcome': 'fail', 'judgments': 8, 'means': {'critical_errors': 0.0, 'omissions': 0.625, 'unsupported_claims': 0.0}}])
        for line in ('An output on which the two verdicts differ counts as not agreed and is left out of the comparison with the proxy: 1 of the 8 '
                     'reviewed outputs. The comparison covers the other 7.',
                     "Raw agreement: 71.4% (5 of 7). Cohen's kappa: 0.417.", '| A | 8 | 3 | 1 | 1 | 3 | 75.0% | 0.500 |',
                     '| B | 7 | 2 | 1 | 2 | 2 | 57.1% | 0.160 |',
                     "Both reviewers judged 7 outputs and gave the same verdict on 6 of them. Raw agreement: 85.7%. Cohen's kappa: 0.720."):
            self.assertIn(line, text)
        self.assertEqual(calibrate.report(self.key, reviews[::-1])[1]['by_reviewer'][0]['reviewed_items'], 7)      # the first review is reviewer A

    def test_the_reviewed_denominator_is_the_sample_not_the_candidates(self):
        _, key = self.sample('four', size=4)
        text, data = calibrate.report(key, [self.loaded(key, self.review(key, self.first))])
        self.assertIn('**4 of 8 distinct valid outputs were reviewed; every other output is still awaiting human review.** 0 of the 4 drawn', text)
        self.assertEqual((data['reviewed_items'], data['sampled_from'], data['sampled_items'], data['size']), (4, 8, 4, 4))
        self.assertEqual(data['sampling'], [{'outcome': 'pass', 'candidates': 4, 'drawn': 2, 'models': 2, 'models_drawn': 2},
                                            {'outcome': 'fail', 'candidates': 4, 'drawn': 2, 'models': 2, 'models_drawn': 2}])
        part = dict(list(self.first.items())[:3])      # three outputs reviewed of the eight drawn
        text, data = calibrate.report(self.key, [self.loaded(self.key, self.review(self.key, part))])
        self.assertIn('**3 of 8 distinct valid outputs were reviewed; every other output is still awaiting human review.** 5 of the 8 drawn', text)
        self.assertEqual((data['reviewed_items'], data['compared_items']), (3, 3))

    def test_no_model_name_and_no_reviewer_token_stands_in_the_report(self):
        reviews = [self.loaded(self.key, self.review(self.key, self.first), 'a.json'),
                   self.loaded(self.key, self.review(self.key, self.second, TOKEN_B), 'b.json')]
        text, data = calibrate.report(self.key, reviews)
        for hidden in (GEMMA, MUSE, 'gemma', 'muse', TOKEN_A, TOKEN_B, 'job-gemma-0001', 'attempt-a', 'Mina', 'Omar',
                       *(item['item_id'] for item in self.key['items']), *(item['output_sha256'] for item in self.key['items'])):
            self.assertNotIn(hidden, text)
            self.assertNotIn(hidden, json.dumps(data))

    def test_reviews_that_cannot_be_compared_are_refused(self):
        human = self.loaded(self.key, self.review(self.key, self.first))
        judge = self.loaded(self.key, self.review(self.key, self.first, reviewer={'kind': 'judge', 'reviewer_token': TOKEN_B, 'blind': True,
                                                                                    'prompt_version': 'judge-prompt-1'}))
        for reviews, message in (([], 'A report takes one or two reviews'), ([human] * 3, 'A report takes one or two reviews'),
                                 ([judge], 'A proxy calibration report takes blind human reviews'), ([human, judge], 'A proxy calibration report takes blind human reviews'),
                                 ([human, human], 'Independent reviews require distinct reviewer tokens')):
            with self.subTest(message=message, reviews=len(reviews)), self.assertRaisesRegex(ValueError, '^' + message + '$'):
                calibrate.report(self.key, reviews)
        with self.assertRaisesRegex(ValueError, 'No drawn output has a complete review'):
            calibrate.report(self.key, [self.loaded(self.key, self.review(self.key, {}))])

    def test_the_command_writes_the_report_and_the_catalog_check_accepts_its_figures(self):
        checkout = self.root / 'published'
        (checkout / 'experiments/summarization').mkdir(parents=True)
        write_json(self.root / 'a.json', self.review(self.key, self.first))
        write_json(self.root / 'b.json', self.review(self.key, self.second, TOKEN_B))
        code, out, err = self.run_main('report', '--key', self.output / 'key.json', '--review', self.root / 'a.json', '--review', self.root / 'b.json',
                                       '--output-root', checkout)
        self.assertEqual((code, err), (0, ''))
        folder = checkout / 'docs/results/proxy-calibration'
        self.assertEqual(sorted(path.relative_to(checkout).as_posix() for path in (checkout / 'docs').rglob('*') if path.is_file()),
                         ['docs/results/proxy-calibration/summarization.json', 'docs/results/proxy-calibration/summarization.md'])
        data = read_json(folder / 'summarization.json')
        text = (folder / 'summarization.md').read_bytes()
        self.assertNotIn(b'\r', text + (folder / 'summarization.json').read_bytes())
        self.assertEqual((text.decode('utf-8'), data), calibrate.report(self.key, [calibrate.load_review(self.root / name, self.key) for name in ('a.json', 'b.json')]))
        # The owner copies the five figures of the twin into the catalog entry: the check finds them in the published report.
        entry = {'experiment': 'summarization', 'proxy': 'proxy_pass_rate', 'metric': 'Proxy passes', 'status': 'demote', 'decided_on': '2027-02-01',
                 'report': 'docs/results/proxy-calibration/summarization.md', **{key: data[key] for key in proxy_calibration.FIGURES}}
        proxy_calibration.validate({'schema_version': 1, 'proxies': [entry]})
        self.assertEqual(proxy_calibration.check(checkout, [entry]), [])
        self.assertEqual(len(proxy_calibration.check(checkout, [{**entry, 'reviewed_items': 7}])), 1)
        # A report that exists is kept: a decision may hold its figures. --replace writes the new one.
        before = (folder / 'summarization.json').read_bytes()
        again = ('report', '--key', self.output / 'key.json', '--review', self.root / 'a.json', '--output-root', checkout)
        code, out, err = self.run_main(*again)
        self.assertEqual((code, out), (2, ''))
        self.assertEqual(err, 'Cannot report: A report exists (summarization.md, summarization.json): it is not overwritten; '
                              'pass --replace to replace it\n')
        self.assertEqual((folder / 'summarization.json').read_bytes(), before)
        code, _, err = self.run_main(*again, '--replace')
        self.assertEqual((code, err), (0, ''))
        self.assertEqual(read_json(folder / 'summarization.json')['reviewers'], 1)
        # Outside a checkout nothing is published, and a broken review stops the command.
        code, out, err = self.run_main('report', '--key', self.output / 'key.json', '--review', self.root / 'a.json', '--output-root', self.root / 'nowhere')
        self.assertEqual((code, out), (2, ''))
        self.assertIn('Cannot report: The output root is no checkout of this repository: it has no experiments/summarization', err)
        self.assertFalse((self.root / 'nowhere').exists())
        write_json(self.root / 'c.json', {**self.review(self.key, self.first), 'notes': 'free text'})
        code, _, err = self.run_main('report', '--key', self.output / 'key.json', '--review', self.root / 'c.json', '--output-root', checkout)
        self.assertEqual((code, err), (2, 'Cannot report: Unknown fields: notes\n'))


if __name__ == '__main__':
    unittest.main()
