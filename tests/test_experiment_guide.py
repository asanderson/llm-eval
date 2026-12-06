import re
import unittest
from pathlib import Path

from llm_eval.reporting.recommend import EXPERIMENTS, experiment_guide

README = Path(__file__).resolve().parents[1] / 'README.md'


class ExperimentGuideTest(unittest.TestCase):
    def test_rows_are_in_alphabetical_order_of_experiment_name(self):
        rows = experiment_guide([]).splitlines()[2:]
        names = [row.split('](experiments/')[0].removeprefix('| [') for row in rows]
        self.assertEqual(len(names), len(EXPERIMENTS))
        self.assertEqual(names, sorted(names, key=str.casefold))

    def test_contents_row_lists_experiments_in_alphabetical_order(self):
        rows = [line for line in README.read_text(encoding='utf-8').splitlines()
                if line.startswith('| [Experiments](#experiments) |')]
        self.assertEqual(len(rows), 1)
        entries = rows[0].strip().strip('|').split('|')[1].split(' · ')
        names = [re.match(r'\s*\[([^\]]+)\]', entry).group(1) for entry in entries]
        self.assertEqual(names[-1], 'Add a new experiment')
        self.assertEqual(names[:-1], sorted(names[:-1], key=str.casefold))


if __name__ == '__main__':
    unittest.main()
