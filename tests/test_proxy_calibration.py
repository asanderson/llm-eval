"""Proxy calibration: the decision record and the shipped catalog, the statistics, the stratified draw, the report of
counts, and the place of a report among the published results. Every figure here is made up for the test."""
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import patch

from llm_eval import proxy_calibration as pc
from llm_eval.common import digest
from llm_eval.experiments.legal_models import grading
from llm_eval.experiments.summarization.metrics import aggregate
from llm_eval.reporting import integrity, rankings
from llm_eval.reporting.index import collect, listing

ROOT = Path(__file__).resolve().parents[1]
ABSENT = object()
REPORT = 'docs/results/proxy-calibration/summarization.md'
TWIN = 'docs/results/proxy-calibration/summarization.json'
REPORT_RULE = 'report must be docs/results/proxy-calibration/<experiment>.md'


def pending(**changes):
    """A valid entry without a decision; ABSENT removes a field."""
    value = {'experiment': 'summarization', 'proxy': 'proxy_pass_rate', 'metric': 'Proxy passes', 'status': 'pending', **changes}
    return {key: item for key, item in value.items() if item is not ABSENT}


def decided(status='keep', **changes):
    """A valid entry with a decision and the figures of its report."""
    return pending(**{'status': status, 'decided_on': '2027-02-01', 'report': REPORT, 'reviewed_items': 30, 'sampled_from': 1204,
                      'reviewers': 2, 'raw_agreement': 0.8, 'kappa': 0.6, **changes})


def document(*entries):
    return {'schema_version': 1, 'proxies': list(entries)}


