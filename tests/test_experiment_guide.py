import re
import unittest
from pathlib import Path

from llm_eval.reporting.recommend import EXPERIMENTS, experiment_guide

README = Path(__file__).resolve().parents[1] / 'README.md'


class ExperimentGuideTest(unittest.TestCase):
    def test_readme_opens_with_overview_visible_contents_and_experiments(self):
        text = README.read_text(encoding='utf-8')
        visible = re.sub(r'<details>.*?</details>', '', text, flags=re.S)
        headings = re.findall(r'^## (.+)$', visible, re.M)
        self.assertEqual(headings[:4], ['Overview', 'Contents', 'Experiments', 'Measured results'])
        contents = visible.split('## Contents\n')[1].split('## Experiments\n')[0]
        for heading in headings:
            if heading != 'Contents':
                self.assertIn(f"](#{heading.lower().replace(' ', '-')})", contents)
        for guide in ('METHODOLOGY', 'TEST_DATA', 'RANKINGS', 'RUN_AN_EXPERIMENT', 'RESULTS'):
            self.assertIn(f'](docs/{guide}.md)', contents)

    def test_every_experiment_has_a_visible_summary_even_before_publication(self):
        text = README.read_text(encoding='utf-8')
        visible = re.sub(r'<details>.*?</details>', '', text, flags=re.S)
        guide = visible.split('<!-- experiment-guide:start -->')[1].split('<!-- experiment-guide:end -->')[0]
        empty = experiment_guide([])
        registered = {p.parent.name for p in README.parent.glob('experiments/*/experiment.json')}
        self.assertEqual(registered, set(EXPERIMENTS))
        for key, (name, question, summary) in EXPERIMENTS.items():
            self.assertTrue(summary.strip(), key)
            row = f'| [{name}](experiments/{key}/README.md) | {question} {summary} |'
            self.assertIn(row, guide)
            self.assertIn(f'{row} No published jobs | [Top 5](docs/RANKINGS.md#{key}) |', empty)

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
