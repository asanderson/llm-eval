"""Suite cards: validation, the shipped catalog against its suite files, the generated table and the size formula."""
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import re
import tempfile
import unittest

from llm_eval import suites
from llm_eval.common import digest, read_json, sha256_file

ROOT = Path(__file__).resolve().parents[1]
ABSENT = object()
RULE = 'A suite in the repository needs path and file_sha256; a suite outside it has neither'
PATH_RULE = 'path must be relative to the repository root, with forward slashes'
HASHES = 'suite_sha256 must be a list of distinct lowercase SHA-256 values'
DATE = 'frozen_on must be a date as YYYY-MM-DD or null'


def script():
    spec = importlib.util.spec_from_file_location('suite_cards', ROOT / 'scripts/suite_cards.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def card(**changes):
    """A valid card of a pilot suite in the repository; ABSENT removes a field."""
    value = {'id': 'toy-original-v1', 'experiment': 'categorization', 'role': 'pilot', 'location': 'repository',
             'path': 'experiments/categorization/workloads/toy.json', 'file_sha256': '1' * 64, 'suite_sha256': ['1' * 64],
             'items': 14, 'item_unit': 'items', 'independent_sources': 4, 'source_unit': 'authored texts',
             'split_rule': 'No split: every item is published and used.', 'frozen_on': '2026-11-30',
             'license': 'CC0-1.0', 'origin': 'Written for the test.', **changes}
    return {key: item for key, item in value.items() if item is not ABSENT}


def outside(**changes):
    """A valid card of a held-out suite outside the repository."""
    return card(**{'id': 'toy-held-out-v1', 'role': 'held-out', 'location': 'outside', 'path': ABSENT, 'file_sha256': ABSENT,
                   'suite_sha256': ['2' * 64], **changes})


def document(*cards):
    return {'schema_version': 1, 'suites': list(cards)}


class CardValidationTests(unittest.TestCase):
    def test_valid_cards_load_in_the_order_of_the_file(self):
        public = outside(id='toy-public-v1', role='public', suite_sha256=[], frozen_on=None,
                         published_scores='https://example.org/scores', notes='Frozen from the public release.')
        data = document(card(), outside(), public, card(id='toy-public-copy', role='public', suite_sha256=[],
                                                        published_scores='https://example.org/copy'))
        self.assertIs(suites.validate(data), data)
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(suites.load(tmp), [])      # a checkout without the file has no cards
            (Path(tmp) / 'catalog').mkdir()
            (Path(tmp) / suites.FILE).write_text(json.dumps(data), encoding='utf-8')
            self.assertEqual([item['id'] for item in suites.load(tmp)],
                             ['toy-original-v1', 'toy-held-out-v1', 'toy-public-v1', 'toy-public-copy'])
        self.assertEqual(suites.by_hash(data['suites']), {'1' * 64: data['suites'][0], '2' * 64: data['suites'][1]})

    def test_each_broken_rule_has_its_message(self):
        named = 'Suite card toy-original-v1: '
        cases = [
            (document(card(extra=1)), named + 'Unknown fields: extra'),
            (document(card(origin=ABSENT)), named + 'Missing fields: origin'),
            (document('card'), 'Suite card: Expected an object'),
            (document(card(id='Toy V1')), 'Suite card Toy V1: Expected a lowercase identifier'),
            (document(card(experiment='Categorization')), named + 'Expected a lowercase identifier'),
            (document(card(role='development')), named + 'role must be one of: pilot, public, held-out'),
            (document(card(location='elsewhere')), named + 'location must be one of: repository, outside'),
            (document(card(role='held-out')), named + 'A held-out suite lies outside the repository'),
            (document(outside(role='pilot')), 'Suite card toy-held-out-v1: A pilot suite lies in the repository'),
            (document(outside(role='public')), 'Suite card toy-held-out-v1: A public suite names its published scores'),
            (document(card(role='public')), named + 'A public suite names its published scores'),
            (document(card(path=ABSENT)), named + RULE),
            (document(card(file_sha256=ABSENT)), named + RULE),
            (document(outside(path='suite.json')), 'Suite card toy-held-out-v1: ' + RULE),
            (document(outside(file_sha256='1' * 64)), 'Suite card toy-held-out-v1: ' + RULE),
            (document(card(path=3)), named + 'path must be a nonempty string'),
            (document(card(file_sha256='1' * 63)), named + 'file_sha256 must be a lowercase SHA-256'),
            (document(card(file_sha256='A' * 64)), named + 'file_sha256 must be a lowercase SHA-256'),
            (document(card(suite_sha256='1' * 64)), named + HASHES),
            (document(card(suite_sha256=['1' * 64, '1' * 64])), named + HASHES),
            (document(card(suite_sha256=['abc'])), named + HASHES),
            (document(card(suite_sha256=[1])), named + HASHES),
            (document(card(items='14')), named + 'items must be a finite number'),
            (document(card(items=True)), named + 'items must be a finite number'),
            (document(card(items=1.5)), named + 'items must be an integer'),
            (document(card(items=0)), named + r'items must be in \[1, 1000000000\]'),
            (document(card(independent_sources=0)), named + r'independent_sources must be in \[1, 1000000000\]'),
            (document(card(independent_sources=15)), named + 'independent_sources cannot exceed items'),
            (document(card(item_unit='')), named + 'item_unit must be a nonempty string'),
            (document(card(source_unit=None)), named + 'source_unit must be a nonempty string'),
            (document(card(split_rule=3)), named + 'split_rule must be a nonempty string'),
            (document(card(license=' ')), named + 'license must be a nonempty string'),
            (document(card(origin=[])), named + 'origin must be a nonempty string'),
            (document(card(frozen_on='2026-13-01')), named + DATE),
            (document(card(frozen_on='30.11.2026')), named + DATE),
            (document(card(frozen_on='20261130')), named + DATE),
            (document(card(frozen_on=20261130)), named + DATE),
            (document(card(published_scores='http://example.org/scores')), named + 'published_scores must be an https URL'),
            (document(card(published_scores=None)), named + 'published_scores must be an https URL'),
            (document(card(notes='')), named + 'notes must be a nonempty string'),
            (document(card(), card()), 'Duplicate suite card: toy-original-v1'),
            (document(card(), card(id='toy-again')), 'Suite hash ' + '1' * 64 + ' is listed by two cards: toy-original-v1 and toy-again'),
            ({'schema_version': 2, 'suites': []}, 'Suite cards need schema_version 1 and a list of suites'),
            ({'schema_version': 1, 'suites': {}}, 'Suite cards need schema_version 1 and a list of suites'),
            ({'schema_version': 1}, 'Missing fields: suites'),
            ({'schema_version': 1, 'suites': [], 'checked_on': '2026-12-29'}, 'Unknown fields: checked_on'),
        ]
        for path in ('/abs/suite.json', 'a\\suite.json', 'C:/suite.json', '../suite.json', 'a/../suite.json', './suite.json',
                     'a//suite.json', 'a/'):
            cases.append((document(card(path=path)), named + PATH_RULE))
        for data, message in cases:
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, '^' + message):
                suites.validate(data)

    def test_a_broken_catalog_file_stops_the_load(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / 'catalog').mkdir()
            (Path(tmp) / suites.FILE).write_text(json.dumps(document(card(role='held-out'))), encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'A held-out suite lies outside the repository'):
                suites.load(tmp)


class CheckTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / 'experiments/categorization/workloads').mkdir(parents=True)
        self.file = self.root / 'experiments/categorization/workloads/toy.json'
        self.file.write_bytes(b'{"tasks": [1, 2],\n "id": "toy"}\n')
        self.bytes_hash, self.parsed_hash = sha256_file(self.file), digest(read_json(self.file))

    def test_a_card_that_agrees_with_its_file_has_no_problem(self):
        self.assertNotEqual(self.bytes_hash, self.parsed_hash)
        for hashes in ([], [self.bytes_hash], [self.parsed_hash], [self.parsed_hash, self.bytes_hash]):
            with self.subTest(hashes=len(hashes)):
                self.assertEqual(suites.check(self.root, [card(file_sha256=self.bytes_hash, suite_sha256=hashes)]), [])
        self.assertEqual(suites.check(self.root, [outside()]), [])      # nothing of a suite outside the repository is read
        self.assertEqual(suites.check(self.root, []), [])

    def test_each_disagreement_is_a_problem(self):
        good = card(file_sha256=self.bytes_hash, suite_sha256=[self.bytes_hash])
        self.assertEqual(suites.check(self.root, [{**good, 'path': 'experiments/categorization/workloads/gone.json'}]),
                         ['toy-original-v1: experiments/categorization/workloads/gone.json is missing'])
        self.assertEqual(suites.check(self.root, [{**good, 'experiment': 'no-such-experiment'}, outside(experiment='neither')]),
                         ['toy-original-v1: no experiment no-such-experiment in the repository',
                          'toy-held-out-v1: no experiment neither in the repository'])
        other = '3' * 64
        self.assertEqual(suites.check(self.root, [{**good, 'suite_sha256': [other]}]),
                         [f'toy-original-v1: suite hash {other} is neither the SHA-256 of experiments/categorization/workloads/toy.json '
                          'nor of its parsed JSON'])
        self.file.write_bytes(self.file.read_bytes() + b'\n')      # an edit of the suite file without its card
        changed = sha256_file(self.file)
        problems = suites.check(self.root, [good])
        self.assertEqual(problems[0], 'toy-original-v1: file_sha256 differs from experiments/categorization/workloads/toy.json, '
                                      f'which has {changed}')
        self.assertEqual(len(problems), 2)      # and the listed suite hash is no longer one that a run records
        self.file.write_bytes(b'not JSON')      # a file that does not parse has the hash of its bytes only
        self.assertEqual(len(suites.check(self.root, [{**good, 'file_sha256': sha256_file(self.file), 'suite_sha256': [other]}])), 1)


