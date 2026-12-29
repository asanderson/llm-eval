"""Offline tests of the nightly ranking comparison and pull request branch."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import textwrap
import unittest

from scripts.ranking_changes import changes

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW = (ROOT / '.github/workflows/experiment-rankings.yml').read_text(encoding='utf-8')
GUIDE = """## Hardware fit

### test-host · native

measured (9 tasks · 27 requests)

| Rank | Model as tested | Server or runtime | Checks passed | Median seconds ↓ | Report |
|---:|---|---|---:|---:|---|
| 1 | first | Ollama | 100.00% | 1.25 | [2026-12-01](results/one/README.md "Job a") |
| 2 | second | LM Studio | 95.00% | 0.42 | [2026-12-01](results/two/README.md "Job b") |
"""


class ComparisonTests(unittest.TestCase):
    def test_only_rankings_and_displayed_metrics_count(self):
        self.assertEqual(changes(GUIDE, GUIDE), [])
        self.assertEqual(changes(GUIDE, GUIDE.replace('12-01', '12-02').replace('one/', 'new/')), [])
        self.assertEqual(changes(GUIDE, GUIDE + '\nMore reading instructions.'), [])
        for old, new in [('first', 'new'), ('Ollama', 'other'), ('1.25', '1.35'), ('95.00%', '94.00%'),
                         ('9 tasks', '8 tasks'), ('| 1 |', '| 3 |')]:
            self.assertEqual(changes(GUIDE, GUIDE.replace(old, new)), [('Hardware fit', 'test-host · native')])
        combined = GUIDE.replace('2026-12-01', '40.00%')
        self.assertTrue(changes(combined, combined.replace('40.00%', '45.00%')))
        self.assertTrue(changes('', GUIDE))
        with self.assertRaisesRegex(ValueError, 'every ranking table'):
            changes(GUIDE, '')

    def test_no_data_states_and_aggregate_availability(self):
        empty = '## Code generation\n\nNo published jobs yet.\n'
        fixture = '## Code generation\n\n### test-host\n\nSynthetic fixtures only. No measured recommendation.\n'
        self.assertEqual(changes(GUIDE, GUIDE + fixture), [('Code generation', 'test-host')])
        self.assertEqual(changes(empty, fixture), [('Code generation', 'all environments'),
                                                   ('Code generation', 'test-host')])
        for status in ('No complete, eligible measurement yet.', 'No recommendation. No eligible run passed.',
                       'No model and server combination completed every workload.', 'No aggregate. Missing suite.'):
            other = '## Code generation\n\n### test-host\n\n' + status
            self.assertEqual(changes(fixture, other), [('Code generation', 'test-host')])
        with self.assertRaisesRegex(ValueError, 'every ranking table'):
            changes(GUIDE, fixture)

    def test_per_workload_tables_and_coverage(self):
        details = '\n<details>\n<summary>Workloads</summary>\n\n' + GUIDE[GUIDE.index('measured'):] + '\n</details>'
        page = GUIDE + '\nNo aggregate. Missing suite B.\n' + details.replace('measured', 'suite A · 3 eligible · 2 tied')
        self.assertEqual(changes(page, page.replace('Workloads', 'Show workloads')), [])
        for old, new in [('suite B', 'suite C'), ('3 eligible', '4 eligible'), ('2 tied', '1 tied'), ('suite A', 'suite X')]:
            with self.subTest(change=new):
                self.assertEqual(changes(page, page.replace(old, new)), [('Hardware fit', 'test-host · native')])
        self.assertTrue(changes(GUIDE, GUIDE + details))
        self.assertTrue(changes(GUIDE + details, GUIDE + details.replace('1.25', '1.24')))

    def test_the_not_ranked_line_is_compared_and_the_workload_description_stays_the_scope(self):
        place = ('Hardware fit', 'test-host · native')
        counted = GUIDE.replace('\n\n| Rank |', '\n\nNot ranked: 2 pairs. 1 cut at the output cap · 1 other\n\n| Rank |')
        self.assertIn('requests)\n\nNot ranked: 2 pairs.', counted)
        self.assertEqual(changes(counted, counted), [])
        self.assertEqual(changes(GUIDE, counted), [place])
        self.assertEqual(changes(counted, counted.replace('2 pairs. 1 cut', '3 pairs. 2 cut')), [place])
        self.assertEqual(changes(counted, counted.replace('9 tasks', '8 tasks')), [place])      # the line before it is still compared
        empty = '## Code generation\n\n### test-host\n\nNo model and server combination completed every workload.\n\nNot ranked: 1 pair. 1 other\n'
        self.assertEqual(changes(empty, empty.replace('1 pair. 1 other', '2 pairs. 2 other')), [('Code generation', 'test-host')])

    def test_the_tie_label_and_the_suite_line_are_compared_and_never_taken_for_the_workload_description(self):
        place = ('Hardware fit', 'test-host · native')
        label = ('**Tied on quality; ordered by speed.** 2 of 2 eligible pairs share the best quality scores, more than 20% of them. '
                 'This test does not separate them: the order among them is by time alone.')
        suite = ('Suite: [category-smoke-coding](TEST_DATA.md#suite-cards) · pilot · the whole suite has 3 tasks from 3 independent sources '
                 '(authored tasks)')
        for paragraphs in ([label], [suite], [label, suite], [label, suite, 'Not ranked: 1 pair. 1 other']):
            with self.subTest(paragraphs=[text.split(' ')[0] for text in paragraphs]):
                page = GUIDE.replace('\n\n| Rank |', '\n\n' + '\n\n'.join(paragraphs) + '\n\n| Rank |')
                self.assertIn('requests)\n\n' + paragraphs[0], page)
                self.assertEqual(changes(page, page), [])
                self.assertEqual(changes(GUIDE, page), [place])      # a paragraph that appears is a change
                # The line before the paragraphs is still the workload description: a change of it alone is seen.
                self.assertEqual(changes(page, page.replace('9 tasks', '8 tasks')), [place])
                for text in paragraphs:      # each paragraph is compared as an item of its own
                    self.assertEqual(changes(page, page.replace(text, text.replace('2 of 2', '3 of 3').replace('3 tasks', '4 tasks')
                                                                .replace('1 pair. 1 other', '2 pairs. 2 other'))), [place])
        both = GUIDE.replace('\n\n| Rank |', '\n\n' + label + '\n\n' + suite + '\n\n| Rank |')
        self.assertEqual(changes(both, both.replace(label + '\n\n', '')), [place])      # the label goes when the test separates again
        self.assertEqual(changes(both, both.replace('pilot · the whole suite has 3 tasks', 'held-out · the whole suite has 120 tasks')), [place])

    def test_the_proxy_calibration_paragraphs_are_compared_and_never_taken_for_the_workload_description(self):
        place = ('Hardware fit', 'test-host · native')
        pending = ('**Proxy not calibrated.** The Checks passed column is an automated check. Its agreement with a human reviewer has not been '
                   'measured: read the rows as candidates for review.')
        keep = ('Proxy calibrated: a blind review of 30 of 1,204 outputs agreed with the Checks passed column on 87% of the outputs compared, '
                'kappa 0.71 ([report](results/proxy-calibration/hardware-fit.md)). Every other output is still awaiting human review.')
        demote = ('**Candidates only; proxy not validated.** A blind review of 30 of 1,204 outputs did not support the Checks passed column as a '
                  'measure of quality ([report](results/proxy-calibration/hardware-fit.md)): raw agreement 53%, kappa 0.07. '
                  'The column stays as a diagnostic.')
        label = ('**Tied on quality; ordered by speed.** 2 of 2 eligible pairs share the best quality scores, more than 20% of them. '
                 'This test does not separate them: the order among them is by time alone.')
        pages = {}
        for name, paragraph in (('pending', pending), ('keep', keep), ('demote', demote)):
            with self.subTest(state=name):
                page = pages[name] = GUIDE.replace('\n\n| Rank |', '\n\n' + paragraph + '\n\n' + label + '\n\n| Rank |')
                self.assertIn('requests)\n\n' + paragraph + '\n\n' + label, page)      # directly after the scope line, before the tie label
                self.assertEqual(changes(page, page), [])
                self.assertEqual(changes(GUIDE.replace('\n\n| Rank |', '\n\n' + label + '\n\n| Rank |'), page), [place])      # the paragraph appears
                # The line before the paragraph is still the workload description: a change of it alone is seen.
                self.assertEqual(changes(page, page.replace('9 tasks', '8 tasks')), [place])
                # The paragraph is an item of its own: a change of its words or its figures alone is seen.
                self.assertEqual(changes(page, page.replace('Checks passed column', 'Pass rate column')), [place])
                self.assertEqual(changes(page, page.replace('2 of 2', '3 of 3')), [place])      # and so is the label after it
        self.assertEqual(changes(pages['keep'], pages['keep'].replace('87%', '88%').replace('kappa 0.71', 'kappa 0.72')), [place])
        # A decision changes the state of the proxy: every change of state is a change of the page.
        for before, after in (('pending', 'keep'), ('pending', 'demote'), ('keep', 'demote')):
            with self.subTest(before=before, after=after):
                self.assertEqual(changes(pages[before], pages[after]), [place])

    def test_equivalent_rerun_repairs_removed_report(self):
        with tempfile.TemporaryDirectory() as tmp:
            docs = Path(tmp)
            for name in ('one', 'two', 'new run'):
                report = docs / 'results' / name / 'README.md'
                report.parent.mkdir(parents=True)
                report.touch()
            rerun = GUIDE.replace('one/', 'new%20run/').replace('12-01', '12-02')
            self.assertEqual(changes(GUIDE, rerun, docs=docs), [])
            (docs / 'results/one/README.md').unlink()
            self.assertEqual(changes(GUIDE, rerun, docs=docs), [('Hardware fit', 'test-host · native')])

    def test_order_and_permissions(self):
        self.assertIn('cron: "17 8 * * *"', WORKFLOW)
        self.assertIn('default: true', WORKFLOW)
        self.assertIn('persist-credentials: false', WORKFLOW)
        self.assertIn('fetch-depth: 0', WORKFLOW)
        self.assertNotIn('pull_request:', WORKFLOW)
        self.assertNotIn(': write', WORKFLOW)
        self.assertEqual(WORKFLOW.count('secrets.UPSTREAM_BUMP_TOKEN'), 1)
        self.assertIn("steps.rank.outputs.changed == 'true' && (github.event_name == 'schedule' || !inputs.dry_run)", WORKFLOW)
        self.assertNotIn('steps.results.outputs', WORKFLOW)
        order = ['Wait for today', 'actions/checkout@', 'verify-results',
                 'rank-results\n', 'ranking_changes.py', 'rank-results --check', 'secrets.UPSTREAM_BUMP_TOKEN']
        self.assertEqual(sorted(order, key=WORKFLOW.index), order)


@unittest.skipIf(os.name == 'nt', 'The workflow runs in Bash on the Ubuntu runner')
class WorkflowTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.env = dict(os.environ, GH_TOKEN='fake', GITHUB_REPOSITORY='example/repo', GITHUB_REPOSITORY_OWNER='example',
                        BASE='main', GITHUB_STEP_SUMMARY=str(self.root / 'summary'), GITHUB_OUTPUT=str(self.root / 'output'),
                        PATH=str(self.root) + os.pathsep + os.environ['PATH'])
        self.git('init', '-b', 'main')
        self.git('config', 'user.name', 'Test')
        self.git('config', 'user.email', 'test@example.com')
        self.page = self.root / 'docs/RANKINGS.md'
        self.page.parent.mkdir()
        self.page.write_text(GUIDE, encoding='utf-8')
        self.git('add', 'docs')
        self.git('commit', '-m', 'initial guide')

    def run_command(self, *args):
        return subprocess.run(args, env=self.env, cwd=self.root, capture_output=True,
                              text=True, check=True, timeout=20).stdout.strip()

    def git(self, *args):
        return self.run_command('git', *args)

    def step(self, label):
        block = WORKFLOW.split('      - name: ' + label, 1)[1].split('        run: |\n', 1)[1]
        return self.run_command('bash', '-c', textwrap.dedent(re.split(r'^      - ', block, flags=re.M)[0]))

    def fake(self, name, script):
        path = self.root / name
        path.write_text('#!/usr/bin/env bash\nset -eu\n' + script, encoding='utf-8')
        path.chmod(0o755)

    def test_schedule_waits_for_all_three(self):
        self.fake('gh', """echo "$*" >> queries
