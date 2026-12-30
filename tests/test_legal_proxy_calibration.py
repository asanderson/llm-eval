"""Proxy calibration of the legal models experiment: the plan of a blind sample over review packets and the report that
compares the deterministic verdict with the reviews.

Every key, score-detail record and review here is built by hand, in the shape of the grading tests. No model ran, no
matter of a suite is used and no review was done: the figures say nothing about any model."""
import contextlib
import hashlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from llm_eval import proxy_calibration
from llm_eval.common import read_json, write_json
from llm_eval.experiments.legal_models import contracts, fixture, grading
from llm_eval.experiments.legal_models import proxy_calibration as legal

try:      # the campaign fixtures of the workflow tests: a real inference attempt with its output manifest
    import test_legal_workflow as workflow_tests
except ImportError:
    from tests import test_legal_workflow as workflow_tests

ROOT = Path(__file__).resolve().parents[1]
ARM = 'lexical-eligible'
ONE, TWO = 'model-one', 'model-two'
TOKEN_A, TOKEN_B = '0123456789abcdef0123456789abcdef', 'fedcba9876543210fedcba9876543210'
RUBRIC = 'toy-rubric-1'
PASS = {dimension: 'pass' for dimension in grading.PENDING_DIMENSIONS}


def detail(matter, arm=ARM, passed=True, errors=(), verifier=(), grading_status='scored'):
    """A hand-built score-detail record: every criterion `passed`, the grader's error codes and the verifier's codes."""
    value = passed if grading_status == 'scored' else None
    return {'matter_id': matter, 'family_id': 'fx', 'arm': arm, 'repetition': 0, 'status': 'ok', 'grading_status': grading_status,
            'criteria': {name: value for name in fixture.CRITERIA}, 'errors': [{'code': code, 'critical': code in grading.CRITICAL} for code in errors],
            'pending_dimensions': list(grading.PENDING_DIMENSIONS), 'reviewed_dimensions': {}, 'adjudicated': [], 'dismissed': [],
            'verifier_codes': list(verifier), 'gold_recommendation': 'charge', 'choice': 'charge', 'author_choice': 'charge', 'complete': True}


# The records of two output manifests. m1 to m4 and n1 to n4 are the candidates on the retrieved-context arm.
DETAILS = {ONE: [detail('m1'), detail('m2', errors=['false_charge']), detail('m3', passed=False), detail('m4', verifier=['quote_mismatch']),
                 detail('m5', arm='no-context'), detail('m6', grading_status='pending')],
           TWO: [detail('n1'), detail('n2'), detail('n3', passed=False), detail('n4')]}
PROXY_PASSES = {'m1', 'm5', 'n1', 'n2', 'n4'}


def key_table(name, records, offset):
    """The review key of the packet of one output manifest, as `grading packet` writes it."""
    return {'schema_version': 1, 'kind': 'legal-review-key', 'packet_sha256': hashlib.sha256((name + ' packet').encode()).hexdigest(),
            'output_manifest_sha256': hashlib.sha256((name + ' manifest').encode()).hexdigest(), 'order_seed': 1,
            'items': [{'item_id': f'{offset + index:016x}', 'matter_id': record['matter_id'], 'arm': record['arm'], 'repetition': 0}
                      for index, record in enumerate(records)]}


KEYS = {ONE: key_table(ONE, DETAILS[ONE], 0x10), TWO: key_table(TWO, DETAILS[TWO], 0x20)}
ITEM = {record['matter_id']: item['item_id'] for name in KEYS for record, item in zip(DETAILS[name], KEYS[name]['items'])}


def sources():
    return {name: (KEYS[name], {(record['matter_id'], record['arm'], 0): record for record in DETAILS[name]}) for name in (ONE, TWO)}


def graded(name, rubric=RUBRIC, lock='a' * 64):
    """The records of a manifest as `read_details` gives them: with the rubric version and the lock digest of their suite."""
    records = legal.Details(sources()[name][1])
    records.rubric_version, records.suite_lock_sha256 = rubric, lock
    return records


def review_file(name, judged, token=TOKEN_A, **changes):
    """A review file of the packet of `name`. `judged` maps a matter to (verdict by dimension, {critical code: upheld})."""
    return {'schema_version': 1, 'kind': 'legal-review', 'reviewer': {'kind': 'human', 'reviewer_token': token, 'blind': True, 'prompt_version': None},
            'rubric_version': RUBRIC, 'packet_sha256': KEYS[name]['packet_sha256'],
            'verdicts': [{'item_id': ITEM[matter], 'dimension': dimension, 'verdict': verdict, 'critical': False}
                         for matter, (verdicts, _) in judged.items() for dimension, verdict in verdicts.items()],
            'adjudications': [{'item_id': ITEM[matter], 'code': code, 'upheld': upheld}
                              for matter, (_, codes) in judged.items() for code, upheld in codes.items()], **changes}


# Reviewer A: complete on seven outputs, and three of the four dimensions on n4.
A_ONE = {'m1': (PASS, {}), 'm2': (PASS, {'false_charge': False}), 'm3': ({**PASS, 'sufficiency': 'fail'}, {}), 'm4': (PASS, {'quote_mismatch': True})}
A_TWO = {'n1': (PASS, {}), 'n2': ({**PASS, 'semantic_entailment': 'fail'}, {}), 'n3': (PASS, {}),
         'n4': ({'semantic_entailment': 'pass', 'admissibility': 'fail', 'defense_arguments': 'pass'}, {})}