class ShippedCatalogTests(unittest.TestCase):
    # The suite hashes of the published measured jobs, by the card that must list them.
    PUBLISHED = {'categorization-original-v1': '7979ebac018911d958fd6ed79dd8a34eb2a859ff8d8ec530c282b5b46cf36985',
                 'summarization-original-v1': '382f44a15dd7f392390c176458d2b2f9e0fa93a8cded91f1a515b6e121d0ec11',
                 'visual-analysis-original-v1': 'eb4207f0daba19b8c2c47e352f04ad5dcba8b57c5cca6011d271e527f812699a',
                 'embedding-models-original-v1': '9f2f179c10e4061b3ff7b26042f1788daeaa88da394bd90e44f0baaaa777fc91',
                 'decision-models-choice-smoke': '3302251a6bb9d7184acb0627a9131fab50abad76bf67ab276e981b1912b17cf8',
                 'legal-models-original-smoke': 'ad3c2e3a506a9730ff2ac55b82ac62fbb4d3e9ea37365e9aebea7a6222f6c6ae',
                 'category-smoke-coding': 'b94a33490cc9881efe62183fc327489710301d04639f7250aa5a7234f51159a5',
                 'category-smoke-math': '426c67059e9a46b2ef0ddf6f7c501b2b25ef1173fcf84dbeddd6214ce168921f',
                 'category-smoke-reasoning': '1b5303c44fe3b0b2287e20aaedeec30c7c2b95c5e347d57e957d65bb4be5acc7'}

    def setUp(self):
        self.cards = suites.load(ROOT)
        self.by_id = {item['id']: item for item in self.cards}

    def test_the_shipped_cards_agree_with_their_suite_files(self):
        self.assertEqual(suites.check(ROOT, self.cards), [])      # an edit of a suite file without its card fails here
        self.assertEqual(len(self.by_id), len(self.cards))
        for name in ('categorization-original-v1', 'visual-analysis-original-v1', 'decision-models-choice-smoke',
                     'summarization-original-v1'):
            self.assertIn(name, self.by_id)
        registered = {path.parent.name for path in ROOT.glob('experiments/*/experiment.json')}
        self.assertLessEqual({item['experiment'] for item in self.cards}, registered)

    def test_the_published_suite_hashes_name_their_cards(self):
        found = suites.by_hash(self.cards)
        for name, value in self.PUBLISHED.items():
            with self.subTest(card=name):
                self.assertEqual(found[value]['id'], name)

    def test_item_and_source_counts_are_those_of_the_suite_files(self):
        def tasks(name):
            return read_json(ROOT / self.by_id[name]['path'])['tasks']
        counted = {'categorization-original-v1': (len(tasks('categorization-original-v1')),
                                                  len({task['input']['sha256'] for task in tasks('categorization-original-v1')})),
                   'summarization-original-v1': (len(tasks('summarization-original-v1')),
                                                 len({task['source']['sha256'] for task in tasks('summarization-original-v1')})),
                   'visual-analysis-original-v1': (len(tasks('visual-analysis-original-v1')),
                                                   len({task['frames'][0]['sha256'] for task in tasks('visual-analysis-original-v1')})),
                   'decision-models-choice-smoke': (len(tasks('decision-models-choice-smoke')),) * 2,
                   'decision-models-family-pilot': (len(tasks('decision-models-family-pilot')),
                                                    len({task['family'] for task in tasks('decision-models-family-pilot')})),
                   'tool-use-original-v1': (len(tasks('tool-use-original-v1')),
                                            len({task['scenario'] for task in tasks('tool-use-original-v1')}))}
        for name, (items, sources) in counted.items():
            with self.subTest(card=name):
                self.assertEqual((self.by_id[name]['items'], self.by_id[name]['independent_sources']), (items, sources))
        self.assertEqual([counted[name][0] for name in ('categorization-original-v1', 'summarization-original-v1',
                                                        'visual-analysis-original-v1')], [14, 4, 5])


