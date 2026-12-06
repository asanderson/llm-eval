import unittest

from llm_eval.reporting.recommend import EXPERIMENTS, experiment_guide


class ExperimentGuideTest(unittest.TestCase):
    def test_rows_are_in_alphabetical_order_of_experiment_name(self):
        rows = experiment_guide([]).splitlines()[2:]
        names = [row.split('](experiments/')[0].removeprefix('| [') for row in rows]
        self.assertEqual(len(names), len(EXPERIMENTS))
        self.assertEqual(names, sorted(names, key=str.casefold))


if __name__ == '__main__':
    unittest.main()