class EntryValidationTests(unittest.TestCase):
    def test_valid_entries_load_in_the_order_of_the_file(self):
        legal = decided('demote', experiment='legal-models', proxy='all_pass_deterministic', metric='All checks passed',
                        report='docs/results/proxy-calibration/legal-models.md', reviewers=1, kappa=None)
        data = document(pending(note='The review has not started.'), legal)
        self.assertIs(pc.validate(data), data)
        for status in ('keep', 're-weight', 'demote'):
            with self.subTest(status=status):
                pc.validate(document(decided(status, note='The word budget no longer counts.')))
        pc.validate(document(decided(raw_agreement=1, kappa=-1, sampled_from=30)))      # the ends of each range
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(pc.load(tmp), [])      # a checkout without the file has no entry
            (Path(tmp) / 'catalog').mkdir()
            (Path(tmp) / pc.FILE).write_text(json.dumps(data), encoding='utf-8')
            self.assertEqual([entry['experiment'] for entry in pc.load(tmp)], ['summarization', 'legal-models'])
        self.assertEqual(pc.by_experiment(data['proxies']), {'summarization': data['proxies'][0], 'legal-models': legal})
        self.assertEqual(pc.report_path('summarization'), REPORT)

    def test_a_report_is_replaced_as_a_whole_and_no_temporary_file_stays(self):
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / 'reports'
            page, twin = pc.write_report(folder, 'summarization', 'old\n', {'n': 1})
            self.assertEqual((page.read_bytes(), json.loads(twin.read_text(encoding='utf-8'))), (b'old\n', {'n': 1}))
            original = Path.write_bytes

            def failing(path, content):      # the disk is full while the twin is written
                if path.name == 'summarization.json.tmp':
                    raise OSError('no space left')
                return original(path, content)
            with patch.object(Path, 'write_bytes', failing), self.assertRaisesRegex(OSError, 'no space left'):
                pc.write_report(folder, 'summarization', 'new\n', {'n': 2})
            self.assertEqual((page.read_bytes(), json.loads(twin.read_text(encoding='utf-8'))), (b'old\n', {'n': 1}))      # as it was
            self.assertEqual(sorted(path.name for path in folder.iterdir()), ['summarization.json', 'summarization.md'])
            moving = Path.replace

            def stuck(path, target):      # the old twin cannot be replaced after the page was
                if Path(target).name == 'summarization.json':
                    raise OSError('file in use')
                return moving(path, target)
            with patch.object(Path, 'replace', stuck), \
                    self.assertRaisesRegex(OSError, r'^summarization.md was replaced and summarization.json was not \(file in use\): write the report again$'):
                pc.write_report(folder, 'summarization', 'new\n', {'n': 2})
            self.assertEqual(sorted(path.name for path in folder.iterdir()), ['summarization.json', 'summarization.md'])

    def test_an_error_of_the_catalog_names_the_file(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / 'catalog').mkdir()
            for text, message in (('{', 'catalog/proxy-calibration.json: '),      # no JSON: the page build prints this one line
                                  (json.dumps({'schema_version': 1}), 'catalog/proxy-calibration.json: Missing fields: proxies'),
                                  (json.dumps(document(pending(status='done'))),
                                   'catalog/proxy-calibration.json: Proxy calibration entry summarization: status must be one of')):
                (Path(tmp) / pc.FILE).write_text(text, encoding='utf-8')
                with self.subTest(text=text[:20]), self.assertRaises(ValueError) as raised:
                    pc.load(tmp)
                self.assertTrue(str(raised.exception).startswith(message), str(raised.exception))

    def test_each_broken_rule_has_its_message(self):
        named = 'Proxy calibration entry summarization: '
        cases = [
            (document(pending(extra=1)), named + 'Unknown fields: extra'),
            (document(pending(metric=ABSENT)), named + 'Missing fields: metric'),
            (document(pending(status=ABSENT)), named + 'Missing fields: status'),
            (document('entry'), 'Proxy calibration entry: Expected an object'),
            (document(pending(experiment='Summarization')), 'Proxy calibration entry Summarization: Expected a lowercase identifier'),
            (document(pending(proxy='')), named + 'proxy must be one line of text'),
            (document(pending(proxy=3)), named + 'proxy must be one line of text'),
            (document(pending(metric='Proxy\npasses')), named + 'metric must be one line of text'),
            (document(pending(status='validated')), named + 'status must be one of: pending, keep, re-weight, demote'),
            (document(pending(status='reweight')), named + 'status must be one of: pending, keep, re-weight, demote'),
            # A decision field on a pending entry, and a missing one on a decided entry.
            (document(pending(kappa=0.5)), named + 'A pending entry has no decision field: kappa'),
            (document(pending(decided_on='2027-02-01', report=REPORT)), named + 'A pending entry has no decision field: decided_on, report'),
            (document(decided(kappa=ABSENT)), named + 'A decided entry needs: kappa'),
            (document(decided('demote', reviewed_items=ABSENT, reviewers=ABSENT)), named + 'A decided entry needs: reviewed_items, reviewers'),
            (document(decided('re-weight', report=ABSENT)), named + 'A decided entry needs: report'),
            (document(decided('re-weight')), named + 'A re-weight entry needs a note that says what changes'),
            (document(decided(decided_on='2027-02-30')), named + 'decided_on must be a date as YYYY-MM-DD'),
            (document(decided(decided_on='01.02.2027')), named + 'decided_on must be a date as YYYY-MM-DD'),
            (document(decided(decided_on=20270201)), named + 'decided_on must be a date as YYYY-MM-DD'),
            (document(decided(reviewed_items=0)), named + r'reviewed_items must be in \[1, 1000000000\]'),
            (document(decided(reviewed_items=30.0)), named + 'reviewed_items must be an integer'),
            (document(decided(reviewed_items=True)), named + 'reviewed_items must be a finite number'),
            (document(decided(sampled_from='1204')), named + 'sampled_from must be a finite number'),
            (document(decided(sampled_from=29)), named + 'sampled_from cannot be below reviewed_items'),
            (document(decided(reviewers=3)), named + 'reviewers must be 1 or 2'),
            (document(decided(reviewers=0)), named + 'reviewers must be 1 or 2'),
            (document(decided(reviewers=True)), named + 'reviewers must be 1 or 2'),
            (document(decided(reviewers=2.0)), named + 'reviewers must be 1 or 2'),
            (document(decided(raw_agreement=1.2)), named + r'raw_agreement must be in \[0, 1\]'),
            (document(decided(raw_agreement=-0.1)), named + r'raw_agreement must be in \[0, 1\]'),
            (document(decided(raw_agreement='0.8')), named + 'raw_agreement must be a finite number'),
            (document(decided(raw_agreement=None)), named + 'raw_agreement must be a finite number'),
            (document(decided(kappa=-1.5)), named + r'kappa must be in \[-1, 1\]'),
            (document(decided(kappa=float('nan'))), named + 'kappa must be a finite number'),
            (document(decided(note='')), named + 'note must be one line of text'),
            (document(pending(note='Two\nlines.')), named + 'note must be one line of text'),
            (document(pending(), pending()), 'Two proxy calibration entries for one experiment: summarization'),
            (document(pending(), decided()), 'Two proxy calibration entries for one experiment: summarization'),
            ({'schema_version': 2, 'proxies': []}, 'Proxy calibration needs schema_version 1 and a list of proxies'),
            ({'schema_version': True, 'proxies': []}, 'Proxy calibration needs schema_version 1 and a list of proxies'),
            ({'schema_version': 1, 'proxies': {}}, 'Proxy calibration needs schema_version 1 and a list of proxies'),
            ({'schema_version': 1}, 'Missing fields: proxies'),
            ({'schema_version': 1, 'proxies': [], 'checked_on': '2026-12-29'}, 'Unknown fields: checked_on'),
        ]
        # A report lies in docs/results/proxy-calibration/ and has the name of its experiment.
        for path in ('docs/results/summarization/report.md', 'docs/results/proxy-calibration/legal-models.md', TWIN,
                     'docs/results/proxy-calibration/../proxy-calibration/summarization.md', '/' + REPORT, 'results/proxy-calibration/summarization.md',
                     'docs/results/proxy-calibration/nested/summarization.md', 'docs\\results\\proxy-calibration\\summarization.md', 3):
            cases.append((document(decided(report=path)), named + REPORT_RULE))
        for data, message in cases:
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, '^' + message):
                pc.validate(data)

    def test_a_broken_catalog_file_stops_the_load(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / 'catalog').mkdir()
            (Path(tmp) / pc.FILE).write_text(json.dumps(document(pending(kappa=0.5))), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'A pending entry has no decision field: kappa'):
                pc.load(tmp)


class CheckTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / 'experiments/summarization').mkdir(parents=True)
        self.entry = decided()

    def publish(self, twin=None, **changes):
        """Write the report and its twin; by default the twin holds the figures of the entry."""
        folder = self.root / pc.REPORTS
        folder.mkdir(parents=True, exist_ok=True)
        (folder / 'summarization.md').write_text('# Proxy calibration: summarization\n', encoding='utf-8', newline='\n')
        data = {'experiment': 'summarization', **{key: self.entry[key] for key in pc.FIGURES}, **changes} if twin is None else twin
        (folder / 'summarization.json').write_text(data if isinstance(data, str) else json.dumps(data), encoding='utf-8', newline='\n')

    def test_a_pending_entry_needs_only_its_experiment(self):
        self.assertEqual(pc.check(self.root, [pending()]), [])      # no report is read for it
        self.assertEqual(pc.check(self.root, []), [])
        self.assertEqual(pc.check(self.root, [pending(experiment='no-such-experiment'), decided(experiment='neither', report=pc.report_path('neither'))])[:2],
                         ['no-such-experiment: no experiment no-such-experiment in the repository', 'neither: no experiment neither in the repository'])

    def test_a_decided_entry_needs_its_report_and_the_twin_of_the_report(self):
        self.assertEqual(pc.check(self.root, [self.entry]), [f'summarization: {REPORT} is missing', f'summarization: {TWIN} is missing'])
        self.publish()
        self.assertEqual(pc.check(self.root, [self.entry]), [])
        (self.root / TWIN).unlink()
        self.assertEqual(pc.check(self.root, [self.entry]), [f'summarization: {TWIN} is missing'])
        self.publish()
        (self.root / REPORT).unlink()
        self.assertEqual(pc.check(self.root, [self.entry]), [f'summarization: {REPORT} is missing'])

    def test_each_figure_of_the_entry_is_the_figure_of_the_twin(self):
        for key, other, shown in (('reviewed_items', 29, '30 in the catalog and 29'), ('sampled_from', 1205, '1204 in the catalog and 1205'),
                                  ('reviewers', 1, '2 in the catalog and 1'), ('raw_agreement', 0.75, '0.8 in the catalog and 0.75'),
                                  ('kappa', None, '0.6 in the catalog and null'), ('kappa', 0.61, '0.6 in the catalog and 0.61'),
                                  ('reviewers', True, '2 in the catalog and true'), ('reviewed_items', '30', '30 in the catalog and "30"')):
            with self.subTest(key=key, other=other):
                self.publish(**{key: other})
                self.assertEqual(pc.check(self.root, [self.entry]), [f'summarization: {key} is {shown} in {TWIN}'])
        self.publish(twin={'experiment': 'summarization', 'reviewed_items': 30, 'sampled_from': 1204, 'raw_agreement': 0.8, 'kappa': 0.6})
        self.assertEqual(pc.check(self.root, [self.entry]), [f'summarization: reviewers is 2 in the catalog and absent in {TWIN}'])
        self.entry = decided(kappa=None)      # an undefined kappa is null on both sides
        self.publish()
        self.assertEqual(pc.check(self.root, [self.entry]), [])
        self.publish(kappa=0.0)
        self.assertEqual(pc.check(self.root, [self.entry]), [f'summarization: kappa is null in the catalog and 0.0 in {TWIN}'])

    def test_a_twin_of_another_experiment_or_no_json_object_is_a_problem(self):
        self.publish(experiment='legal-models')
        self.assertEqual(pc.check(self.root, [self.entry]), [f'summarization: {TWIN} is the report of another experiment'])
        for text in ('not JSON', '[1, 2]'):
            with self.subTest(text=text):
                self.publish(twin=text)
                self.assertEqual(pc.check(self.root, [self.entry]), [f'summarization: {TWIN} is not a JSON object'])


class ShippedCatalogTests(unittest.TestCase):
    def test_the_catalog_holds_and_a_pending_entry_has_no_figure(self):
        entries = pc.load(ROOT)
        self.assertEqual([entry['experiment'] for entry in entries], ['summarization', 'legal-models'])
        self.assertEqual(pc.check(ROOT, entries), [])      # a decision without its published report fails here
        for entry in entries:
            if entry['status'] == 'pending':      # no review has been compared with the proxy: the entry holds no figure
                self.assertLessEqual(set(entry), {'experiment', 'proxy', 'metric', 'status', 'note'})
            # The metric is the quality column of the top five, in the words of the ranking code.
            self.assertEqual(entry['metric'], rankings.METRICS[entry['experiment']][0])
        by_name = pc.by_experiment(entries)
        self.assertIn(by_name['summarization']['proxy'], aggregate([]))      # the task score of the experiment
        self.assertIn(by_name['legal-models']['proxy'], grading.METRICS)
        registered = {path.parent.name for path in ROOT.glob('experiments/*/experiment.json')}
        self.assertLessEqual(set(by_name), registered)


