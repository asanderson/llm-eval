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
        self.assertEqual(ordered(jobs), ordered(jobs + [job('sixth', 1)]))
        self.assertNotEqual(rankings.render(jobs), rankings.render(jobs + [job('new', 10, .01)]))

    def test_only_complete_scored_measurements_and_matching_versions(self):
        bad = [job('bad', 10, **delta) for delta in [
            {'status': 'failed'}, {'synthetic': True}, {'mode': 'projection'}, {'mode': 'replay'},
            {'errors': 1}, {'ranked': False}, {'class': 'score-only'}, {'class': 'legacy'}, {'class': 'invalid'},
            {'quality': None}, {'observation': {**job()['observation'], 'completed': 9}}]]
        self.assertEqual(list(rankings.cohorts(bad)), [])
        self.assertEqual(ordered([job('a'), job('b'), job('different', 10, output_cap=99)]),
                         [('a', .8), ('b', .8)])

    def test_a_variability_lane_job_earns_no_place(self):
        def summary(model, **row):
            return job(model, experiment='summarization', mode='evaluate',
                       task_scores=[{'distinct_tasks': 5, 'proxy_pass_rate': .8, 'key_fact_recall': .9, **row}])
        lane = {'varied': 'seed', 'trials_per_task': 4, 'tasks': 5, 'pass_every_trial': 3, 'pass_any_trial': 5,
                'mixed_tasks': 2, 'incomplete_tasks': 0}
        self.assertEqual(ordered([summary('plain'), summary('sampled', variability=lane)]), [('plain', .8)])
        self.assertEqual(ordered([summary('plain'), summary('other')]), [('other', .8), ('plain', .8)])

    def test_tie_count_includes_eligible_pairs_outside_five_and_excludes_variants(self):
        runs = [job(str(i), 10, i) for i in range(7)]
        runs += [job('0-json', 10, 8, model_key='0'), job('other', 9), job('bad', status='failed')]
        page = rankings.render(runs)
        self.assertIn('Best quality · 7 of 8 eligible pairs', page)
        self.assertEqual(page.count('| 5 |'), 1)

    def test_workload_views_do_not_change_the_registered_mix(self):
        def embed(model, suite, context=8192):
            row = dict(suite={'id': suite}, planned_queries=5, scored_queries=5, ndcg_at_10=.8, recall_at_10=.5)
            return job(model, experiment='embedding-models', mode='retrieval', task_scores=[row], context=context)
        suites = rankings.AGGREGATES['embedding-models']
        runs = [embed(model, suite) for suite in suites for model in 'abcdef']
        def section(jobs):
            return rankings.render(jobs).split('## Embedding models')[1].split('## Hardware fit')[0]
        combined = section(runs).split('<details>')[0]
        self.assertIn('Best quality · 6 of 6 eligible pairs', combined)
        for model in ('a', 'extra'):
            page = section(runs + [embed(model, 'new-suite')])
            self.assertEqual(combined, page.split('<details>')[0])
            self.assertIn('new-suite (5 queries', page.split('<details>')[1])
        self.assertIn('No aggregate. Missing eligible evidence', section(runs[:6]))
        mismatch = runs[6:] + [embed('a', suites[0], 512)]
        self.assertIn('No aggregate. Selected workloads', section(mismatch))
        both = section(runs + [embed('a', suites[0], 512)])
        self.assertEqual(combined, both.split('<details>')[0])
        self.assertIn('512 context tokens', both)
        self.assertEqual(both.count('| Rank |'), 5)

    def test_content_caps_from_published_parameters_keep_cohorts_separate(self):
        import json
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            bundle = Path(tmp) / 'docs/results/categorization/run'
            bundle.mkdir(parents=True)
            manifest = dict(experiment_id='categorization', publication_id='run', created_utc='2026-01-01')
            (bundle / 'manifest.json').write_text(json.dumps(manifest), encoding='utf-8')
            records = [dict(job_id=str(i), parameters=dict(max_output_tokens=cap, config=config))
                       for i, (cap, config) in enumerate([(128, {}), (256, {}), (256, {'max_output_tokens': 128})])]
            (bundle / 'resolved-config.json').write_text(json.dumps({'jobs': records}), encoding='utf-8')
            caps = {j['job_id']: j['output_cap'] for j in rankings.collect(tmp)}
        self.assertEqual(caps, {'0': 128, '1': 256, '2': 128})
        row = dict(classification_mode='single-label', unique_tasks=5, macro_f1=.7, accuracy=.8)
        runs = [job(i, experiment='categorization', mode='single-label', task_scores=[row], output_cap=cap)
                for i, cap in caps.items()]
        self.assertEqual(ordered(runs), [('0', .7), ('2', .7)])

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

    def test_each_entity_suite_gets_its_own_table_and_needs_every_text(self):
        def entities(model, suite, f1, texts=5, exact=.5):
            row = dict(benchmark='entity-recognition-' + suite, texts=texts, micro_f1=f1, exact_text_share=exact)
            seen = {**job()['observation'], 'suites': {suite: ['sha']}}
            return job(model, experiment='entity-recognition', mode='extraction', ranked=False, task_scores=[row], observation=seen)
        runs = [entities('a', 'original-v1', .9), entities('b', 'original-v1', .9, exact=.6), entities('a', 'crossner-ai-test', .4)]
        self.assertEqual({next(iter(g.values())).workload: ordered(list(r.job for r in g.values())) for g in rankings.cohorts(runs)},
                         {'original-v1': [('b', .9), ('a', .9)], 'crossner-ai-test': [('a', .4)]})
        page = rankings.render(runs).split('## Entity recognition')[1].split('## Hardware fit')[0]
        self.assertEqual(page.count('| Rank |'), 2)      # a model that has run only one suite still ranks there
        for change in ({'texts': 4}, {'micro_f1': None}, {'exact_text_share': None}, {'synthetic': True}):
            with self.subTest(change=change):
                run = entities('a', 'original-v1', .9)
                self.assertEqual(list(rankings.cohorts([{**run, 'task_scores': [{**run['task_scores'][0], **change}]}])), [])

    def test_financial_suites_rank_by_accuracy_apart_and_need_every_question(self):
        def answers(model, suite, accuracy, seconds=1, questions=5):
            row = dict(benchmark='financial-analysis-' + suite, questions=questions, accuracy=accuracy)
            seen = {**job()['observation'], 'suites': {suite: ['sha']}, 'wall_s': seconds}
            return job(model, experiment='financial-analysis', mode='report-qa', ranked=False, task_scores=[row], observation=seen)
        runs = [answers('a', 'original-v1', .5, 2), answers('b', 'original-v1', .5, 1), answers('c', 'finqa-test', .3)]
        self.assertEqual({next(iter(g.values())).workload: ordered(list(r.job for r in g.values())) for g in rankings.cohorts(runs)},
                         {'original-v1': [('b', .5), ('a', .5)], 'finqa-test': [('c', .3)]})
        page = rankings.render(runs).split('## Financial analysis')[1].split('## Hardware fit')[0]
        self.assertEqual(page.count('| Rank |'), 2)
        for change in ({'questions': 4}, {'accuracy': None}, {'synthetic': True}):
            with self.subTest(change=change):
                run = answers('a', 'original-v1', .5)
                self.assertEqual(list(rankings.cohorts([{**run, 'task_scores': [{**run['task_scores'][0], **change}]}])), [])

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

    def test_code_beyond_vram_takes_its_hidden_tests_from_the_later_grade_job(self):
        def ranked(records):
            return ordered(records) if list(rankings.cohorts(records)) else []
        row = dict(job_id='run', attempt_id='a1', graded_tasks=0, distinct_tasks=5, tier='xlarge',
                   placement_verdict='offloaded_resident', pass_at_1=None, static_pass_rate=1)
        run = job(experiment='code-generation', mode='generate', ranked=False, task_scores=[row])
        self.assertEqual(ranked([run]), [])      # a run without hidden tests is not ranked
        tested = dict(kind='grade', graded_job_id='run', graded_attempt_id='a1', graded_tasks=5, distinct_tasks=5,
                      tier='xlarge', placement_verdict='offloaded_resident', pass_at_1=.8, static_pass_rate=1)
        grade = job(experiment='code-generation', mode='grade', ranked=False, job_id='grade', report='exp/grade/README.md',
                    task_scores=[tested])
        self.assertEqual(ranked([grade]), [])      # a grade job is no measurement of its own
        self.assertEqual(ranked([run, grade]), [('m', .8)])      # ranked once, as the run, with the grade job's result
        self.assertEqual(ranked([grade, run]), [('m', .8)])
        newer = {**grade, 'created': '2026-01-02', 'task_scores': [{**tested, 'pass_at_1': .4}]}
        self.assertEqual(ranked([run, newer, grade]), [('m', .4)])      # the newest grade job of the attempt
        for change in ({'graded_attempt_id': 'a0'}, {'graded_job_id': 'other'}, {'graded_tasks': 4}, {'distinct_tasks': 4}):
            with self.subTest(change=change):
                self.assertEqual(ranked([run, {**grade, 'task_scores': [{**tested, **change}]}]), [])
        for change in ({'model': 'other'}, {'harness': 'koboldcpp'}, {'status': 'failed'}, {'synthetic': True}):
            with self.subTest(change=change):
                self.assertEqual(ranked([run, {**grade, **change}]), [])
        own = {**run, 'task_scores': [{**row, 'graded_tasks': 4, 'pass_at_1': .5}]}
        self.assertEqual(ranked([own, grade]), [])      # a run that tested part of its programs is judged by its own row
        elsewhere = {**grade, 'hardware': 'another-host'}      # the page ranks by hardware: the grade job may lie under another
        page = rankings.render([run, elsewhere])
        self.assertIn('| 1 | m |', page)
        self.assertEqual(page.count('No complete, eligible measurement yet.'), 1)      # the grade job alone ranks nothing there
        self.assertNotIn('| 1 | m |', rankings.render([run]))

    def test_experiment_links_survive_reindexing(self):
        root = Path(__file__).resolve().parents[1]
        page = (root / rankings.PAGE).read_text(encoding='utf-8')
        for exp, (name, *_) in EXPERIMENTS.items():
            link = f'docs/RANKINGS.md#{exp}'
            self.assertIn(link, experiment_guide([]))
            self.assertIn(link, (root / 'experiments' / exp / 'README.md').read_text(encoding='utf-8'))
            self.assertIn(f'## {name}\n', page)
        for path in re.findall(r'\]\((results/[^ )#]+)', page):      # without the anchor of a section
            self.assertTrue((root / 'docs' / path).is_file(), path)


