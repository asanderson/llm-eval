from pathlib import Path
import re
import unittest

from llm_eval.reporting import rankings
from llm_eval.reporting.evidence import Evidence
from llm_eval.reporting.recommend import EXPERIMENTS, experiment_guide


def job(model='m', score=8, seconds=1, **changes):
    record = {
        'experiment': 'model-offloading', 'mode': 'category-smoke', 'hardware': 'h', 'os': 'os',
        'model': model, 'model_key': model, 'harness': 'ollama', 'job_id': model, 'class': None,
        'created': '2026-01-01T00:00:00Z', 'date': '2026-01-01', 'report': f'exp/{model}/README.md',
        'ranked': True, 'synthetic': False, 'status': 'succeeded', 'requests': 10, 'errors': 0,
        'quality': f'{score}/10', 'score': (score, 10), 'context': 4096, 'output_cap': 256,
        'observation': {'completed': 10, 'observations': 10, 'tasks': 5, 'schedule': 'same',
                        'wall_s': seconds, 'suites': {'test': ['suite']}},
    }
    return {**record, **changes}


def ordered(records):
    rows = rankings.top_five(records[0]['experiment'], list(rankings.cohorts(records)))
    return [(runs[0].job['model'], quality) for _, runs, quality, *_ in rows]


class RankingTest(unittest.TestCase):
    def test_quality_before_time_latest_per_variant_and_five_distinct_pairs(self):
        jobs = [job('rerun', 10), job('rerun', 7, created='2026-01-02'), job('fast', 9, .001),
                job('slow', 10, 8), job('slow-json', 10, 7, model_key='slow'),
                job('slow', 10, 6, harness='lmstudio'), job('b', 9), job('a', 9), job('no-time', 9, None)]
        self.assertEqual(ordered(jobs), [('slow', 1), ('slow-json', 1), ('fast', .9), ('a', .9), ('b', .9)])
        self.assertEqual(rankings.render(jobs), rankings.render(jobs[::-1]))
        self.assertEqual(rankings.render(jobs), rankings.render(jobs + [job('sixth', 1)]))
        self.assertNotEqual(rankings.render(jobs), rankings.render(jobs + [job('new', 10, .01)]))

    def test_only_complete_scored_measurements_and_matching_versions(self):
        bad = [job('bad', 10, **delta) for delta in [
            {'status': 'failed'}, {'synthetic': True}, {'mode': 'projection'}, {'mode': 'replay'},
            {'errors': 1}, {'ranked': False}, {'class': 'score-only'}, {'class': 'legacy'}, {'class': 'invalid'},
            {'quality': None}, {'observation': {**job()['observation'], 'completed': 9}}]]
        self.assertEqual(list(rankings.cohorts(bad)), [])
        self.assertEqual(ordered([job('a'), job('b'), job('different', 10, output_cap=99)]),
                         [('a', .8), ('b', .8)])

    def test_subset_and_repetitions_affect_workload_identity(self):
        def schedule(tasks):
            return Evidence(requests=[dict(task_id=t, repetition=i, synthetic=False)
                                      for t, i in tasks]).measured()['schedule']
        self.assertEqual(schedule([('a', 1), ('b', 1)]), schedule([('b', 1), ('a', 1)]))
        self.assertNotEqual(schedule([('a', 1)]), schedule([('b', 1)]))
        self.assertNotEqual(schedule([('a', 1)]), schedule([('a', 2)]))
        self.assertIsNone(schedule([('a', 1), ('a', 1)]))

    def test_group_by_hardware_and_os_and_skip_unmeasured_profiles(self):
        page = rankings.render([job('first'), job('elsewhere', os='linux'), job('fixture', hardware='x', synthetic=True)])
        self.assertEqual(sum(line.startswith('| 1 |') for line in page.splitlines()), 2)
        self.assertIn('Synthetic fixtures only', page)
        self.assertIn('No published jobs yet', page)
        self.assertNotIn('| fixture |', page)

    def test_use_task_scorer_and_require_every_workload(self):
        def embed(model, suite, value):
            row = dict(suite={'id': suite}, planned_queries=5, scored_queries=5, ndcg_at_10=value, recall_at_10=.3)
            return job(model, experiment='embedding-models', mode='retrieval', ranked=False, task_scores=[row])
        runs = [embed('one', 'x', 1), embed('one', 'y', .5), embed('partial', 'x', 1),
                embed('two', 'x', .8), embed('two', 'y', .8), embed('two', 'y', float('nan'))]
        self.assertEqual(ordered(runs), [('two', .8), ('one', .75)])

    def test_lower_wer_then_lower_rtf_and_no_missing_reference(self):
        def speech(model, rate, rtf, key='audio'):
            row = dict(corpus={'words': {'rate': rate, 'reference': 27}}, timing={'rtf': rtf})
            return job(model, experiment='transcription', mode='transcribe', ranked=False,
                       task_scores=[row], audio_workload=key)
        runs = [speech('a', .1, 2), speech('b', .2, .1), speech('c', .1, .3), speech('d', .01, 1, None)]
        self.assertEqual(ordered(runs), [('c', .1), ('a', .1), ('b', .2)])

    def test_legal_arm_must_be_complete_measured_and_unsuppressed(self):
        checks = dict(n=16, missing=0, value=.25)
        row = dict(arm='lexical-eligible', run_status='complete', suppressed=False,
                   cohort=dict(suite_lock_sha256='s', scorer_fingerprint='f', scorer_version='v2'),
                   metrics={'all_pass_deterministic': checks, 'critical_errors': checks, 'status.ok': {'value': 16}})
        run = job(experiment='legal-models', mode='generation', legal={'matters': 16},
                  legal_rows=[row], ranked=False, **{'class': 'measured'})
        self.assertEqual(ordered([run]), [('m', .25)])
        for patch in ({'suppressed': True}, {'arm': 'reference'}, {'run_status': 'incomplete'},
                      {'metrics': {**row['metrics'], 'status.ok': {'value': 15}}}):
            self.assertIsNone(rankings.measure({**run, 'legal_rows': [{**row, **patch}]}))
        self.assertIsNone(rankings.measure({**run, 'class': 'score-only'}))

    def test_code_needs_hidden_tests_and_fit_needs_vram_evidence(self):
        row = dict(graded_tasks=5, distinct_tasks=5, tier='medium', placement_verdict='in_vram',
                   pass_at_1=.6, static_pass_rate=1)
        run = job(experiment='code-generation', mode='generate', ranked=False, task_scores=[row])
        self.assertEqual(ordered([run]), [('m', .6)])
        self.assertIsNone(rankings.measure({**run, 'task_scores': [{**row, 'graded_tasks': 4}]}))
        fit = job(experiment='hardware-fit', mode='measured')
        fit['observation']['fit'] = {'verdict': 'not_in_vram'}
        self.assertIsNone(rankings.measure(fit))
        fit['observation']['fit']['verdict'] = 'in_vram'
        self.assertEqual(ordered([fit]), [('m', .8)])

    def test_experiment_links_survive_reindexing(self):
        root = Path(__file__).resolve().parents[1]
        page = (root / rankings.PAGE).read_text(encoding='utf-8')
        for exp, (name, *_) in EXPERIMENTS.items():
            link = f'docs/RANKINGS.md#{exp}'
            self.assertIn(link, experiment_guide([]))
            self.assertIn(link, (root / 'experiments' / exp / 'README.md').read_text(encoding='utf-8'))
            self.assertIn(f'## {name}\n', page)
        for path in re.findall(r'\]\((results/[^ )]+)', page):
            self.assertTrue((root / 'docs' / path).is_file(), path)


if __name__ == '__main__':
    unittest.main()