if [[ "$*" == *model-pins.yml* && ! -e waited ]]; then echo in_progress; else echo completed; fi
""")
        self.fake('sleep', 'touch waited')
        self.assertIn('model-pins.yml=in_progress', self.step('Wait for today'))
        queries = (self.root / 'queries').read_text()
        for workflow in ('model-pins', 'model-discovery', 'upstream-pins'):
            self.assertEqual(queries.count('/' + workflow + '.yml/runs'), 2)
        self.assertEqual(queries.count('event=schedule'), 6)

    def test_refresh_includes_results_published_before_an_older_guide_merges(self):
        manifest = self.root / 'docs/results/fit/old-date/manifest.json'
        manifest.parent.mkdir(parents=True)
        manifest.write_text('{"winner":"late"}')
        self.git('add', 'docs')
        self.git('commit', '-m', 'late result')
        self.page.write_text(GUIDE.replace('first', 'earlier'), encoding='utf-8')
        self.git('commit', '-am', 'merge a guide generated before the result')
        self.assertEqual(self.git('log', '-1', '--format=%H', '--', 'docs/RANKINGS.md'), self.git('rev-parse', 'HEAD'))

        # Stub only the archive CLI. Exercise the workflow step and real comparison against HEAD.
        (self.root / 'scripts').mkdir()
        shutil.copy(ROOT / 'scripts/ranking_changes.py', self.root / 'scripts')
        (self.root / 'llm_eval.py').write_text("""import json, sys