class LadderRungTests(unittest.TestCase):
    def jobs(self):
        rung = {'id': 'toy', 'precision': 'Q4_K_M', 'reference': False}
        reference = {'id': 'toy', 'precision': 'Q8_0', 'reference': True}
        return [job('toy-q4', 10, ladder=rung), job('toy-q8', 9, ladder=reference), job('plain', 8, ladder=None), job('older', 7)]

    def test_a_ladder_rung_other_than_the_reference_earns_no_place_unless_asked(self):
        self.assertEqual(ordered(self.jobs()), [('toy-q8', .9), ('plain', .8), ('older', .7)])
        asked = rankings.top_five('model-offloading', list(rankings.cohorts(self.jobs(), ladder_rungs=True)))
        self.assertEqual([runs[0].job['model'] for _, runs, *_ in asked], ['toy-q4', 'toy-q8', 'plain', 'older'])
        self.assertNotIn('toy-q4', rankings.render(self.jobs()))
        self.assertIn('toy-q4', rankings.render(self.jobs(), ladder_rungs=True))

    def test_asking_for_the_rungs_prints_the_guide_and_leaves_the_page(self):
        import contextlib
        import io
        import tempfile
        from llm_eval.reporting.cli import main
        with tempfile.TemporaryDirectory() as tmp:
            page = Path(tmp) / rankings.PAGE
            page.parent.mkdir(parents=True)
            page.write_text('kept\n', encoding='utf-8')
            printed = io.StringIO()
            with contextlib.redirect_stdout(printed):
                code = main(['rank-results', '--ladder-rungs', '--project-root', tmp])
            self.assertEqual(code, 0)
            self.assertTrue(printed.getvalue().startswith('# Top 5 model and server combinations'))
            self.assertEqual(page.read_text(encoding='utf-8'), 'kept\n')
            with self.assertRaises(SystemExit), contextlib.redirect_stderr(io.StringIO()):
                main(['index-results', '--ladder-rungs', '--project-root', tmp])


if __name__ == '__main__':
    unittest.main()