# Reviewer B: the first packet, where B upholds the code that A dismissed, and n4 of the second.
B_ONE = {**A_ONE, 'm2': (PASS, {'false_charge': True})}
B_TWO = {'n4': (PASS, {})}


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.key_paths = {}
        for name in (ONE, TWO):
            self.key_paths[name] = self.root / 'keys' / (name + '.json')
            write_json(self.key_paths[name], KEYS[name])
        # The command grades the outputs of a manifest itself (RegradeTests). Here that step gives the hand-built records.
        self.manifest_paths = {name: self.root / 'attempts' / name / 'local' / 'output-manifest.json' for name in (ONE, TWO)}

    def grading_step(self):
        by_path = {str(path): name for name, path in self.manifest_paths.items()}
        return patch.object(legal, 'read_details', side_effect=lambda manifest, key, lock=None: graded(by_path[str(manifest)]))

    def loaded(self, name, judged, token=TOKEN_A, **changes):
        path = self.root / 'reviews' / f'{name}-{token[:4]}.json'
        write_json(path, review_file(name, judged, token, **changes))
        return grading.load_review(path, self.key_paths[name])

    def drawn(self, size=8, arms=(ARM,)):
        return legal.plan(sources(), size, 7, arms=set(arms) if arms else None)

    def run_main(self, *argv):
        out = io.StringIO()
        with self.grading_step(), contextlib.redirect_stdout(out):
            code = legal.main([str(value) for value in argv])
        return code, out.getvalue()

    def named(self, option, paths):
        return [word for name, path in paths.items() for word in (option, f'{name}={path}')]


class VerdictTests(Base):
    def test_the_proxy_is_the_deterministic_verdict_of_the_scorer(self):
        records = {record['matter_id']: record for name in DETAILS for record in DETAILS[name] if record['grading_status'] == 'scored'}
        self.assertEqual({matter for matter, record in records.items() if legal.proxy_pass(record)}, PROXY_PASSES)
        self.assertEqual({matter: legal.critical(record) for matter, record in records.items() if legal.critical(record)},
                         {'m2': ['false_charge'], 'm4': ['quote_mismatch']})
        # It is what `grading.aggregate` counts as all_pass_deterministic over the records of an arm, without a review.
        arm = [record for record in DETAILS[ONE] if record['arm'] == ARM and record['grading_status'] == 'scored']
        self.assertEqual((sum(legal.proxy_pass(record) for record in arm), len(arm)), (1, 4))
        self.assertEqual(grading.aggregate(arm)['all_pass_deterministic'], {'value': 0.25, 'n': 4, 'missing': 0})
        # A review changes nothing of the proxy: a dismissed code and a failed dimension leave the deterministic verdict.
        reviewed = {**records['m2'], 'reviewed_dimensions': dict(PASS), 'adjudicated': ['false_charge'], 'dismissed': ['false_charge']}
        self.assertEqual((legal.proxy_pass(reviewed), legal.critical(reviewed), grading.all_pass(reviewed)), (False, ['false_charge'], True))
        self.assertEqual(legal.proxy_pass({**records['m1'], 'reviewed_dimensions': {**PASS, 'sufficiency': 'fail'}}), True)

    def test_the_reviewer_verdict_needs_a_complete_review_and_is_the_reviewed_pass_without_the_criteria(self):
        records = {record['matter_id']: record for name in DETAILS for record in DETAILS[name]}
        upheld, dismissed = {'verdicts': dict(PASS), 'adjudications': {'false_charge': True}}, {'verdicts': dict(PASS), 'adjudications': {'false_charge': False}}
        clean = {'verdicts': dict(PASS), 'adjudications': {}}
        self.assertEqual([legal.reviewer_verdict(records['m2'], judged) for judged in (dismissed, upheld)], [True, False])
        self.assertEqual(legal.reviewer_verdict(records['m1'], clean), True)
        self.assertEqual(legal.reviewer_verdict(records['m1'], {'verdicts': {**PASS, 'admissibility': 'fail'}, 'adjudications': {}}), False)
        # Not complete: a dimension without a verdict, a critical code without an adjudication, or no review at all.
        partial = {'verdicts': {'sufficiency': 'pass'}, 'adjudications': {}}
        for record, judged in ((records['m1'], partial), (records['m2'], clean), (records['m1'], {'verdicts': {}, 'adjudications': {}}), (records['m1'], None)):
            self.assertIsNone(legal.reviewer_verdict(record, judged))
        # For a record whose criteria pass, the verdict is the pass of all_pass_reviewed.
        for judged, expected in ((dismissed, 1.0), (upheld, 0.0)):
            scored = {**records['m2'], 'reviewed_dimensions': judged['verdicts'], 'adjudicated': ['false_charge'],
                      'dismissed': [code for code, kept in judged['adjudications'].items() if not kept]}
            self.assertEqual(grading.aggregate([scored])['all_pass_reviewed']['value'], expected)
            self.assertEqual(float(legal.reviewer_verdict(records['m2'], judged)), expected)
        # The criteria are the part of the proxy: a reviewer can pass an output that a criterion fails.
        failed = {**records['m3'], 'reviewed_dimensions': dict(PASS)}
        self.assertEqual((legal.reviewer_verdict(records['m3'], clean), grading.aggregate([failed])['all_pass_reviewed']['value']), (True, 0.0))


