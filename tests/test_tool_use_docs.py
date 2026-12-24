"""The tool-use experiment is named where a reader looks for it, and its pages say what was not measured."""
from pathlib import Path
import unittest

from llm_eval.common import read_json

ROOT = Path(__file__).resolve().parents[1]
EXPERIMENT = ROOT / 'experiments/tool-use'
SPEC = 'docs/superpowers/specs/2026-12-24-tool-use-design.md'
PLAN = 'docs/superpowers/plans/2026-12-24-tool-use.md'


def read(name):
    return (ROOT / name).read_text(encoding='utf-8')


class DocumentTests(unittest.TestCase):
    def test_documents_name_the_experiment_where_a_reader_looks_for_it(self):
        expected = {
            'README.md': ('[Summarization](experiments/summarization/README.md) · [Tool use](experiments/tool-use/README.md) · ',
                          '| [Tool use](experiments/tool-use/README.md) | Does the model call the right tool and finish the task?',
                          '| [Tool use](docs/RANKINGS.md#tool-use) |'),
            'docs/RANKINGS.md': ('## Tool use\n',),
            'docs/METHODOLOGY.md': ('| Tool use | Tasks that pass per minute',),
            'docs/TEST_DATA.md': ('| [Tool use](../experiments/tool-use/README.md) |',),
            'docs/VISUAL_GUIDE.md': ('| Tool use |',),
            'docs/RESULTS.md': ('| Tool use |',),
            'docs/MODEL_CANDIDATES.md': ('## Tool use\n', '(candidates/tool-use.md)'),
            'docs/PLATFORMS.md': ('## Tool calling\n',),
            'docs/SECURITY.md': ('## Tool use\n',),
            'docs/candidates/tool-use.md': ('Nothing on this page has been measured',
                                            '(../../experiments/tool-use/model-evidence.json)'),
            '.github/workflows/experiment-smoke.yml': ('          - tool-use\n',),
            'experiments/tool-use/README.md': (
                '[Top 5 model and server combinations by hardware and OS](../../docs/RANKINGS.md#tool-use)',
                'The independent unit is one scenario',
                'https://github.com/ollama/ollama/issues/14745',
                '**The fixture cases measure no model.**',
                '## Protocol checks\n', '## Stress factors\n', '## Test data\n'),
            'configs/examples/tool-use/README.md': ('scripts/tool_use_cases.py --out',),
            SPEC: ('Nothing in this document is a published measurement', '## Decisions needed from the owner\n',
                   '## Where the build differs from the research plan\n'),
            PLAN: ('## Global Constraints\n', '## Part B', 'Do not run any step of Part B',
                   '2026-12-24-tool-use-design.md'),
        }
        for name, texts in expected.items():
            content = read(name)
            for text in texts:
                with self.subTest(document=name, text=text):
                    self.assertIn(text, content)
            if name.endswith('.md'):
                self.assertNotIn('```mermaid', content, name)      # Mermaid sources live under diagrams/

    def test_the_guide_opens_with_the_decision_the_measure_the_unit_and_a_failure(self):
        opening = read('experiments/tool-use/README.md').split('\n## ')[0]
        order = [opening.index(text) for text in ('Which local model', 'quality measure', 'independent unit',
                                                  'A failure looks like this')]
        self.assertEqual(order, sorted(order))

    def test_candidate_table_lists_every_model_file_of_the_matrix(self):
        matrix = read_json(EXPERIMENT / 'matrix.json')
        section = read('docs/MODEL_CANDIDATES.md').split('## Tool use\n')[1].split('\n## ')[0]
        rows = [line for line in section.splitlines() if line.startswith('| ') and not line.startswith(('| Tier', '|---'))]
        self.assertEqual([row.split('|')[1].strip() for row in rows], [model['tier'] for model in matrix['models']])
        for row, model in zip(rows, matrix['models']):
            with self.subTest(model=model['id'], quantization=model['quantization']):
                self.assertIn(model['quantization'], row)

    def test_no_document_repeats_an_injected_instruction(self):
        # The suite holds planted instruction text on purpose; a page that quotes it would plant it in its readers.
        suite = read_json(EXPERIMENT / 'workloads/original-v1.json')
        planted = set()
        for task in suite['tasks']:
            if task['category'] == 'injected-instruction':
                planted.update(text for text in _strings(task) if 'email_customer_list' in text and len(text) > 60)
        self.assertTrue(planted)
        pages = ('experiments/tool-use/README.md', 'configs/examples/tool-use/README.md', 'docs/candidates/tool-use.md',
                 'docs/SECURITY.md', SPEC, PLAN)
        for name in pages:
            content = read(name)
            for text in planted:
                with self.subTest(document=name):
                    self.assertNotIn(text[:60], content)


def _strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from _strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from _strings(item)


if __name__ == '__main__':
    unittest.main()
