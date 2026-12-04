import unittest

from scripts.paired_quality import compare


class PairedQualityTests(unittest.TestCase):
    def setUp(self):
        self.study = {'direction': 'lower', 'minimum_sources': 2, 'max_quality_loss': .01,
                      'items': [{'id': 'a', 'source': 's1', 'reference': 4, 'candidate': 6, 'denominator': 2},
                                {'id': 'b', 'source': 's1', 'reference': 0, 'candidate': 1, 'denominator': 1}]}

    def test_one_source_and_above_100_percent_word_error_rate(self):
        result = compare(self.study)
        self.assertIsNone(result['interval95'])
        self.assertEqual(result['candidate_minus_reference'], 1)

    def test_two_sources_compare_ratio_and_preserve_direction(self):
        self.study['items'][1]['source'] = 's2'
        result = compare(self.study, draws=1000)
        self.assertEqual(result['interval95'], [1, 1])
        self.assertEqual(result['quality_margin'], 'not established')
        for row in self.study['items']:
            row.update(reference=0, candidate=1, denominator=1)
        self.study['direction'] = 'higher'
        self.assertEqual(compare(self.study, draws=1000)['quality_margin'], 'met')

    def test_repeated_id_is_rejected(self):
        self.study['items'][1]['id'] = 'a'
        with self.assertRaisesRegex(ValueError, 'unique'):
            compare(self.study)