class StatisticsTests(unittest.TestCase):
    PAIRS = [(True, True)] * 3 + [(True, False)] * 2 + [(False, True)] + [(False, False)] * 4

    def test_confusion_counts_the_proxy_first(self):
        self.assertEqual(pc.confusion(self.PAIRS), {'pass_pass': 3, 'pass_fail': 2, 'fail_pass': 1, 'fail_fail': 4})
        self.assertEqual(pc.confusion([]), {'pass_pass': 0, 'pass_fail': 0, 'fail_pass': 0, 'fail_fail': 0})
        self.assertEqual(pc.confusion(iter([(False, True)])), {'pass_pass': 0, 'pass_fail': 0, 'fail_pass': 1, 'fail_fail': 0})
        for pair in ((1, True), (True, 'pass'), (None, False)):
            with self.subTest(pair=pair), self.assertRaisesRegex(ValueError, 'A pair holds two booleans'):
                pc.confusion([pair])

    def test_raw_agreement_and_kappa_are_exact(self):
        # 10 pairs: 7 agree. The proxy passes 5, the reviewer 4: expected agreement 0.5 * 0.4 + 0.5 * 0.6 = 0.5.
        self.assertEqual(pc.raw_agreement(self.PAIRS), Fraction(7, 10))
        self.assertEqual(pc.cohen_kappa(self.PAIRS), Fraction(2, 5))
        self.assertEqual(pc.cohen_kappa([(True, True), (False, False)]), 1)      # full agreement with both verdicts in use
        self.assertEqual(pc.cohen_kappa([(True, False), (False, True)]), -1)      # full disagreement
        self.assertEqual(pc.cohen_kappa([(True, True), (True, False)]), 0)      # one side gives one verdict: no better than chance
        thirds = [(True, True), (False, False), (True, False)]
        self.assertEqual((pc.raw_agreement(thirds), pc.cohen_kappa(thirds)), (Fraction(2, 3), Fraction(2, 5)))
        self.assertEqual((pc.rounded(Fraction(2, 3)), pc.rounded(Fraction(2, 5)), pc.rounded(1)), (0.666667, 0.4, 1.0))

    def test_the_undefined_cases_give_none(self):
        self.assertEqual((pc.raw_agreement([]), pc.cohen_kappa([]), pc.rounded(None)), (None, None, None))
        for pairs in ([(True, True)] * 4, [(False, False)] * 2, [(True, True)]):      # both sides gave one and the same verdict
            with self.subTest(pairs=pairs):
                self.assertEqual((pc.raw_agreement(pairs), pc.cohen_kappa(pairs)), (1, None))

    def test_kappa_is_that_of_the_legal_agreement_of_two_reviews(self):
        def review(token, verdicts):
            return {'packet_sha256': 'a' * 64, 'rubric_version': 'toy-rubric-1', 'reviewer': {'reviewer_token': token}, 'adjudications': [],
                    'verdicts': [{'item_id': f'{index:016x}', 'dimension': 'sufficiency', 'verdict': verdict, 'critical': False}
                                 for index, verdict in enumerate(verdicts)]}
        first = ['pass', 'pass', 'pass', 'fail', 'fail', 'pass', 'fail', 'pass']
        for second, expected in ((['pass', 'fail', 'pass', 'fail', 'pass', 'pass', 'fail', 'fail'], (0.625, 0.25)),
                                 (first, (1.0, 1.0)), (['fail'] * 8, (0.375, 0.0)),
                                 (['pass', 'pass', 'fail', 'fail', 'fail', 'pass', 'fail', 'fail'], (0.75, 0.529412))):
            with self.subTest(second=second):
                compared = grading.agreement(review('0' * 32, first), review('f' * 32, second))
                pairs = [(a == 'pass', b == 'pass') for a, b in zip(first, second)]
                self.assertEqual((pc.rounded(pc.raw_agreement(pairs)), pc.rounded(pc.cohen_kappa(pairs))), (compared['agreement'], compared['kappa']))
                self.assertEqual((compared['agreement'], compared['kappa']), expected)
        same = grading.agreement(review('0' * 32, ['pass'] * 4), review('f' * 32, ['pass'] * 4))      # undefined on both sides
        self.assertEqual((same['kappa'], pc.cohen_kappa([(True, True)] * 4)), (None, None))


def pool(sizes):
    """Strata with made-up item keys: {(outcome, model): number of candidates}."""
    return {(outcome, model): [f'{outcome}-{model}-{index}' for index in range(count)] for (outcome, model), count in sizes.items()}


def drawn(table):
    return {(row['outcome'], row['model']): row['drawn'] for row in table}


def place(seed, text):
    return hashlib.sha256(f'{seed}:{text}'.encode('utf-8')).hexdigest()