from pathlib import Path
manifest = Path('docs/results/fit/old-date/manifest.json')
page = Path('docs/RANKINGS.md')
if sys.argv[1] == 'verify-results':
    json.loads(manifest.read_text())
elif sys.argv[1] == 'rank-results':
    winner = json.loads(manifest.read_text())['winner']
    page.write_text(page.read_text(encoding='utf-8').replace('earlier', winner), encoding='utf-8')
else:
    raise AssertionError(sys.argv)
""")
        label = 'Verify the archive'
        self.step(label)
        self.assertEqual((self.root / 'output').read_text().strip(), 'changed=true')
        self.assertIn('| late |', self.page.read_text(encoding='utf-8'))
        self.git('commit', '-am', 'merge the refreshed guide')
        (self.root / 'output').unlink()
        self.step(label)
        self.assertFalse((self.root / 'output').exists())

    def test_publication_is_scoped_and_idempotent(self):
        self.git('init', '--bare', 'remote.git')
        self.git('remote', 'add', 'origin', str(self.root / 'remote.git'))
        self.git('push', 'origin', 'main')
        self.fake('gh', """case "$1" in
  auth) ;;
  api) if [[ -f open ]]; then echo 42; fi ;;
  pr) echo "$*" >> open; echo "opened PR" ;;
  *) exit 1 ;;
esac
""")
        branch = 'auto/experiment-rankings'

        def publish(name):
            self.page.write_text(GUIDE.replace('first', name), encoding='utf-8')
            self.run_command('bash', str(ROOT / 'scripts/ranking_pr.sh'))
            return self.git('rev-parse', 'origin/' + branch)

        (self.root / 'unrelated').write_text('must stay local')
        self.git('add', 'unrelated')
        initial = publish('winner')
        self.assertEqual(self.git('diff', '--name-only', 'main', initial), 'docs/RANKINGS.md')
        self.git('switch', 'main')
        self.git('branch', '-D', branch)
        self.assertEqual(publish('winner'), initial)
        self.assertIn('already has these rankings', (self.root / 'summary').read_text())
        self.assertNotEqual(publish('newer'), initial)
        self.assertIn('Updated PR #42', (self.root / 'summary').read_text())
        self.assertEqual((self.root / 'open').read_text().count('pr create'), 1)


if __name__ == '__main__':
    unittest.main()
