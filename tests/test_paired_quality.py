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

    def test_the_items_on_which_the_arms_differ_are_counted(self):
        self.assertEqual((compare(self.study)['items'], compare(self.study)['discordant_items']), (2, 2))
        self.study['items'][1].update(reference=1, candidate=1)      # the same count in both arms: a concordant item
        self.assertEqual(compare(self.study)['discordant_items'], 1)
        passes = [(1, 1), (1, 0), (0, 1), (0, 0), (1, 1)]
        study = {'direction': 'higher', 'minimum_sources': 2, 'max_quality_loss': .1,
                 'items': [{'id': f't{index}', 'source': f's{index}', 'reference': first, 'candidate': second, 'denominator': 1}
                           for index, (first, second) in enumerate(passes)]}
        result = compare(study, draws=1000)
        self.assertEqual(result['discordant_items'] / result['items'], 0.4)      # the discordant share that sizes a suite

    def test_repeated_id_is_rejected(self):
        self.study['items'][1]['id'] = 'a'
        with self.assertRaisesRegex(ValueError, 'unique'):
            compare(self.study)