class AllocateTests(unittest.TestCase):
    EVEN = {('pass', 'a'): 10, ('pass', 'b'): 10, ('fail', 'a'): 10, ('fail', 'b'): 10}

    def test_the_size_is_split_evenly_over_the_outcomes_and_goes_round_the_models(self):
        strata = pool(self.EVEN)
        chosen, table = pc.allocate(strata, 8, 7)
        self.assertEqual((len(chosen), len(set(chosen))), (8, 8))
        self.assertLessEqual(set(chosen), {key for keys in strata.values() for key in keys})
        self.assertEqual([(row['outcome'], row['model'], row['candidates'], row['drawn']) for row in table],
                         [('fail', 'a', 10, 2), ('fail', 'b', 10, 2), ('pass', 'a', 10, 2), ('pass', 'b', 10, 2)])
        self.assertEqual(sorted(key.rsplit('-', 1)[0] for key in chosen), ['fail-a'] * 2 + ['fail-b'] * 2 + ['pass-a'] * 2 + ['pass-b'] * 2)
        for seed in range(5):      # an odd size: the outcomes differ by one item, and the models of an outcome by at most one
            counts = drawn(pc.allocate(strata, 9, seed)[1])
            by_outcome = sorted(counts[outcome, 'a'] + counts[outcome, 'b'] for outcome in ('pass', 'fail'))
            self.assertEqual(by_outcome, [4, 5])
            self.assertEqual(sorted(counts.values()), [2, 2, 2, 3])
            first = min(('pass', 'fail'), key=lambda outcome: place(seed, outcome))      # the odd item: by the SHA-256 of seed and outcome
            self.assertEqual(counts[first, 'a'] + counts[first, 'b'], 5)

    def test_an_outcome_that_runs_short_gives_the_rest_to_the_others(self):
        for seed in range(5):
            chosen, table = pc.allocate(pool({('pass', 'a'): 2, ('pass', 'b'): 1, ('fail', 'a'): 20, ('fail', 'b'): 20}), 10, seed)
            counts = drawn(table)
            self.assertEqual(len(chosen), 10)
            self.assertEqual((counts['pass', 'a'], counts['pass', 'b']), (2, 1))      # every passing candidate
            self.assertEqual(sorted((counts['fail', 'a'], counts['fail', 'b'])), [3, 4])      # the other seven
        three = {('pass', 'a'): 1, ('fail', 'a'): 30, ('other', 'a'): 30}      # the rest is split evenly again
        counts = drawn(pc.allocate(pool(three), 11, 3)[1])
        self.assertEqual((counts['pass', 'a'], counts['fail', 'a'], counts['other', 'a']), (1, 5, 5))

    def test_within_an_outcome_each_round_takes_one_item_of_every_model(self):
        for seed in range(5):
            counts = drawn(pc.allocate(pool({('pass', 'a'): 5, ('pass', 'b'): 5, ('pass', 'c'): 1}), 6, seed)[1])
            self.assertEqual(counts['pass', 'c'], 1)
            self.assertEqual(sorted((counts['pass', 'a'], counts['pass', 'b'])), [2, 3])
            leader = min(('a', 'b'), key=lambda model: place(seed, model))      # the sixth item: by the SHA-256 of seed and model
            self.assertEqual(counts['pass', leader], 3)
        # A model with many candidates gets no more than its turn while the others still have items.
        counts = drawn(pc.allocate(pool({('fail', 'big'): 500, ('fail', 'b'): 3, ('fail', 'c'): 3}), 9, 1)[1])
        self.assertEqual(counts, {('fail', 'big'): 3, ('fail', 'b'): 3, ('fail', 'c'): 3})

    def test_the_order_is_the_sha256_of_seed_and_name(self):
        keys = [f'item-{index}' for index in range(12)]
        for seed in (0, 1, 20261229):
            chosen, _ = pc.allocate({('pass', 'a'): keys}, 3, seed)
            self.assertEqual(chosen, sorted(keys, key=lambda key: place(seed, key))[:3])      # the items of a model
            models = 'abcde'
            chosen, _ = pc.allocate({('pass', model): [model + '-only'] for model in models}, 2, seed)
            self.assertEqual(chosen, [model + '-only' for model in sorted(models, key=lambda model: place(seed, model))[:2]])

    def test_the_same_seed_gives_the_same_draw_and_another_seed_another(self):
        strata = pool(self.EVEN)
        chosen, table = pc.allocate(strata, 6, 11)
        self.assertEqual(pc.allocate(strata, 6, 11), (chosen, table))
        shuffled = {stratum: keys[::-1] for stratum, keys in reversed(list(strata.items()))}      # the order of the input does not count
        self.assertEqual(pc.allocate(shuffled, 6, 11), (chosen, table))
        self.assertGreater(len({tuple(pc.allocate(strata, 6, seed)[0]) for seed in range(20)}), 1)

    def test_more_strata_than_items_and_a_size_above_the_candidates(self):
        many = pool({(outcome, model): 3 for outcome in ('pass', 'fail') for model in 'abcd'})
        chosen, table = pc.allocate(many, 3, 5)
        counts = drawn(table)
        self.assertEqual(len(chosen), 3)
        self.assertEqual(sorted(sum(counts[outcome, model] for model in 'abcd') for outcome in ('pass', 'fail')), [1, 2])
        self.assertLessEqual(max(counts.values()), 1)      # no model twice before every model had its turn
        few = pool({('pass', 'a'): 2, ('pass', 'b'): 1, ('fail', 'a'): 4})
        chosen, table = pc.allocate(few, 100, 5)
        self.assertEqual(sorted(chosen), sorted(key for keys in few.values() for key in keys))      # every candidate, once
        self.assertTrue(all(row['drawn'] == row['candidates'] for row in table))
        chosen, table = pc.allocate({('pass', 'a'): [], ('fail', 'a'): ['only']}, 5, 5)      # a stratum without candidates keeps its row
        self.assertEqual((chosen, [(row['outcome'], row['candidates'], row['drawn']) for row in table]), (['only'], [('fail', 1, 1), ('pass', 0, 0)]))
        self.assertEqual(pc.allocate({}, 5, 5), ([], []))

    def test_impossible_arguments_are_refused(self):
        strata = pool({('pass', 'a'): 2})
        for total in (0, -1, 2.0, True, '3', None):
            with self.subTest(total=total), self.assertRaisesRegex(ValueError, 'A sample needs a size of at least 1'):
                pc.allocate(strata, total, 1)
        for seed in ('1', 1.0, True, None):
            with self.subTest(seed=seed), self.assertRaisesRegex(ValueError, 'A sample needs an integer seed'):
                pc.allocate(strata, 2, seed)
        for stratum in ('pass', ('pass',), ('pass', 'a', 'x'), (True, 'a'), ('pass', '')):
            with self.subTest(stratum=stratum), self.assertRaisesRegex(ValueError, 'A stratum is named by a proxy outcome and a model'):
                pc.allocate({stratum: ['k']}, 2, 1)
        for broken in ({('pass', 'a'): ['k', 'k']}, {('pass', 'a'): ['k'], ('fail', 'a'): ['k']}, {('pass', 'a'): [1]}, {('pass', 'a'): ['']}):
            with self.subTest(broken=broken), self.assertRaisesRegex(ValueError, 'Item keys are distinct nonempty strings'):
                pc.allocate(broken, 2, 1)