class PlanTests(Base):
    def test_the_plan_draws_from_the_scored_items_of_the_named_arms(self):
        plan = self.drawn()
        self.assertEqual((plan['schema_version'], plan['kind'], plan['seed'], plan['size'], plan['arms'], plan['sampled_from'], plan['unscored']),
                         (1, 'legal-proxy-calibration-plan', 7, 8, [ARM], 8, 1))
        self.assertEqual([(row['outcome'], row['model'], row['candidates'], row['drawn']) for row in plan['sampling']],
                         [('fail', ONE, 3, 3), ('fail', TWO, 1, 1), ('pass', ONE, 1, 1), ('pass', TWO, 3, 3)])
        self.assertEqual(plan['packets'], [
            {'name': ONE, 'packet_sha256': KEYS[ONE]['packet_sha256'], 'output_manifest_sha256': KEYS[ONE]['output_manifest_sha256'],
             'item_ids': [ITEM[matter] for matter in ('m1', 'm2', 'm3', 'm4')]},      # in the order of the packet; no other arm, no unscored item
            {'name': TWO, 'packet_sha256': KEYS[TWO]['packet_sha256'], 'output_manifest_sha256': KEYS[TWO]['output_manifest_sha256'],
             'item_ids': [ITEM[matter] for matter in ('n1', 'n2', 'n3', 'n4')]}])
        self.assertEqual(self.drawn(), plan)      # the same seed gives the same plan
        small = self.drawn(size=4)      # two of each verdict, one of each model
        self.assertEqual([row['drawn'] for row in small['sampling']], [1, 1, 1, 1])
        self.assertEqual(sum(len(packet['item_ids']) for packet in small['packets']), 4)
        every = self.drawn(arms=None)      # every arm of the packets: the passing output of the other arm is a candidate too
        self.assertEqual((every['arms'], every['sampled_from'], every['unscored']), (None, 9, 1))
        self.assertIn(ITEM['m5'], every['packets'][0]['item_ids'])
        self.assertNotIn(ITEM['m6'], every['packets'][0]['item_ids'])

    def test_the_worklist_for_the_reviewers_names_no_model_and_no_verdict(self):
        plan = self.drawn()
        worklist = legal.worklist(plan)
        self.assertEqual((worklist['schema_version'], worklist['kind']), (1, 'legal-proxy-calibration-worklist'))
        self.assertEqual(worklist['packets'], sorted(({'packet_sha256': packet['packet_sha256'], 'item_ids': packet['item_ids']} for packet in plan['packets']),
                                                     key=lambda packet: packet['packet_sha256']))
        text = json.dumps(worklist)
        for hidden in (ONE, TWO, 'pass', 'fail', 'candidates', 'manifest', 'name'):
            self.assertNotIn(hidden, text)
        nothing = legal.worklist({**plan, 'packets': [{**plan['packets'][0], 'item_ids': []}, plan['packets'][1]]})
        self.assertEqual([packet['packet_sha256'] for packet in nothing['packets']], [KEYS[TWO]['packet_sha256']])      # a packet without work is left out

    def test_sources_that_do_not_fit_are_refused(self):
        found = sources()
        with self.assertRaisesRegex(ValueError, 'Score detail has no record of a packet item'):
            legal.plan({ONE: (KEYS[ONE], {})}, 4, 7)
        with self.assertRaisesRegex(ValueError, 'Two manifests name one packet'):
            legal.plan({ONE: found[ONE], 'again': found[ONE]}, 4, 7)
        twice = {**KEYS[ONE], 'packet_sha256': 'c' * 64}      # a second packet of the same output manifest
        with self.assertRaisesRegex(ValueError, '^Two names for one output manifest$'):
            legal.plan({ONE: found[ONE], 'again': (twice, found[ONE][1])}, 4, 7)
        # The plan does not depend on the order in which the manifests are named.
        self.assertEqual(legal.plan(dict(reversed(list(found.items()))), 8, 7, arms={ARM}), self.drawn())
        self.assertEqual(legal.plan(dict(reversed(list(found.items()))), 4, 7, arms={ARM}), self.drawn(size=4))
        pending = {**KEYS[ONE], 'items': [item for item in KEYS[ONE]['items'] if item['matter_id'] == 'm6']}      # no grader entry
        with self.assertRaisesRegex(ValueError, 'No candidate: no packet item has a scored record'):
            legal.plan({ONE: (pending, found[ONE][1])}, 4, 7, arms={ARM})
        self.assertEqual(legal.read_key(self.key_paths[ONE]), KEYS[ONE])
        # An arm that no packet item has would be printed in the report as an arm of the sample: free text of the operator.
        with self.assertRaisesRegex(ValueError, r'^No packet item has the arm: gemma \(ollama\), hybrid$'):
            legal.plan(found, 4, 7, arms={ARM, 'hybrid', 'gemma (ollama)'})
        # One rubric version holds every review of a sample, so its manifests are of one suite.
        with self.assertRaisesRegex(ValueError, '^A sample is drawn from the manifests of one suite$'):
            legal.plan({ONE: (KEYS[ONE], graded(ONE)), TWO: (KEYS[TWO], graded(TWO, lock='b' * 64))}, 4, 7)
        self.assertEqual(legal.plan({name: (KEYS[name], graded(name)) for name in (ONE, TWO)}, 8, 7, arms={ARM}), self.drawn())
        for message, change in (('Not a review key v1', {'kind': 'legal-review'}), ('Malformed review key', {'items': {}}),
                                ('Review key repeats an item', {'items': KEYS[ONE]['items'][:1] * 2}),
                                ('Malformed review key', {'order_seed': 'x'}), ('Malformed review key', {'packet_sha256': 'not a digest'}),
                                ('Malformed review key item', {'items': [{**KEYS[ONE]['items'][0], 'item_id': 'item-1'}]}),
                                ('Malformed review key item', {'items': [{**KEYS[ONE]['items'][0], 'repetition': -1}]}),
                                ('Malformed review key item', {'items': [{**KEYS[ONE]['items'][0], 'repetition': '0'}]})):
            write_json(self.root / 'broken-key.json', {**KEYS[ONE], **change})
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, '^' + message + '$'):
                legal.read_key(self.root / 'broken-key.json')


