"""The benchmark lookup of the code generation experiment: leaderboard files, the evidence check and the file listings.
No network: the sources are small files written here, and Hugging Face is a scripted client."""
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest

from llm_eval.common import GIB


ROOT = Path(__file__).resolve().parents[1]
EXPERIMENT = ROOT / 'experiments/code-generation'
REVISION = 'c' * 40


def tool():
    """scripts/code_generation_evidence.py as a module: it is a script, not part of the package."""
    spec = importlib.util.spec_from_file_location('code_generation_evidence', ROOT / 'scripts/code_generation_evidence.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def write_sources(directory):
    """A small file of every kind of source the tool reads, under the names `fetch` gives them."""
    def put(name, data):
        (directory / name).write_text(data if isinstance(data, str) else json.dumps(data), encoding='utf-8')
    put('livebench-2026-01-08.categories.json', {'Coding': ['code_generation', 'code_completion'],
                                                 'Agentic Coding': ['javascript', 'python'], 'Language': ['typos']})
    put('livebench-2026-01-08.csv', 'model,code_completion,code_generation,javascript,python,typos\n'
                                    'alpha,60.0,80.0,40.0,50.0,10\n'      # Coding 70, Agentic Coding 45
                                    'beta,70.0,70.0,,20.0,10\n'           # Coding 70 too; one agentic cell is empty
                                    'gamma,50.5,60.0,10.0,10.0,10\n'      # Coding 55.25
                                    'delta,,90.0,1.0,1.0,10\n')           # no Coding: a cell is empty
    put('livebench-2025-12-23.categories.json', {'Coding': ['code_generation', 'code_completion']})
    put('livebench-2025-12-23.csv', 'model,code_completion,code_generation\nalpha,50.0,60.0\nretired,40.0,40.0\n')      # an older table
    put('bigcodebench.json', {'Coder-7B': {'pass@1': {'complete': 48.8, 'instruct': 40.4}, 'size': 7, 'date': '2024-11-12'},
                              'Chat-only': {'pass@1': {'complete': None, 'instruct': 55.0}, 'size': 9},
                              'Hosted': {'pass@1': {'complete': 60.0, 'instruct': None}, 'size': None},
                              'Unscored': {'pass@1': {'complete': None, 'instruct': None}, 'size': 3}})
    put('aider-polyglot.yml', '- dirname: 2024-12-26--one\n  test_cases: 225\n  model: Coder-32B\n  edit_format: whole\n'
                              '  pass_rate_2: 16.4\n  percent_cases_well_formed: 99.6\n  date: 2024-12-26\n\n'
                              '- dirname: 2024-12-22--two\n  test_cases: 225\n  model: Coder-32B\n  edit_format: diff\n'
                              '  pass_rate_2: 8.0\n  percent_cases_well_formed: 71.6\n  date: 2024-12-22\n\n'
                              '- dirname: 2025-08-06--three\n  model: "Served: fp16"\n  edit_format: diff\n'
                              '  pass_rate_2: 41.8\n  percent_cases_well_formed: 79.1\n  date: 2025-08-06\n')
    put('livecodebench.json', {'performances': [{'question_id': 'a', 'model': 'Solver', 'date': 1700000000000, 'pass@1': 100.0},
                                                {'question_id': 'b', 'model': 'Solver', 'date': 1740000000000, 'pass@1': 0.0}],
                               'models': [{'model_repr': 'Solver'}]})
    put('livebench-2.0.json', {'complete': True,
                               'release': {'id': '20261106', 'date': '2026-11-06', 'table': 'https://livebench.ai/data/20261106/table.csv',
                                           'table_sha256': 'a' * 64},
                               'rows': [{'id': 'open-35b', 'overall': 61.13, 'reason': 'catalog', 'catalog_id': 'open', 'repo': 'Org/Open',
                                         'categories': {'Coding': 77.8}, 'fit': {'gib': {'Q4_K_M': 31.75}}},
                                        {'id': 'closed', 'overall': 87.4, 'reason': 'not_open_weight', 'categories': {'Coding': 89.7}}]})
    put('livebench-2.0-20261025.json', {'complete': True,      # the release before: it still had a model that the newest one dropped
                                        'release': {'id': '20261025', 'date': '2026-10-25', 'table': 'https://livebench.ai/data/20261025/table.csv',
                                                    'table_sha256': 'e' * 64},
                                        'rows': [{'id': 'open-35b', 'overall': 60.0, 'reason': 'catalog', 'categories': {'Coding': 71.3}},
                                                 {'id': 'dropped-27b', 'overall': 50.0, 'reason': 'catalog', 'categories': {'Coding': 66.0}}]})


class FakeNet:
    """The two views of Hugging Face that `files` reads, scripted for each repository: the listing at the newest
    commit, and for a commit that the catalog pins a listing of its own."""
    def __init__(self, repositories, pinned=None):
        self.repositories, self.pinned, self.asked = repositories, pinned or {}, []

    def revision(self, repo, revision='main'):
        return {'sha': REVISION, 'gated': False, 'cardData': {'license': 'apache-2.0'}}

    def tree(self, repo, revision):
        self.asked.append((repo, revision))
        listing = self.repositories[repo] if revision == REVISION else self.pinned[repo, revision]
        return [{'type': 'directory', 'path': 'Q8_0'},
                *({'type': 'file', 'path': path, 'size': size, 'lfs': {'oid': 'b' * 64, 'size': size}} for path, size in listing.items()),
                {'type': 'file', 'path': 'README.md', 'size': 100}]


class SourceTests(unittest.TestCase):
    def setUp(self):
        self.tool = tool()
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.directory = Path(self.temporary.name)
        write_sources(self.directory)

    def test_livebench_coding_is_the_mean_of_its_tasks_with_shared_places(self):
        rows = self.tool.livebench(self.directory, 'livebench-2026-01-08')
        self.assertEqual(rows['alpha'], {'coding': 70.0, 'coding_rank': 1, 'agentic_coding': 45.0})
        self.assertEqual(rows['beta'], {'coding': 70.0, 'coding_rank': 1})      # an empty agentic cell: no agentic value
        self.assertEqual(rows['gamma'], {'coding': 55.25, 'coding_rank': 3, 'agentic_coding': 10.0})
        self.assertNotIn('delta', rows)      # a model without every coding task has no Coding score and takes no place

    def test_each_kind_of_source_gives_the_values_of_a_named_row(self):
        values = self.tool.values_of
        self.assertEqual(values(self.directory, {'source': 'livebench-2.0', 'row': 'open-35b'}), {'coding': 77.8, 'coding_rank': 2, 'overall': 61.13})
        self.assertEqual(values(self.directory, {'source': 'bigcodebench', 'row': 'Coder-7B'}), {'complete': 48.8, 'instruct': 40.4})
        self.assertEqual(values(self.directory, {'source': 'livecodebench', 'row': 'Solver'}), {'pass_at_1': 50.0, 'problems': 2})
        self.assertEqual(values(self.directory, {'source': 'aider-polyglot', 'row': 'Coder-32B', 'edit_format': 'whole'}),
                         {'pass_rate_2': 16.4, 'percent_cases_well_formed': 99.6})
        self.assertEqual(values(self.directory, {'source': 'aider-polyglot', 'row': 'Served: fp16'})['pass_rate_2'], 41.8)      # a quoted name
        with self.assertRaisesRegex(self.tool.Lookup, '2 entries are named .*name the edit_format'):
            values(self.directory, {'source': 'aider-polyglot', 'row': 'Coder-32B'})
        with self.assertRaisesRegex(self.tool.Lookup, 'no row'):
            values(self.directory, {'source': 'bigcodebench', 'row': 'Absent'})
        with self.assertRaisesRegex(self.tool.Lookup, 'not a leaderboard'):
            values(self.directory, {'source': 'somewhere-else', 'row': 'x'})

    def test_an_incomplete_livebench_report_is_refused(self):
        path = self.directory / 'livebench-2.0.json'
        path.write_text(json.dumps(dict(json.loads(path.read_text()), complete=False)), encoding='utf-8')
        with self.assertRaisesRegex(self.tool.Lookup, 'complete report'):
            self.tool.livebench2(self.directory)

    def test_check_reports_what_differs_and_write_takes_the_fetched_values(self):
        evidence = self.directory / 'evidence.json'
        stale = {'sources': {'livebench-2.0': {'name': 'LiveBench 2.0, release 2026-10-25', 'release': '20261025', 'url': 'https://old', 'sha256': 'f' * 64,
                                              'rows': 40, 'read': 'by hand'},
                             'bigcodebench': {'url': self.tool.SOURCES['bigcodebench']['url'], 'sha256': 'f' * 64, 'rows': 3}},
                 'models': {'open': {'scores': [{'source': 'livebench-2.0', 'row': 'open-35b', 'values': {'coding': 71.3}}]},
                            'coder': {'scores': [{'source': 'bigcodebench', 'row': 'Coder-7B', 'values': {'complete': 48.8, 'instruct': 40.4}}]}}}
        evidence.write_text(json.dumps(stale), encoding='utf-8')
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(self.tool.check(self.directory, evidence_path=evidence), 1)
        self.assertIn("differs: livebench-2.0: release was '20261025' and is '20261106'", out.getvalue())
        self.assertIn("differs: open: livebench-2.0 'open-35b' was {'coding': 71.3} and is {'coding': 77.8, 'coding_rank': 2, 'overall': 61.13}", out.getvalue())
        self.assertIn('2 scores of 2 models checked against 2 sources: 7 changed, 0 not read', out.getvalue())
        self.assertEqual(json.loads(evidence.read_text()), stale)      # without --write the file stays as it was
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(self.tool.check(self.directory, write=True, evidence_path=evidence), 0)
        updated = json.loads(evidence.read_text())
        self.assertEqual(updated['sources']['livebench-2.0'], {'name': 'LiveBench 2.0, release 2026-11-06', 'release': '20261106',
                                                               'url': 'https://livebench.ai/data/20261106/table.csv', 'sha256': 'a' * 64, 'rows': 2,
                                                               'read': 'by hand'})      # the note of a person is kept: they update it
        self.assertEqual(updated['sources']['bigcodebench']['sha256'], self.tool.sha256(self.directory / 'bigcodebench.json'))
        self.assertEqual(updated['models']['open']['scores'][0]['values'], {'coding': 77.8, 'coding_rank': 2, 'overall': 61.13})
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(self.tool.check(self.directory, evidence_path=evidence), 0)
        self.assertIn('2 scores of 2 models checked against 2 sources: all agree', out.getvalue())

    def test_check_moves_a_score_to_the_newest_release_that_has_its_row_and_records_a_source_it_names(self):
        evidence = self.directory / 'evidence.json'
        evidence.write_text(json.dumps({'sources': {}, 'models': {
            'table': {'scores': [{'source': 'livebench-2025-12-23', 'row': 'alpha', 'values': {'coding': 55.0, 'coding_rank': 1}}]},
            'kept': {'scores': [{'source': 'livebench-2025-12-23', 'row': 'retired', 'values': {'coding': 40.0, 'coding_rank': 2}}]},
            'suite': {'scores': [{'source': 'livebench-2.0-20261025', 'row': 'open-35b', 'values': {'coding': 71.3, 'coding_rank': 1, 'overall': 60.0}}]},
            'dropped': {'scores': [{'source': 'livebench-2.0-20261025', 'row': 'dropped-27b', 'values': {}}]},
            'page-only': {'pages': [{'name': 'A page', 'url': 'https://example.org', 'read_on': '2026-12-09', 'values': {'index': 1}, 'sha256': 'a' * 64}]}}}),
            encoding='utf-8')
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(self.tool.check(self.directory, evidence_path=evidence), 1)
        self.assertIn("differs: table: livebench-2025-12-23 'alpha' is also in the newer livebench-2026-01-08: the newest release that has a model counts", out.getvalue())
        self.assertIn("differs: suite: livebench-2.0-20261025 'open-35b' is also in the newer livebench-2.0", out.getvalue())
        self.assertIn('differs: livebench-2026-01-08: named by a score of table and not recorded under sources', out.getvalue())
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(self.tool.check(self.directory, write=True, evidence_path=evidence, today='2026-12-10'), 0)
        updated = json.loads(evidence.read_text())
        self.assertEqual([entry['scores'][0]['source'] for entry in list(updated['models'].values())[:4]],
                         ['livebench-2026-01-08', 'livebench-2025-12-23', 'livebench-2.0', 'livebench-2.0-20261025'])      # a row only the older one has stays
        self.assertEqual(updated['models']['table']['scores'][0]['values'], {'coding': 70.0, 'coding_rank': 1, 'agentic_coding': 45.0})
        self.assertEqual(updated['models']['dropped']['scores'][0]['values'], {'coding': 66.0, 'coding_rank': 2, 'overall': 50.0})
        self.assertEqual(sorted(updated['sources']), ['livebench-2.0', 'livebench-2.0-20261025', 'livebench-2025-12-23', 'livebench-2026-01-08'])
        table = updated['sources']['livebench-2026-01-08']
        self.assertEqual((table['name'], table['read'], table['rows'], table['sha256']),
                         ('LiveBench, release table 2026-01-08', 'File fetched on 2026-12-10.', 3, self.tool.sha256(self.directory / 'livebench-2026-01-08.csv')))
        self.assertTrue(table['measure'] and table['categories_sha256'])
        older = updated['sources']['livebench-2.0-20261025']
        self.assertEqual((older['name'], older['release'], older['sha256'], bool(older['measure'])), ('LiveBench 2.0, release 2026-10-25', '20261025', 'e' * 64, True))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(self.tool.check(self.directory, evidence_path=evidence), 0)      # a model with pages and no scores is no error
        self.assertIn('4 scores of 5 models checked against 4 sources: all agree', out.getvalue())

    def test_an_older_livebench_report_must_hold_the_release_its_key_names(self):
        (self.directory / 'livebench-2.0-20261014.json').write_text((self.directory / 'livebench-2.0-20261025.json').read_text(), encoding='utf-8')
        with self.assertRaisesRegex(self.tool.Lookup, 'holds release 20261025, not 20261014'):
            self.tool.values_of(self.directory, {'source': 'livebench-2.0-20261014', 'row': 'open-35b'})

    def test_bigcodebench_keeps_the_rows_with_a_score_and_ranks_by_the_complete_split(self):
        self.assertEqual(sorted(self.tool.bigcodebench(self.directory)), ['Chat-only', 'Coder-7B', 'Hosted'])      # a row without any score is no row
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.tool.main(['rank', '--dir', str(self.directory), '--source', 'bigcodebench'])
        self.assertEqual(out.getvalue().strip().splitlines(), [
            '== bigcodebench: 3 rows with a score, by the complete split', 'model | parameters in billions | complete | instruct | date',
            'Hosted | - | 60.0 | - | -', 'Coder-7B | 7 | 48.8 | 40.4 | 2024-11-12', 'Chat-only | 9 | - | 55.0 | -'])      # no complete score: last

    def test_check_fails_for_a_row_or_a_source_that_cannot_be_read_even_with_write(self):
        evidence = self.directory / 'evidence.json'
        evidence.write_text(json.dumps({'sources': {'aider-edit': {'url': 'https://x', 'sha256': 'f' * 64, 'rows': 1}},
                                        'models': {'gone': {'scores': [{'source': 'bigcodebench', 'row': 'Absent', 'values': {'complete': 1}}]}}}), encoding='utf-8')
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(self.tool.check(self.directory, write=True, evidence_path=evidence), 1)
        self.assertIn('differs: aider-edit: not read from', out.getvalue())      # this fixture has no aider-edit.yml
        self.assertIn("differs: gone: bigcodebench 'Absent': bigcodebench: no row 'Absent'", out.getvalue())

    def test_rank_prints_every_source_it_can_read_and_names_the_others(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(self.tool.main(['rank', '--dir', str(self.directory)]), 0)
        text = out.getvalue()
        self.assertIn('== livebench-2.0: release 20261106, 2 rows; open-weight rows only', text)
        sections = [line.split(':')[0][3:] for line in text.splitlines() if line.startswith('== ')]
        self.assertEqual(sections, ['livebench-2.0', 'livebench-2.0-20261025', *(f'livebench-{release}' for release in reversed(self.tool.LIVEBENCH_RELEASES)),
                                    'bigcodebench', 'aider-edit', 'aider-polyglot', 'aider-quantization', 'livecodebench'])
        self.assertIn('  2 | open-35b | 77.8 | 61.13 | catalog | open | Org/Open | 31.8', text)
        self.assertNotIn('closed |', text)      # a model without open weights is not a candidate
        self.assertIn('  1 | alpha | 70.0 | 45.0', text)
        self.assertIn('Coder-32B | 16.4 | 99.6 | whole | 2024-12-26', text)
        self.assertIn('Solver | 50.0 | 2 | 0.0 | 1', text)      # one of its two problems is dated after 2025-01-01
        self.assertIn('== aider-edit: not read:', text)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.tool.main(['rank', '--dir', str(self.directory), '--source', 'livebench-2026-01-08', '--match', 'GAM'])
        self.assertEqual(out.getvalue().strip().splitlines()[-1], '  3 | gamma | 55.25 | 10.0')

    def test_fetch_writes_every_public_source_under_the_name_the_other_commands_read(self):
        asked = []
        target = self.directory / 'fetched'
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(self.tool.fetch(target, get=lambda url: asked.append(url) or b'{}'), 0)
        self.assertEqual(len(asked), 2 * len(self.tool.LIVEBENCH_RELEASES) + 5)
        self.assertTrue(all(url.startswith('https://raw.githubusercontent.com/') for url in asked))
        self.assertEqual(sorted(path.name for path in target.iterdir()),
                         sorted([*(f'livebench-{release}{suffix}' for release in self.tool.LIVEBENCH_RELEASES for suffix in ('.csv', '.categories.json')),
                                 'bigcodebench.json', 'aider-edit.yml', 'aider-polyglot.yml', 'aider-quantization.yml', 'livecodebench.json']))
        self.assertIn('Fetched 27 files', out.getvalue())
        self.assertIn('livebench-2.0.json is not there: write it with scripts/model_discovery.py --json', out.getvalue())


class FileListingTests(unittest.TestCase):
    def setUp(self):
        self.tool = tool()

    def test_a_quantization_selects_its_own_weight_files_only(self):
        listing = dict.fromkeys(['M-Q4_K_M.gguf', 'M-UD-Q4_K_M.gguf', 'M-IQ4_XS.gguf', 'M-Q4_K_L.gguf', 'mmproj-M-Q4_K_M.gguf', 'M-Q4_K_M.txt',
                                 'mtp-M-Q4_K_M.gguf', 'drafts/dflash-M-Q4_K_M.gguf', 'dspark-M-Q4_K_M.gguf',
                                 'm.q8_0.gguf', 'Q5_K_M/M-Q5_K_M-00001-of-00002.gguf', 'Q5_K_M/M-Q5_K_M-00002-of-00002.gguf'], (1, 'b' * 64))
        select = self.tool.weight_files
        self.assertEqual(sorted(select(listing, 'Q4_K_M')), ['M-Q4_K_M.gguf'])
        self.assertEqual(sorted(select(listing, 'UD-Q4_K_M')), ['M-UD-Q4_K_M.gguf'])
        self.assertEqual(sorted(select(listing, 'IQ4_XS')), ['M-IQ4_XS.gguf'])
        self.assertEqual(sorted(select(listing, 'Q8_0')), ['m.q8_0.gguf'])      # the case of a file name does not matter
        self.assertEqual(len(select(listing, 'Q5_K_M')), 2)
        self.assertEqual(select(listing, 'Q4_K'), {})
        # Only the name of a file marks a drafter. A folder of that name, or a model that has the layer built in, stays in
        # sight, so that a repository with several candidates ends as "several files match" and never loses one silently.
        kept = ['MTP-Q4_K_M/M-Q4_K_M.gguf', 'M-MTP-Q4_K_M.gguf', 'mtp/M-Q4_K_M.gguf']
        self.assertEqual(sorted(select(dict.fromkeys(kept, (1, 'b' * 64)), 'Q4_K_M')), sorted(kept))

    def test_files_reports_the_listing_the_tier_and_what_must_be_checked(self):
        matrix = {'models': [
            {'id': 'small-one', 'tier': 'small', 'quantization': 'Q4_K_M', 'source': 'Org/Small-GGUF'},
            {'id': 'grown', 'tier': 'small', 'quantization': 'Q8_0', 'source': 'Org/Small-GGUF'},      # 8 GiB: medium, not small
            {'id': 'huge', 'tier': '2xlarge', 'quantization': 'Q5_K_M', 'source': 'Org/Huge-GGUF'},      # two parts of 45 GiB
            {'id': 'torn', 'tier': '2xlarge', 'quantization': 'Q6_K', 'source': 'Org/Huge-GGUF'},      # one part of three is listed
            {'id': 'absent', 'tier': 'large', 'quantization': 'Q4_K_M', 'source': 'Org/Huge-GGUF'}]}
        net = FakeNet({'Org/Small-GGUF': {'Small-Q4_K_M.gguf': 4 * GIB, 'Small-Q8_0.gguf': 8 * GIB, 'mmproj-Small-Q8_0.gguf': GIB},
                       'Org/Huge-GGUF': {'Q5_K_M/Huge-Q5_K_M-00001-of-00002.gguf': 45 * GIB, 'Q5_K_M/Huge-Q5_K_M-00002-of-00002.gguf': 45 * GIB,
                                         'Huge-Q6_K-00001-of-00003.gguf': 40 * GIB}})
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / 'out/files.json'
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                self.assertEqual(self.tool.files(target, net=net, matrix=matrix, pinned={}), 1)
            found = {entry['label']: entry for entry in json.loads(target.read_text())['files']}
        self.assertEqual(found['small-one-q4_k_m'], {
            'label': 'small-one-q4_k_m', 'repository': 'Org/Small-GGUF', 'revision': REVISION, 'quantization': 'Q4_K_M',
            'files': [{'path': 'Small-Q4_K_M.gguf', 'bytes': 4 * GIB, 'sha256': 'b' * 64}], 'weight_bytes': 4 * GIB, 'weight_gib': 4.0, 'split': False,
            'tiers': dict.fromkeys(self.tool.SYSTEMS, 'small'), 'planned_tier': 'small', 'problems': [], 'head': REVISION, 'pinned': False,
            'license': 'apache-2.0', 'gated': False})
        self.assertEqual(found['grown-q8_0']['problems'], ['the matrix says small, the weights are ' + ', '.join(f'medium on {system}' for system in self.tool.SYSTEMS)])
        self.assertEqual((found['huge-q5_k_m']['weight_gib'], found['huge-q5_k_m']['split'], found['huge-q5_k_m']['problems']), (90.0, True, []))
        self.assertEqual(found['torn-q6_k']['problems'][0], 'the parts of the split file are not one complete set')
        self.assertEqual(found['absent-q4_k_m']['problems'], ['no .gguf file of Q4_K_M in the listing'])
        lines = out.getvalue().splitlines()
        self.assertEqual(lines[0], f'small | small-one-q4_k_m | Org/Small-GGUF@{REVISION[:12]} | Small-Q4_K_M.gguf | {4 * GIB:,} bytes (4.00 GiB) | ok')
        self.assertIn('Q5_K_M/Huge-Q5_K_M-00001-of-00002.gguf and 1 more parts', lines[2])
        self.assertEqual(lines[-1], '2 of 5 files are as the matrix plans them; 3 to check')

    def test_a_file_the_catalog_pins_is_read_at_the_pinned_commit_and_compared_with_the_pin(self):
        old, size = 'd' * 40, 30 * GIB
        matrix = {'models': [{'id': 'big', 'tier': 'xlarge', 'quantization': 'Q8_0', 'source': 'Org/Big-GGUF', 'artifact': 'big'},
                             {'id': 'big', 'tier': 'large', 'quantization': 'Q4_K_M', 'source': 'Org/Big-GGUF'},
                             {'id': 'lost', 'tier': 'xlarge', 'quantization': 'Q8_0', 'source': 'Org/Big-GGUF', 'artifact': 'lost'}]}
        net = FakeNet({'Org/Big-GGUF': {'Big-Q8_0.gguf': 31 * GIB, 'Big-Q4_K_M.gguf': 16 * GIB}},      # the newest commit has a re-quantized Q8_0
                      pinned={('Org/Big-GGUF', old): {'Big-Q8_0.gguf': size}})
        pin = {'big': {'model_id': 'big', 'source_repo': 'Org/Big-GGUF', 'source_revision': old, 'precision': 'Q8_0',
                       'files': [{'path': 'Big-Q8_0.gguf', 'bytes': size, 'sha256': 'b' * 64}]}}
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(self.tool.files(net=net, matrix=matrix, pinned=pin), 1)      # the third row names a pin the catalog lacks
        lines = out.getvalue().splitlines()
        self.assertEqual(lines[0], f'xlarge | big-q8_0 | Org/Big-GGUF@{old[:12]} pinned | Big-Q8_0.gguf | {size:,} bytes (30.00 GiB) | ok; '
                                   f'the repository is at {REVISION[:12]} now')
        self.assertEqual(lines[1], f'large | big-q4_k_m | Org/Big-GGUF@{REVISION[:12]} | Big-Q4_K_M.gguf | {16 * GIB:,} bytes (16.00 GiB) | ok')
        self.assertIn('CHECK: the catalog pins no artifact lost', lines[2])
        self.assertEqual(net.asked, [('Org/Big-GGUF', old), ('Org/Big-GGUF', REVISION)])      # one listing for each commit, asked once
        changed = dict(pin, big=dict(pin['big'], files=[{'path': 'Big-Q8_0.gguf', 'bytes': size, 'sha256': 'f' * 64}]))
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(self.tool.files(net=FakeNet(net.repositories, net.pinned), matrix={'models': matrix['models'][:1]}, pinned=changed), 1)
        self.assertIn('CHECK: the catalog pins other files for big: Org/Big-GGUF Big-Q8_0.gguf', out.getvalue())

    def test_a_failed_lookup_is_reported_for_its_file_and_fails_the_command(self):
        class Refusing(FakeNet):
            def revision(self, repo, revision='main'):
                raise ValueError('refusing to fetch')
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = self.tool.files(net=Refusing({}), matrix={'models': [{'id': 'm', 'tier': 'small', 'quantization': 'Q4_K_M', 'source': 'Org/M'}]}, pinned={})
        self.assertEqual(code, 1)
        self.assertIn('small | m-q4_k_m | Org/M@? | - | - | CHECK: the lookup failed: refusing to fetch', out.getvalue())


class CheckedInEvidenceTests(unittest.TestCase):
    def test_the_evidence_file_names_only_sources_and_fields_the_tool_reads(self):
        module = tool()
        evidence = json.loads((EXPERIMENT / 'model-evidence.json').read_text(encoding='utf-8'))
        for key, source in evidence['sources'].items():
            with self.subTest(source=key):
                if module.LIVEBENCH2_KEY.fullmatch(key):
                    self.assertRegex(source['release'], r'^\d{8}$')
                else:
                    self.assertEqual(source['url'], module.SOURCES[key]['url'])
                    self.assertEqual('categories_sha256' in source, module.SOURCES[key]['kind'] == 'livebench')
        for name, entry in evidence['models'].items():
            for score in entry.get('scores', []):
                with self.subTest(model=name, row=score['row']):
                    self.assertIn(score['source'], evidence['sources'])      # a score names a source whose bytes are recorded


if __name__ == '__main__':
    unittest.main()