# The sampling table of a made-up draw: model names are in it, and no report may print them.
SAMPLING = [{'outcome': 'pass', 'model': 'gemma-test-9b', 'candidates': 20, 'drawn': 3},
            {'outcome': 'pass', 'model': 'muse-test-30b', 'candidates': 5, 'drawn': 2},
            {'outcome': 'fail', 'model': 'gemma-test-9b', 'candidates': 30, 'drawn': 5},
            {'outcome': 'fail', 'model': 'idle-test-4b', 'candidates': 0, 'drawn': 0}]
MEASURES = (('critical_errors', 'Critical errors'), ('omissions', 'Omissions'))


def item(outcome, **verdicts):
    """A drawn output with the verdict of each reviewer who judged it; a failing judgment counts one critical error and two omissions."""
    return {'outcome': outcome, 'verdicts': verdicts,
            'measures': {label: {'critical_errors': 0 if passed else 1, 'omissions': 0 if passed else 2} for label, passed in verdicts.items()}}


def render(items, **changes):
    settings = {'seed': 7, 'size': 10, 'sampled_from': 55, 'unit': 'distinct valid outputs', 'rubric_version': 'toy-rubric-1',
                'generator': 'the test', 'verdict_rule': 'The reviewer verdict is pass when the summary needs no correction.',
                'blind': 'The review was blind.', 'measures': MEASURES, **changes}
    return pc.report('summarization', 'proxy_pass_rate', items, SAMPLING, **settings)