class ReportTests(Base):
    def two_reviewers(self):
        return {ONE: [self.loaded(ONE, A_ONE), self.loaded(ONE, B_ONE, TOKEN_B)], TWO: [self.loaded(TWO, A_TWO), self.loaded(TWO, B_TWO, TOKEN_B)]}

    def test_one_reviewer(self):
        text, data = legal.report(self.drawn(), sources(), {ONE: [self.loaded(ONE, A_ONE)], TWO: [self.loaded(TWO, A_TWO)]})
        # Seven outputs have a complete review. The proxy passes m1, n1, n2; the reviewer passes m1, m2, n1, n3.
        self.assertEqual({key: data[key] for key in proxy_calibration.FIGURES},
                         {'reviewed_items': 7, 'sampled_from': 8, 'reviewers': 1, 'raw_agreement': 0.571429, 'kappa': 0.16})
        self.assertEqual((data['confusion'], data['sampled_items'], data['compared_items'], data['between_reviewers']),
                         ({'pass_pass': 2, 'pass_fail': 1, 'fail_pass': 2, 'fail_fail': 2}, 8, 7, None))
        self.assertEqual((data['experiment'], data['proxy'], data['rubric_version'], data['seed'], data['size'], data['arms'], data['unscored_items']),
                         ('legal-models', 'all_pass_deterministic', RUBRIC, 7, 8, [ARM], 1))
        self.assertNotIn('dimension_agreement', data)
        self.assertEqual(data['sampling'], [{'outcome': 'pass', 'candidates': 4, 'drawn': 4, 'models': 2, 'models_drawn': 2},
                                            {'outcome': 'fail', 'candidates': 4, 'drawn': 4, 'models': 2, 'models_drawn': 2}])
        for line in ('**7 of 8 valid outputs with a scored record were reviewed; every other output is still awaiting human review.** 1 of the 8 drawn '
                     'outputs have no complete review. Rubric version: `toy-rubric-1`.',
                     '| Proxy: pass | 2 | 1 |', '| Proxy: fail | 2 | 2 |', "Raw agreement: 57.1% (4 of 7). Cohen's kappa: 0.160.",
                     legal.VERDICT_RULE, legal.BLIND, legal.CONSENT, 'Arms of the sample: lexical-eligible. 1 packet items have no scored record and are no candidates.',
                     '| Proxy outcome | Judgments | Failed dimensions | Upheld critical codes |'):
            self.assertIn(line, text)
        for limit in ('It was not blind to the proxy: the packet shows the critical codes of each output',
                      'an output with a critical code is a fail of the proxy',
                      'a reviewer who used them could recompute the whole deterministic verdict',
                      'A reviewer may also guess the arm of an output from its content.'):
            self.assertIn(limit, legal.BLIND)
        self.assertNotIn('blind to the model, the arm', legal.BLIND)
        self.assertTrue(text.endswith('\n## Decision\n\n' + proxy_calibration.DECISION_SENTENCE + '\n'))

    def test_two_reviewers_and_their_agreement_by_item_and_by_dimension(self):
        text, data = legal.report(self.drawn(), sources(), self.two_reviewers())
        # All eight are reviewed. A and B differ on m2, which is left out: seven are compared with the proxy.
        self.assertEqual({key: data[key] for key in proxy_calibration.FIGURES},
                         {'reviewed_items': 8, 'sampled_from': 8, 'reviewers': 2, 'raw_agreement': 0.714286, 'kappa': 0.416667})
        self.assertEqual((data['confusion'], data['not_agreed_items'], data['compared_items']),
                         ({'pass_pass': 3, 'pass_fail': 1, 'fail_pass': 1, 'fail_fail': 2}, 1, 7))
        self.assertEqual([(row['reviewer'], row['reviewed_items'], row['raw_agreement'], row['kappa']) for row in data['by_reviewer']],
                         [('A', 7, 0.571429, 0.16), ('B', 5, 1.0, 1.0)])
        self.assertEqual(data['between_reviewers'], {'items': 4, 'agreed': 3, 'raw_agreement': 0.75, 'kappa': 0.5})
        # Single verdicts, through grading.agreement per packet: 16 in the first packet, all equal, and 3 on n4, of which 2 are equal.
        self.assertEqual(data['dimension_agreement'], {'verdicts': 19, 'agreed': 18, 'raw_agreement': 0.947368, 'kappa': 0.641509,
                                                       'critical_disagreements': 0, 'adjudication_disagreements': 1})
        self.assertEqual(data['measures'], [
            {'outcome': 'pass', 'judgments': 5, 'means': {'failed_dimensions': 0.2, 'upheld_critical_codes': 0.0}},
            {'outcome': 'fail', 'judgments': 7, 'means': {'failed_dimensions': 0.285714, 'upheld_critical_codes': 0.428571}}])
        for line in ('**8 of 8 valid outputs with a scored record were reviewed; every other output is still awaiting human review.**',
                     'An output on which the two verdicts differ counts as not agreed and is left out of the comparison with the proxy: 1 of the 8 '
                     'reviewed outputs. The comparison covers the other 7.',
                     "Both reviewers judged 4 outputs and gave the same verdict on 3 of them. Raw agreement: 75.0%. Cohen's kappa: 0.500.",
                     'On single dimension verdicts of the drawn outputs the two reviewers gave 19 verdicts on the same output and dimension, '
                     "and agree on 18 of them (`grading.agreement` per packet over the drawn outputs, added up): raw agreement 94.7%, Cohen's kappa 0.642. "
                     'They differ on the critical flag of 0 verdicts and on 1 adjudications of a critical code.',
                     '| pass | 5 | 0.20 | 0.00 |', '| fail | 7 | 0.29 | 0.43 |'):
            self.assertIn(line, text)

    def test_the_agreement_by_dimension_covers_the_drawn_outputs_only(self):
        plan = self.drawn()
        first = plan['packets'][0]
        self.assertEqual((first['name'], len(first['item_ids'])), (ONE, 4))
        # Both reviewers judged all four outputs of the first packet. A plan that drew two of them counts those two.
        first['item_ids'] = [item for item in first['item_ids'] if item in (ITEM['m1'], ITEM['m2'])]
        _, data = legal.report(plan, sources(), self.two_reviewers())
        found = data['dimension_agreement']
        self.assertEqual((found['verdicts'], found['agreed'], found['adjudication_disagreements']), (11, 10, 1))
        first['item_ids'] = [ITEM['m1']]      # without the output whose critical code the two adjudicate differently
        found = legal.report(plan, sources(), self.two_reviewers())[1]['dimension_agreement']
        self.assertEqual((found['verdicts'], found['agreed'], found['adjudication_disagreements']), (7, 6, 0))

    def test_no_model_name_no_token_and_no_matter_stands_in_the_report(self):
        text, data = legal.report(self.drawn(), sources(), self.two_reviewers())
        for hidden in (ONE, TWO, TOKEN_A, TOKEN_B, *ITEM.values(), *(KEYS[name][key] for name in KEYS for key in ('packet_sha256', 'output_manifest_sha256')),
                       'false_charge', 'quote_mismatch'):
            self.assertNotIn(hidden, text)
            self.assertNotIn(hidden, json.dumps(data))
        for matter in ITEM:
            self.assertNotRegex(text, r'\b' + matter + r'\b')

    def test_reviews_that_do_not_fit_the_plan_are_refused(self):
        plan, found = self.drawn(), sources()
        judge = self.loaded(ONE, A_ONE, reviewer={'kind': 'judge', 'reviewer_token': TOKEN_A, 'blind': True, 'prompt_version': 'judge-prompt-1'})
        third = self.loaded(TWO, A_TWO, 'a' * 32)
        other_rubric = self.loaded(TWO, A_TWO, rubric_version='toy-rubric-2')
        cases = (({ONE: [judge]}, 'A proxy calibration report takes blind human reviews'),
                 ({ONE: [self.loaded(ONE, A_ONE)] * 2}, 'Two reviews of one packet by one reviewer: model-one'),
                 ({TWO: [self.loaded(ONE, A_ONE)]}, 'Review belongs to another packet than the plan names: model-two'),
                 ({ONE: [self.loaded(ONE, A_ONE), self.loaded(ONE, B_ONE, TOKEN_B)], TWO: [third]}, 'A proxy calibration compares at most two reviewers'),
                 ({ONE: [self.loaded(ONE, A_ONE)], TWO: [other_rubric]}, 'The reviews belong to different rubric versions'),
                 ({'elsewhere': [self.loaded(ONE, A_ONE)]}, 'A review names a manifest that the plan does not hold'),
                 ({}, 'No drawn output has a complete review'))
        for reviews, message in cases:
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, '^' + message + '$'):
                legal.report(plan, found, reviews)
        swapped = {ONE: (KEYS[TWO], found[TWO][1]), TWO: found[TWO]}
        with self.assertRaisesRegex(ValueError, 'The plan names another packet for model-one'):
            legal.report(plan, swapped, {})
        # No free text of a hand-filled review reaches the report, and a review is held to the rubric of the scored suite.
        with self.assertRaisesRegex(ValueError, '^rubric_version must be a version string$'):
            legal.report(plan, found, {ONE: [self.loaded(ONE, A_ONE, rubric_version='v1 reviewed by a named person')]})
        bound = {name: (key, graded(name)) for name, (key, _) in found.items()}
        with self.assertRaisesRegex(ValueError, '^Review belongs to another rubric version$'):
            legal.report(plan, bound, {ONE: [self.loaded(ONE, A_ONE, rubric_version='toy-rubric-2')]})
        reviews = {ONE: [self.loaded(ONE, A_ONE)], TWO: [self.loaded(TWO, A_TWO)]}
        self.assertEqual(legal.report(plan, bound, reviews), legal.report(plan, found, reviews))
        with self.assertRaisesRegex(ValueError, 'The plan names an item that the key or the score detail does not hold'):
            legal.report(plan, {ONE: (KEYS[ONE], {}), TWO: found[TWO]}, {})
        with self.assertRaisesRegex(ValueError, '^The plan names an arm that no packet item has$'):
            legal.report({**plan, 'arms': [ARM, 'gemma']}, found, reviews)
        absent = {**A_ONE, 'm1': (PASS, {'false_charge': True})}      # m1 has no critical code to adjudicate
        with self.assertRaisesRegex(ValueError, '^Review adjudicates a critical code absent from the packet item$'):
            legal.report(plan, found, {ONE: [self.loaded(ONE, absent)]})
        # A reviewer without a complete review of a drawn output is no second reviewer of the report.
        three = {matter: ({dimension: verdict for dimension, verdict in verdicts.items() if dimension != 'sufficiency'}, codes)
                 for matter, (verdicts, codes) in A_ONE.items()}
        text, data = legal.report(plan, found, {ONE: [self.loaded(ONE, A_ONE), self.loaded(ONE, three, TOKEN_B)], TWO: [self.loaded(TWO, A_TWO)]})
        self.assertEqual((data['reviewers'], 'dimension_agreement' in data, 'On single dimension verdicts' in text), (1, False, False))