class GeneratedTableTests(unittest.TestCase):
    def setUp(self):
        self.script = script()

    def run_main(self, *argv):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = self.script.main(list(argv))
        return code, out.getvalue(), err.getvalue()

    def test_the_table_of_the_test_data_page_is_current(self):
        page = (ROOT / self.script.PAGE).read_text(encoding='utf-8')
        cards = suites.load(ROOT)
        self.assertEqual(self.script.fill(page, self.script.block(cards)), page)      # run python scripts/suite_cards.py after a change
        self.assertLess(page.index('## Suite cards'), page.index(self.script.START))
        self.assertLess(page.index(self.script.END), page.index('## What to publish with each result'))
        rows = [line for line in page.split(self.script.START)[1].split(self.script.END)[0].splitlines() if line.startswith('| `')]
        self.assertEqual([re.match(r'\| `([^`]+)` \|', row).group(1) for row in rows], [item['id'] for item in cards])
        for link in re.findall(r'\]\((\.\./[^)#]+)\)', '\n'.join(rows)):      # every experiment guide and suite file exists
            self.assertTrue((ROOT / 'docs' / link).exists(), link)

    def test_a_row_shows_the_counts_with_their_units_and_where_the_suite_lies(self):
        rows = self.script.block([card(split_rule='Split by source | never by item.'), outside(frozen_on=None)]).splitlines()
        self.assertEqual(rows[0], '| Suite | Experiment | Role | Items | Independent sources | Split rule | Frozen | Licence | Where |')
        self.assertEqual(rows[1], '|---|---|---|---|---|---|---|---|---|')
        self.assertEqual(rows[2], '| `toy-original-v1` | [categorization](../experiments/categorization/README.md) | pilot | 14 items | '
                                  '4 authored texts | Split by source \\| never by item. | 2026-11-30 | CC0-1.0 | '
                                  '[toy.json](../experiments/categorization/workloads/toy.json) |')
        self.assertTrue(rows[3].endswith('| – | CC0-1.0 | outside the repository |'))
        self.assertEqual(len(rows), 4)

    def checkout(self, tmp, cards):
        root = Path(tmp)
        for folder in ('catalog', 'docs', 'experiments/categorization/workloads'):
            (root / folder).mkdir(parents=True)
        (root / suites.FILE).write_text(json.dumps(document(*cards)), encoding='utf-8')
        page = root / self.script.PAGE
        page.write_text(f'# Test data\n\n## Suite cards\n\n{self.script.START}\n\n{self.script.END}\n\nAfter.\n', encoding='utf-8', newline='\n')
        return root, page

    def test_the_command_writes_the_table_and_check_writes_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, page = self.checkout(tmp, [outside()])
            stale = page.read_bytes()
            code, _, err = self.run_main('--root', str(root), '--check')
            self.assertEqual((code, page.read_bytes()), (1, stale))      # stale, and left as it was
            self.assertIn('needs an update', err)
            self.assertEqual(self.run_main('--root', str(root))[:2], (0, 'Updated docs/TEST_DATA.md.\n'))
            written = page.read_bytes()
            self.assertIn(b'| `toy-held-out-v1` |', written)
            self.assertTrue(written.startswith(b'# Test data\n\n## Suite cards\n\n<!-- suite-cards:start -->\n\n| Suite |'))
            self.assertTrue(written.endswith(b'|\n\n<!-- suite-cards:end -->\n\nAfter.\n'))
            self.assertNotIn(b'\r', written)
            self.assertEqual(self.run_main('--root', str(root), '--check')[:2], (0, 'docs/TEST_DATA.md is up to date.\n'))
            self.assertEqual(self.run_main('--root', str(root))[:2], (0, 'docs/TEST_DATA.md is up to date.\n'))
            self.assertEqual(page.read_bytes(), written)

    def test_check_fails_when_a_suite_file_no_longer_matches_its_card(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, page = self.checkout(tmp, [card()])
            suite = root / 'experiments/categorization/workloads/toy.json'
            suite.write_bytes(b'{"tasks": []}\n')
            code, _, err = self.run_main('--root', str(root))      # the table is written, and the problem is reported
            self.assertEqual(code, 1)
            self.assertIn('toy-original-v1: file_sha256 differs from experiments/categorization/workloads/toy.json', err)
            code, out, err = self.run_main('--root', str(root), '--check')
            self.assertEqual((code, out), (1, ''))
            self.assertNotIn('needs an update', err)      # the table is current: the suite file is what disagrees
            value = sha256_file(suite)
            (root / suites.FILE).write_text(json.dumps(document(card(file_sha256=value, suite_sha256=[value]))), encoding='utf-8')
            self.assertEqual(self.run_main('--root', str(root), '--check')[0], 0)

    def test_a_page_without_its_markers_or_a_broken_catalog_is_an_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            root, page = self.checkout(tmp, [outside()])
            page.write_text('# Test data\n', encoding='utf-8')
            code, _, err = self.run_main('--root', str(root))
            self.assertEqual(code, 2)
            self.assertIn('suite_cards: docs/TEST_DATA.md needs the marker <!-- suite-cards:start --> once', err)
            self.assertEqual(page.read_text(encoding='utf-8'), '# Test data\n')
            (root / suites.FILE).write_text(json.dumps(document(outside(role='pilot'))), encoding='utf-8')
            self.assertEqual(self.run_main('--root', str(root), '--check')[0], 2)
        for text in ('<!-- suite-cards:end -->\n<!-- suite-cards:start -->', '<!-- suite-cards:start -->' * 2 + '<!-- suite-cards:end -->'):
            with self.subTest(text=text), self.assertRaises(ValueError):
                self.script.fill(text, 'table')

    def test_size_prints_the_items_needed_and_reads_no_file(self):
        with tempfile.TemporaryDirectory() as tmp:      # an empty folder: no catalog and no page
            self.assertEqual(self.run_main('--root', tmp, '--size', '--discordant', '0.2', '--difference', '0.1')[:2], (0, '155\n'))
            code, _, err = self.run_main('--root', tmp, '--size', '--discordant', '0.2')
            self.assertEqual(code, 2)
            self.assertIn('--size needs --discordant and --difference', err)
            self.assertEqual(self.run_main('--root', tmp, '--size', '--discordant', '0.1', '--difference', '0.2')[0], 2)


class ItemsNeededTests(unittest.TestCase):
    def test_the_usual_formula_for_paired_proportions_rounded_up(self):
        self.assertEqual(suites.items_needed(0.2, 0.1), 155)      # the worked example of docs/TEST_DATA.md
        self.assertEqual(suites.items_needed(0.1, 0.1), 77)       # every discordant item goes one way
        self.assertEqual(suites.items_needed(1, 1), 4)
        self.assertGreater(suites.items_needed(0.2, 0.05), suites.items_needed(0.2, 0.1))      # a smaller difference needs more items
        self.assertGreater(suites.items_needed(0.4, 0.1), suites.items_needed(0.2, 0.1))      # more disagreement needs more items
        self.assertGreater(suites.items_needed(0.2, 0.1, z_power=1.281552), 155)      # a power of 90%

    def test_impossible_shares_are_refused(self):
        for discordant, difference in ((0.2, 0), (0.2, -0.1), (0.1, 0.2), (1.2, 0.1), (0, 0), (float('nan'), 0.1), (0.2, float('nan')),
                                       ('0.2', 0.1), (0.2, None), (True, 0.1)):
            with self.subTest(discordant=discordant, difference=difference), self.assertRaises(ValueError):
                suites.items_needed(discordant, difference)


if __name__ == '__main__':
    unittest.main()