class ReportTests(unittest.TestCase):
    TWO = [item('pass', A=True, B=True), item('pass', A=True, B=True), item('pass', A=False, B=False), item('pass', A=True, B=False),
           item('fail', A=False, B=False), item('fail', A=False, B=False), item('fail', A=True, B=True), item('fail', A=False),
           item('fail'), item('pass', B=True)]

    def test_two_reviewers_and_the_rule_for_their_disagreement(self):
        text, data = render(self.TWO)
        self.assertEqual({key: data[key] for key in ('sampled_from', 'sampled_items', 'reviewed_items', 'reviewers', 'not_agreed_items', 'compared_items')},
                         {'sampled_from': 55, 'sampled_items': 10, 'reviewed_items': 9, 'reviewers': 2, 'not_agreed_items': 1, 'compared_items': 8})
        # The eight outputs with one reviewer verdict: the output on which A and B differ is left out.
        self.assertEqual((data['confusion'], data['raw_agreement'], data['kappa']),
                         ({'pass_pass': 3, 'pass_fail': 1, 'fail_pass': 1, 'fail_fail': 3}, 0.75, 0.5))
        self.assertEqual(data['by_reviewer'], [
            {'reviewer': 'A', 'reviewed_items': 8, 'confusion': {'pass_pass': 3, 'pass_fail': 1, 'fail_pass': 1, 'fail_fail': 3}, 'raw_agreement': 0.75, 'kappa': 0.5},
            {'reviewer': 'B', 'reviewed_items': 8, 'confusion': {'pass_pass': 3, 'pass_fail': 2, 'fail_pass': 1, 'fail_fail': 2}, 'raw_agreement': 0.625, 'kappa': 0.25}])
        self.assertEqual(data['between_reviewers'], {'items': 7, 'agreed': 6, 'raw_agreement': 0.857143, 'kappa': 0.72})
        self.assertEqual(data['measures'], [{'outcome': 'pass', 'judgments': 9, 'means': {'critical_errors': 0.333333, 'omissions': 0.666667}},
                                            {'outcome': 'fail', 'judgments': 7, 'means': {'critical_errors': 0.714286, 'omissions': 1.428571}}])
        self.assertEqual((data['models'], data['models_sampled']), (2, 2))      # the model without a candidate is not counted
        self.assertEqual(data['sampling'], [{'outcome': 'pass', 'candidates': 25, 'drawn': 5, 'models': 2, 'models_drawn': 2},
                                            {'outcome': 'fail', 'candidates': 30, 'drawn': 5, 'models': 1, 'models_drawn': 1}])
        self.assertEqual((data['schema_version'], data['kind'], data['experiment'], data['proxy'], data['seed'], data['size'], data['rubric_version']),
                         (1, 'proxy-calibration-report', 'summarization', 'proxy_pass_rate', 7, 10, 'toy-rubric-1'))
        for line in ('**9 of 55 distinct valid outputs were reviewed; every other output is still awaiting human review.** 1 of the 10 drawn outputs '
                     'have no complete review. Rubric version: `toy-rubric-1`.',
                     'An output on which the two verdicts differ counts as not agreed and is left out of the comparison with the proxy: 1 of the 9 '
                     'reviewed outputs. The comparison covers the other 8.',
                     '| Proxy: pass | 3 | 1 |', '| Proxy: fail | 1 | 3 |', "Raw agreement: 75.0% (6 of 8). Cohen's kappa: 0.500.",
                     '| A | 8 | 3 | 1 | 1 | 3 | 75.0% | 0.500 |', '| B | 8 | 3 | 2 | 1 | 2 | 62.5% | 0.250 |',
                     "Both reviewers judged 7 outputs and gave the same verdict on 6 of them. Raw agreement: 85.7%. Cohen's kappa: 0.720.",
                     '| pass | 25 | 5 | 2 | 2 |', '| fail | 30 | 5 | 1 | 1 |', '| pass | 9 | 0.33 | 0.67 |', '| fail | 7 | 0.71 | 1.43 |',
                     '10 of 55 distinct valid outputs were drawn, with seed 7 and a requested size of 10. Models with such outputs: 2. Models in the sample: 2.',
                     'The reviewer verdict is pass when the summary needs no correction.', 'The review was blind.', '<!-- Generated by the test -->'):
            self.assertIn(line, text)
        self.assertTrue(text.startswith('# Proxy calibration: summarization\n'))
        # The report does not decide: its last sentence hands the decision to the owner.
        self.assertTrue(text.endswith('\n## Decision\n\n' + pc.DECISION_SENTENCE + '\n'))
        self.assertIn('records keep, re-weight or demote for this proxy in catalog/proxy-calibration.json.', pc.DECISION_SENTENCE)

    def test_one_reviewer_and_the_reviewed_denominator(self):
        items = [item('pass', A=True)] * 12 + [item('pass', A=False)] * 3 + [item('fail', A=False)] * 9 + [item('fail', A=True)] * 6
        text, data = render(items, size=30, sampled_from=1204)
        self.assertIn('**30 of 1,204 distinct valid outputs were reviewed; every other output is still awaiting human review.** 0 of the 30 drawn', text)
        # 21 of 30 agree. The proxy passes 15 and the reviewer 18: expected agreement 0.5 * 0.6 + 0.5 * 0.4 = 0.5, kappa 0.4.
        self.assertEqual({key: data[key] for key in pc.FIGURES}, {'reviewed_items': 30, 'sampled_from': 1204, 'reviewers': 1, 'raw_agreement': 0.7, 'kappa': 0.4})
        self.assertEqual((data['confusion'], data['not_agreed_items'], data['compared_items'], data['between_reviewers']),
                         ({'pass_pass': 12, 'pass_fail': 3, 'fail_pass': 6, 'fail_fail': 9}, 0, 30, None))
        self.assertEqual(data['by_reviewer'], [{'reviewer': 'A', 'reviewed_items': 30, 'confusion': data['confusion'], 'raw_agreement': 0.7, 'kappa': 0.4}])
        self.assertIn('One reviewer judged the outputs. The comparison with the proxy covers the 30 reviewed outputs.', text)
        self.assertIn('One reviewer judged the outputs: no agreement between reviewers can be given.', text)
        self.assertNotIn('| A |', text)
        only_b, data = render([item('pass', B=True), item('fail')])      # the reviewers are those who judged a drawn output
        self.assertEqual((data['reviewers'], data['reviewed_items'], data['kappa']), (1, 1, None))
        self.assertIn("Raw agreement: 100.0% (1 of 1). Cohen's kappa: undefined.", only_b)
        _, split = render([item('pass', A=True, B=False)])      # every reviewed output is disputed: nothing is compared
        self.assertEqual((split['reviewed_items'], split['compared_items'], split['raw_agreement'], split['kappa']), (1, 0, None, None))

    def test_no_model_name_stands_in_a_report_and_extras_are_kept(self):
        text, data = render(self.TWO, notes=['A note of the experiment.'], extra={'suite_sha256': 'a' * 64})
        for name in ('gemma-test-9b', 'muse-test-30b', 'idle-test-4b'):
            self.assertNotIn(name, text)
            self.assertNotIn(name, json.dumps(data))
        self.assertIn('\n## Notes\n\nA note of the experiment.\n\n## Decision\n', text)
        self.assertEqual(data['suite_sha256'], 'a' * 64)
        self.assertNotIn('## Notes', render(self.TWO)[0])
        self.assertNotIn('## Rubric means', render(self.TWO, measures=())[0])
        with self.assertRaisesRegex(ValueError, 'A report key is given twice: kappa'):
            render(self.TWO, extra={'kappa': 1})

    def test_a_report_needs_a_review_and_takes_two_reviewers_at_most(self):
        with self.assertRaisesRegex(ValueError, 'No drawn output has a complete review'):
            render([item('pass'), item('fail')])
        with self.assertRaisesRegex(ValueError, 'A proxy calibration compares at most two reviewers'):
            render([item('pass', A=True, B=True, C=True)])

    def test_the_written_twin_holds_the_figures_that_the_catalog_copies(self):
        text, data = render(self.TWO)
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'experiments/summarization').mkdir(parents=True)
            page, twin = pc.write_report(root / pc.REPORTS, 'summarization', text, data)
            self.assertEqual((page, twin), (root / REPORT, root / TWIN))
            self.assertEqual((page.read_bytes(), json.loads(twin.read_bytes())), (text.encode('utf-8'), data))
            self.assertNotIn(b'\r', page.read_bytes() + twin.read_bytes())
            self.assertTrue(twin.read_bytes().endswith(b'}\n'))
            entry = decided(**{key: data[key] for key in pc.FIGURES})      # the owner copies the five figures from the twin
            pc.validate(document(entry))
            self.assertEqual(pc.check(root, [entry]), [])
            self.assertEqual(pc.check(root, [{**entry, 'raw_agreement': 0.8}]), [f'summarization: raw_agreement is 0.8 in the catalog and 0.75 in {TWIN}'])