class CommandTests(Base):
    def plan_arguments(self, output):
        return ['plan', *self.named('--manifest', self.key_paths), *self.named('--output-manifest', self.manifest_paths), '--arm', ARM,
                '--output', output, '--seed', 7, '--size', 8]

    def report_arguments(self, plan, output, reviews):
        return ['report', '--plan', plan, *self.named('--manifest', self.key_paths), *self.named('--output-manifest', self.manifest_paths),
                *(word for name, paths in reviews.items() for path in paths for word in ('--review', f'{name}={path}')), '--output', output]

    def filled(self):
        reviews = {}
        for name, judged, token in ((ONE, A_ONE, TOKEN_A), (ONE, B_ONE, TOKEN_B), (TWO, A_TWO, TOKEN_A), (TWO, B_TWO, TOKEN_B)):
            path = self.root / 'filled' / f'{name}-{token[:4]}.json'
            write_json(path, review_file(name, judged, token))
            reviews.setdefault(name, []).append(path)
        return reviews

    def test_plan_and_report_through_the_command(self):
        private = self.root / 'private'
        code, out = self.run_main(*self.plan_arguments(private))
        self.assertEqual((code, out), (0, 'Drew 8 of 8 outputs. Give the reviewers worklist.json and keep plan.json private.\n'))
        self.assertEqual(sorted(path.name for path in private.iterdir()), ['plan.json', 'worklist.json'])
        plan = read_json(private / 'plan.json')
        self.assertEqual(plan, self.drawn())
        self.assertEqual((legal.read_plan(private / 'plan.json'), read_json(private / 'worklist.json')), (plan, legal.worklist(plan)))
        with self.assertRaisesRegex(ValueError, 'The output directory holds a plan: a drawn sample is not overwritten'):
            self.run_main(*self.plan_arguments(private))
        reviews = self.filled()
        output = self.root / 'calibration'
        code, out = self.run_main(*self.report_arguments(private / 'plan.json', output, reviews))
        self.assertEqual((code, out), (0, 'Wrote legal-models.md and legal-models.json. A legal report is published only with the written consent of '
                                          'the repository owner.\n'))
        self.assertEqual(sorted(path.name for path in output.iterdir()), ['legal-models.json', 'legal-models.md'])
        data = read_json(output / 'legal-models.json')
        self.assertEqual(((output / 'legal-models.md').read_bytes().decode('utf-8'), data),
                         legal.report(plan, sources(), {name: [grading.load_review(path, self.key_paths[name]) for path in paths] for name, paths in reviews.items()}))
        self.assertNotIn(b'\r', (output / 'legal-models.md').read_bytes() + (output / 'legal-models.json').read_bytes())
        # The twin holds the five figures of a catalog entry. Copied into a checkout by the owner, it satisfies the check.
        checkout = self.root / 'checkout'
        (checkout / 'experiments/legal-models').mkdir(parents=True)
        proxy_calibration.write_report(checkout / proxy_calibration.REPORTS, 'legal-models', (output / 'legal-models.md').read_text(encoding='utf-8'), data)
        entry = {'experiment': 'legal-models', 'proxy': 'all_pass_deterministic', 'metric': 'All checks passed', 'status': 'keep',
                 'decided_on': '2027-02-01', 'report': 'docs/results/proxy-calibration/legal-models.md', **{key: data[key] for key in proxy_calibration.FIGURES}}
        proxy_calibration.validate({'schema_version': 1, 'proxies': [entry]})
        self.assertEqual(proxy_calibration.check(checkout, [entry]), [])
        # A report that exists is kept. --replace writes the new one, here of reviewer A alone.
        before = (output / 'legal-models.json').read_bytes()
        alone = {name: paths[:1] for name, paths in reviews.items()}
        with self.assertRaisesRegex(ValueError, r'^A report exists \(legal-models.md, legal-models.json\): it is not overwritten; pass --replace to replace it$'):
            self.run_main(*self.report_arguments(private / 'plan.json', output, alone))
        self.assertEqual((output / 'legal-models.json').read_bytes(), before)
        self.assertEqual(self.run_main(*self.report_arguments(private / 'plan.json', output, alone), '--replace')[0], 0)
        self.assertEqual(read_json(output / 'legal-models.json')['reviewers'], 1)
        self.assertEqual(sorted(path.name for path in output.iterdir()), ['legal-models.json', 'legal-models.md'])      # no temporary file stays
        (output / 'legal-models.json').unlink()      # one of the two files is a report too
        with self.assertRaisesRegex(ValueError, r'^A report exists \(legal-models.md\): it is not overwritten; pass --replace to replace it$'):
            self.run_main(*self.report_arguments(private / 'plan.json', output, alone))
        # The manifests named in another order at report time are the same manifests.
        swapped = ['report', '--plan', private / 'plan.json', *self.named('--manifest', dict(reversed(list(self.key_paths.items())))),
                   *self.named('--output-manifest', dict(reversed(list(self.manifest_paths.items())))),
                   *(word for name, paths in alone.items() for path in paths for word in ('--review', f'{name}={path}')),
                   '--output', self.root / 'swapped']
        self.assertEqual(self.run_main(*swapped)[0], 0)
        expected = legal.report(plan, sources(), {name: [grading.load_review(path, self.key_paths[name]) for path in paths] for name, paths in alone.items()})
        self.assertEqual(read_json(self.root / 'swapped' / 'legal-models.json'), expected[1])

    def test_the_report_takes_only_the_plan_that_is_the_draw_of_its_manifests(self):
        private = self.root / 'private'
        self.run_main(*self.plan_arguments(private))
        plan = read_json(private / 'plan.json')
        # (Another seed alone is still the draw here: with every candidate drawn, the seed changes nothing but its own field.)
        changes = ({'size': 4}, {'arms': None}, {'sampled_from': 80}, {'unscored': 0},
                   {'sampling': [{**plan['sampling'][0], 'candidates': 40}, *plan['sampling'][1:]]},
                   {'packets': [{**plan['packets'][0], 'name': 'another-name'}, plan['packets'][1]]},
                   {'packets': [{**plan['packets'][0], 'packet_sha256': 'c' * 64}, plan['packets'][1]]},
                   {'packets': [{**plan['packets'][0], 'item_ids': plan['packets'][0]['item_ids'][:2]}, plan['packets'][1]]})
        for index, change in enumerate(changes):
            with self.subTest(change=sorted(change)):
                write_json(self.root / f'edited-{index}.json', {**plan, **change})
                with self.assertRaisesRegex(ValueError, '^The plan is not the draw of these manifests: name the manifests that it was drawn from$'):
                    self.run_main(*self.report_arguments(self.root / f'edited-{index}.json', self.root / f'report-{index}', self.filled()))
                self.assertFalse((self.root / f'report-{index}').exists())
        # What a report prints or adds up from a plan has its type, whatever else the plan holds.
        for index, change in enumerate(({'arms': ['gemma (ollama)']}, {'unscored': 'none'}, {'seed': '7'}, {'size': -1},
                                        {'sampling': [{**plan['sampling'][0], 'outcome': 'model-one passes'}, *plan['sampling'][1:]]},
                                        {'packets': [{**plan['packets'][0], 'item_ids': ['m1']}, plan['packets'][1]]})):
            with self.subTest(malformed=sorted(change)):
                write_json(self.root / f'malformed-{index}.json', {**plan, **change})
                with self.assertRaisesRegex(ValueError, '^Malformed proxy calibration plan$'):
                    legal.read_plan(self.root / f'malformed-{index}.json')

    def test_no_file_is_written_into_a_repository_an_attempt_or_a_scanned_directory(self):
        attempt = self.root / 'score' / ONE / 'attempt'      # an attempt directory: it has its job, its rows and its local files
        (attempt / 'local').mkdir(parents=True)
        for name in ('job.json', 'metadata.json'):
            write_json(attempt / name, {})
        (attempt / 'requests.jsonl').write_text('', encoding='utf-8')
        (self.root / 'repository' / '.git').mkdir(parents=True)      # any repository, and so its docs/results too
        refused = [(self.root / 'repository' / 'docs/results/proxy-calibration', 'inside the repository'),
                   (self.root / 'reports' / 'calibration', 'under a directory the report builder scans'),
                   (attempt / 'local' / 'calibration', 'inside an attempt directory'),
                   (ROOT / 'local-proxy-calibration', '')]      # this checkout: refused, whatever lies above it
        for output, reason in refused:
            with self.subTest(reason=reason):
                with self.assertRaisesRegex(ValueError, 'The proxy calibration plan must not be written ' + reason):
                    self.run_main(*self.plan_arguments(output))
                with self.assertRaisesRegex(ValueError, 'The proxy calibration report must not be written ' + reason):
                    self.run_main(*self.report_arguments(self.root / 'plan.json', output, {ONE: [self.root / 'review.json']}))
                self.assertFalse(output.exists())

    def test_the_command_needs_an_output_manifest_for_every_review_key(self):
        with self.assertRaisesRegex(ValueError, 'Every --manifest needs the --output-manifest of the same name, and the reverse'):
            self.run_main('plan', *self.named('--manifest', self.key_paths), '--output-manifest', f'{ONE}={self.manifest_paths[ONE]}',
                          '--output', self.root / 'out', '--seed', 7)
        with self.assertRaisesRegex(ValueError, '--manifest names model-one twice'):
            self.run_main('plan', *self.named('--manifest', self.key_paths), '--manifest', f'{ONE}={self.key_paths[ONE]}',
                          *self.named('--output-manifest', self.manifest_paths), '--output', self.root / 'out', '--seed', 7)
        with self.assertRaisesRegex(ValueError, '--manifest takes NAME=FILE'):
            self.run_main('plan', '--manifest', str(self.key_paths[ONE]).replace('=', ''), *self.named('--output-manifest', self.manifest_paths),
                          '--output', self.root / 'out', '--seed', 7)
        self.assertFalse((self.root / 'out').exists())


