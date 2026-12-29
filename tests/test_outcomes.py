import unittest

from llm_eval import outcomes
from llm_eval.experiments.content_common import truncated


class OutcomeTests(unittest.TestCase):
    def test_an_invalid_reply_is_cut_at_the_cap_only_with_finish_reason_length(self):
        self.assertEqual(outcomes.outcome({'status': 'invalid', 'finish_reason': 'length'}), 'cap_exhausted')
        for reason in ('stop', None, 'content_filter'):
            with self.subTest(reason=reason):
                self.assertEqual(outcomes.outcome({'status': 'invalid', 'finish_reason': reason}), 'invalid_output_contract')
        self.assertEqual(outcomes.outcome({'status': 'invalid'}), 'invalid_output_contract')
        # A valid reply that used its whole cap is judged by its quality check, not by its finish reason.
        self.assertEqual(outcomes.outcome({'status': 'ok', 'finish_reason': 'length', 'quality_pass': True}), 'correct')

    def test_every_status_but_ok_and_invalid_is_an_error(self):
        for row in ({'status': 'error'}, {'status': 'missing'}, {'status': None}, {},
                    {'status': 'error', 'finish_reason': 'length', 'quality_pass': True}):
            with self.subTest(row=row):
                self.assertEqual(outcomes.outcome(row), 'error')

    def test_a_valid_reply_is_correct_wrong_or_unscored_by_its_quality_check(self):
        self.assertEqual(outcomes.outcome({'status': 'ok', 'quality_pass': True}), 'correct')
        self.assertEqual(outcomes.outcome({'status': 'ok', 'quality_pass': False}), 'wrong')
        self.assertEqual(outcomes.outcome({'status': 'ok'}), 'unscored')
        self.assertEqual(outcomes.outcome({'status': 'ok', 'quality_pass': None}), 'unscored')
        # The explicit flag decides, as in the report: a check that applies and has no pass is a wrong answer.
        self.assertEqual(outcomes.outcome({'status': 'ok', 'quality_check_applicable': False, 'quality_pass': True}), 'unscored')
        self.assertEqual(outcomes.outcome({'status': 'ok', 'quality_check_applicable': True}), 'wrong')
        self.assertEqual(outcomes.outcome({'status': 'ok', 'quality_check_applicable': True, 'quality_pass': 1}), 'wrong')

    def test_counts_name_every_class_in_order_and_add_up_to_the_rows(self):
        self.assertEqual(outcomes.CLASSES, ('correct', 'wrong', 'cap_exhausted', 'invalid_output_contract', 'error', 'unscored'))
        self.assertEqual(outcomes.counts([]), dict.fromkeys(outcomes.CLASSES, 0))
        rows = [{'status': 'ok', 'quality_pass': True}, {'status': 'ok', 'quality_pass': True}, {'status': 'ok', 'quality_pass': False},
                {'status': 'invalid', 'finish_reason': 'length'}, {'status': 'invalid'}, {'status': 'error'}, {'status': 'ok'}]
        found = outcomes.counts(iter(rows))
        self.assertEqual(found, {'correct': 2, 'wrong': 1, 'cap_exhausted': 1, 'invalid_output_contract': 1, 'error': 1, 'unscored': 1})
        self.assertEqual(list(found), list(outcomes.CLASSES))
        self.assertEqual(sum(found.values()), len(rows))

    def test_the_cause_of_a_failed_job(self):
        def cause(**found):
            return outcomes.failure_cause({**dict.fromkeys(outcomes.CLASSES, 0), **found})
        self.assertIsNone(cause())
        self.assertIsNone(cause(correct=5, wrong=2, unscored=1))      # wrong answers fail no job
        self.assertEqual(cause(cap_exhausted=3), 'cap')
        self.assertEqual(cause(invalid_output_contract=1, wrong=4), 'invalid')
        self.assertEqual(cause(cap_exhausted=2, invalid_output_contract=1), 'cap_and_invalid')
        for found in ({'error': 1}, {'error': 1, 'cap_exhausted': 9}, {'error': 1, 'cap_exhausted': 9, 'invalid_output_contract': 9}):
            with self.subTest(found=found):
                self.assertEqual(cause(**found), 'errors')
        self.assertIsNone(outcomes.failure_cause({}))      # a job without request rows
        self.assertEqual(set(outcomes.CAUSE_LABELS), {'cap', 'invalid', 'cap_and_invalid', 'errors', 'other'})
        self.assertEqual(outcomes.CAUSE_LABELS['cap_and_invalid'], 'cut at cap and invalid output')

    def test_cap_exhausted_is_exactly_the_truncated_reply_of_the_content_experiments(self):
        for status in ('ok', 'invalid', 'error', 'missing', None):
            for reason in ('length', 'stop', None):
                for passed in (True, False, None):
                    row = {'status': status, 'finish_reason': reason, 'quality_pass': passed}
                    with self.subTest(row=row):
                        self.assertEqual(outcomes.outcome(row) == 'cap_exhausted', truncated(row))


if __name__ == '__main__':
    unittest.main()