def bundle(root, experiment, publication):
    """A published bundle as the index reads it, with one job."""
    dest = root / 'docs/results' / experiment / publication
    dest.mkdir(parents=True)
    job = {'job_id': publication + '-job', 'mode': 'category-smoke', 'case_id': 'toy', 'hardware_config_id': 'toy-host',
           'hardware': {'os_id': 'ubuntu-26.04-native'}, 'parameters': {'config': {'platform': 'ollama', 'model_id': 'toy-model'}}}
    (dest / 'README.md').write_text('# report\n', encoding='utf-8', newline='\n')
    (dest / 'manifest.json').write_text(json.dumps({
        'experiment_id': experiment, 'publication_id': publication, 'campaign_id': 'fixture', 'created_utc': '2026-11-08T14:06:51+00:00',
        'status': 'complete', 'synthetic': False, 'coverage': [{'job_id': job['job_id'], 'status': 'succeeded'}]}), encoding='utf-8')
    (dest / 'resolved-config.json').write_text(json.dumps({'jobs': [job]}), encoding='utf-8')
    (dest / 'summary.json').write_text('[]', encoding='utf-8')


def blob(data):
    """The Git blob ID of file content, as `git ls-tree` gives it for a committed file."""
    return hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest()


class PublishedFolderTests(unittest.TestCase):
    """docs/results/proxy-calibration holds two flat files per experiment. It is no experiment, no bundle and no problem."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()

    def publish(self):
        return pc.write_report(self.root / pc.REPORTS, 'summarization', '# Proxy calibration: summarization\n', {'experiment': 'summarization'})

    def test_the_index_reads_no_job_and_no_report_from_the_folder(self):
        bundle(self.root, 'model-offloading', 'campaign-a-offload')
        bundle(self.root, 'summarization', 'campaign-b-summarization')

        def jobs():
            return [(record['experiment'], record['publication'], record['job_id'], record['report']) for record in collect(self.root)]
        before, table = jobs(), listing(self.root)
        self.assertEqual(sorted(record[0] for record in before), ['model-offloading', 'summarization'])
        page, twin = self.publish()
        self.assertEqual((jobs(), listing(self.root)), (before, table))
        self.assertNotIn('proxy-calibration', table)
        self.assertTrue(page.is_file() and twin.is_file())

    def verified(self):
        """The verifier's result for the files of the temporary root, taken as the committed tree."""
        ledger = self.root / integrity.COMPATIBILITY_FILE
        ledger.parent.mkdir(parents=True, exist_ok=True)
        ledger.write_bytes(b'{"manifests": {}}')
        tree = {path.relative_to(self.root).as_posix(): ('100644', blob(path.read_bytes()))
                for path in sorted((self.root / 'docs/results').rglob('*')) if path.is_file()}
        with patch.object(integrity, 'COMPATIBILITY_SHA256', hashlib.sha256(ledger.read_bytes()).hexdigest()), \
                patch.object(integrity, '_tree', return_value=tree):
            return integrity.verify_results(self.root)

    def test_the_verifier_takes_the_two_flat_files_for_no_bundle(self):
        folder = self.root / 'docs/results/toy/run'
        folder.mkdir(parents=True)
        (folder / 'README.md').write_bytes(b'new report\n')
        manifest = {'files': {'docs/results/toy/run/README.md': hashlib.sha256(b'new report\n').hexdigest()}}
        manifest['report_fingerprint'] = digest(manifest)
        (folder / 'manifest.json').write_bytes(json.dumps(manifest).encode('utf-8'))
        (self.root / 'docs/results/README.md').write_bytes(b'# Results\n')
        expected = {'bundles': 1, 'files': 1, 'exact': 1, 'historical_crlf_files': 0, 'affected_historical_bundles': 0}
        self.assertEqual(self.verified(), expected)
        self.publish()
        self.assertEqual(self.verified(), expected)      # two tracked files more, and the same single bundle
        # A file one folder deeper would be part of a bundle without a manifest: a report stays two flat files.
        nested = self.root / pc.REPORTS / 'summarization' / 'figures.json'
        nested.parent.mkdir()
        nested.write_bytes(b'{}\n')
        with self.assertRaisesRegex(ValueError, 'Missing manifest: docs/results/proxy-calibration/summarization/manifest.json'):
            self.verified()

    def test_a_report_path_has_fewer_parts_than_a_file_of_a_bundle(self):
        for experiment in ('summarization', 'legal-models'):
            path = Path(pc.report_path(experiment))
            self.assertEqual((path.parts[:3], len(path.parts), re.fullmatch(r'[a-z-]+\.md', path.name) is not None),
                             (('docs', 'results', 'proxy-calibration'), 4, True))


if __name__ == '__main__':
    unittest.main()