class RegradeTests(workflow_tests.CampaignBase):
    """The command against a real inference attempt: it verifies the suite from disk, grades the pinned outputs itself and
    believes no label of a file."""
    def setUp(self):
        super().setUp()
        self.attempt = self.source(arms=(ARM,))
        self.manifest = self.attempt / 'local/output-manifest.json'
        self.review_path, self.key_path = self.review(self.attempt)
        self.key = legal.read_key(self.key_path)
        # The suite of the campaign fixture is a relocked part of the shipped suite: it is on no reviewed list.
        self.listed = {self.suite['lock_sha256']: {'benchmark_id': self.suite['lock']['benchmark_id'], 'fixture_export': True}}

    def approved(self, **changes):
        entry = {**self.listed[self.suite['lock_sha256']], **changes}
        return patch.object(contracts, 'approved_suites', return_value={self.suite['lock_sha256']: entry})

    def test_a_suite_that_is_not_an_approved_fixture_suite_is_refused(self):
        self.assertNotIn(self.suite['lock_sha256'], contracts.approved_suites())
        message = '^Proxy calibration is limited to approved fixture suites: the grader outcomes of another suite may not leave the plugin$'
        with self.assertRaisesRegex(ValueError, message):
            legal.read_details(self.manifest, self.key)
        for change in ({'fixture_export': False}, {'benchmark_id': 'another-benchmark'}):
            with self.subTest(change=change), self.approved(**change), self.assertRaisesRegex(ValueError, message):
                legal.read_details(self.manifest, self.key)
            with self.subTest(change=change, named=True), self.approved(**change), self.assertRaisesRegex(ValueError, message):
                legal.read_details(self.manifest, self.key, str(self.lock))
        # Naming a listed suite does not help: these outputs were not produced on it, and the manifest check says so.
        with self.assertRaises(ValueError) as refused:
            legal.read_details(self.manifest, self.key, str(workflow_tests.LOCK))
        self.assertNotIn('limited to approved fixture suites', str(refused.exception))
        # Through the command, for plan and for report, and nothing is written.
        private = self.path / 'private'
        arguments = ['--manifest', f'm={self.key_path}', '--output-manifest', f'm={self.manifest}']
        with self.assertRaisesRegex(ValueError, message):
            legal.main(['plan', *arguments, '--output', str(private), '--seed', '7'])
        with self.approved():      # a plan that was drawn while the suite was listed
            write_json(self.path / 'plan.json', legal.plan({'m': (self.key, legal.read_details(self.manifest, self.key))}, 30, 7))
        with self.assertRaisesRegex(ValueError, message):
            legal.main(['report', '--plan', str(self.path / 'plan.json'), *arguments, '--review', f'm={self.review_path}',
                        '--output', str(self.path / 'calibration')])
        self.assertFalse(private.exists() or (self.path / 'calibration').exists())

    def test_the_outputs_are_graded_from_the_pinned_files_and_no_score_detail_is_read(self):
        scored, _ = self.score(self.attempt)      # a score job of the same manifest, for comparison only
        written = workflow_tests.lines(scored / 'local/score-detail.jsonl')
        with self.approved():
            details = legal.read_details(self.manifest, self.key)
            self.assertEqual((details.rubric_version, details.suite_lock_sha256),
                             (self.suite['rubric']['rubric_version'], self.suite['lock_sha256']))
            self.assertLessEqual({(item['matter_id'], item['arm'], item['repetition']) for item in self.key['items']}, set(details))
            # They are the records that a score job of the same manifest writes.
            self.assertEqual(json.loads(json.dumps(list(details.values()), sort_keys=True)), json.loads(json.dumps(written, sort_keys=True)))
            # The score attempt is no input: its files can say anything.
            (scored / 'local/score-detail.jsonl').write_text('not the records\n', encoding='utf-8')
            write_json(scored / 'metadata.json', {'suite_lock_sha256': 'f' * 64, 'rubric_version': 'made up'})
            self.assertEqual(legal.read_details(self.manifest, self.key), details)
            # The lock can be named; it is verified and checked against the list in the same way.
            self.assertEqual(legal.read_details(self.manifest, self.key, str(self.lock)), details)
            # A key of another manifest, and a key whose packet is not that of these outputs.
            with self.assertRaisesRegex(ValueError, '^Review key belongs to another output manifest$'):
                legal.read_details(self.manifest, {**self.key, 'output_manifest_sha256': 'f' * 64})
            with self.assertRaisesRegex(ValueError, '^Review key does not match the outputs of its manifest$'):
                legal.read_details(self.manifest, {**self.key, 'packet_sha256': 'f' * 64})
            with self.assertRaisesRegex(ValueError, '^Review key does not match the outputs of its manifest$'):
                legal.read_details(self.manifest, {**self.key, 'items': self.key['items'][1:]})
            # A pinned output that changed after the manifest was written stops the grading.
            outputs = self.attempt / 'local/candidate-outputs.jsonl'
            outputs.write_bytes(outputs.read_bytes() + b'\n')
            with self.assertRaises(ValueError):
                legal.read_details(self.manifest, self.key)

    def test_plan_and_report_of_a_real_attempt_through_the_command(self):
        private, output = self.path / 'private', self.path / 'calibration'
        arguments = ['--manifest', f'm={self.key_path}', '--output-manifest', f'm={self.manifest}']
        out = io.StringIO()
        with self.approved(), contextlib.redirect_stdout(out):
            self.assertEqual(legal.main(['plan', *arguments, '--arm', ARM, '--output', str(private), '--seed', '7']), 0)
            plan = read_json(private / 'plan.json')
            self.assertEqual(legal.main(['report', '--plan', str(private / 'plan.json'), *arguments, '--review', f'm={self.review_path}',
                                         '--output', str(output)]), 0)
        items = [item for item in self.key['items'] if item['arm'] == ARM]
        drawn = plan['sampled_from']
        self.assertGreater(drawn, 0)
        self.assertEqual((plan['arms'], drawn + plan['unscored'], len(plan['packets'][0]['item_ids'])), ([ARM], len(items), drawn))
        data = read_json(output / 'legal-models.json')
        self.assertEqual((data['experiment'], data['rubric_version'], data['reviewers'], data['reviewed_items'], data['sampled_from']),
                         ('legal-models', self.suite['rubric']['rubric_version'], 1, drawn, drawn))
        self.assertEqual(sum(data['confusion'].values()), drawn)      # the review of the packet is complete on every drawn output
        text = (output / 'legal-models.md').read_text(encoding='utf-8')
        for hidden in (*self.MATTERS, *(item['item_id'] for item in self.key['items']), self.key['packet_sha256']):
            self.assertNotIn(hidden, text)
        # A review written for another rubric version is refused: the version is that of the verified suite.
        review = read_json(self.review_path)
        write_json(self.path / 'other-rubric.json', {**review, 'rubric_version': 'another-rubric-1'})
        with self.approved(), self.assertRaisesRegex(ValueError, '^Review belongs to another rubric version$'):
            legal.main(['report', '--plan', str(private / 'plan.json'), *arguments, '--review', f"m={self.path / 'other-rubric.json'}",
                        '--output', str(self.path / 'second')])


if __name__ == '__main__':
    unittest.main()
