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
        self.assertIsNone(rankings.measure({**run, 'legal_rows': [{**row, 'arm': 'reference'}]}))
        self.assertIsNone(rankings.measure({**run, 'legal_rows': [{**row, 'cohort': {'scorer_version': 'v2'}}]}))      # no version
        self.assertIsNone(rankings.measure({**run, 'class': 'score-only'}))
        # A job of the arm that is not eligible is excluded in the version of an eligible one, with the cause its arm shows.
        version = rankings.measure(run).cohort
        short = {**row['metrics'], 'status.ok': {'value': 15}}
        for patch, reason in (({'suppressed': True}, 'other'), ({'run_status': 'incomplete'}, 'other'), ({'metrics': short}, 'other'),
                              ({'metrics': {**short, 'status.invalid': {'value': 1}}}, 'invalid'),
                              ({'metrics': {**short, 'status.invalid': {'value': 1}, 'status.missing': {'value': 1}}}, 'errors'),
                              ({'run_status': 'incomplete', 'metrics': {**short, 'status.error': {'value': 1}}}, 'errors')):
            found = rankings.measure({**run, 'legal_rows': [{**row, **patch}]})
            self.assertEqual((type(found), found.workload, found.cohort, found.reason), (rankings.Excluded, 'generation', version, reason))
        self.assertEqual(rankings.measure({**run, 'status': 'failed'}).reason, 'other')
        # The line counts the pair without a pass and the pair with an incomplete arm, each once, and not the ranked pair.
        runs = [run, {**run, 'model': 'none', 'model_key': 'none', 'legal_rows': [{**row, 'metrics': {**row['metrics'], 'all_pass_deterministic': {**checks, 'value': 0}}}]},
                {**run, 'model': 'cut', 'model_key': 'cut', 'legal_rows': [{**row, 'run_status': 'incomplete', 'metrics': {**short, 'status.error': {'value': 1}}}]}]
        self.assertEqual(ordered(runs), [('m', .25)])
        self.assertEqual(rankings.not_ranked('legal-models', list(rankings.cohorts(runs))), {'errors': 1, 'other': 1})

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
        partly = rankings.measure({**run, 'task_scores': [{**row, 'graded_tasks': 4}]})      # no result: counted as not ranked
        self.assertEqual((type(partly), partly.reason), (rankings.Excluded, 'other'))
        fit = job(experiment='hardware-fit', mode='measured')
        fit['observation']['fit'] = {'verdict': 'not_in_vram'}
        outside = rankings.measure(fit)
        self.assertEqual((type(outside), outside.reason), (rankings.Excluded, 'other'))
        self.assertEqual(list(rankings.cohorts([fit])), [])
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


# mode, quality metric and the rest of the task-score row of a complete job with five tasks
SCORED = {'categorization': ('single-label', 'macro_f1', dict(classification_mode='single-label', unique_tasks=5, accuracy=.8, taxonomy_sha256='t')),
          'summarization': ('evaluate', 'proxy_pass_rate', dict(distinct_tasks=5, key_fact_recall=.9)),
          'visual-analysis': ('evaluate', 'task_accuracy', dict(unique_tasks=5, field_accuracy=.9)),
          'entity-recognition': ('extraction', 'micro_f1', dict(benchmark='entity-recognition-original-v1', texts=5, exact_text_share=.5)),
          'financial-analysis': ('report-qa', 'accuracy', dict(benchmark='financial-analysis-original-v1', questions=5))}
SINGLE, MULTI = 'single-label', 'multi-label'


def scored(exp, model, quality=.7, **changes):
    """A complete job of a content experiment. A model ID that ends in -json is in the JSON lane, as the index records it,
    and loads the model file of the ID without the suffix."""
    mode, metric, row = SCORED[exp]
    settings = dict(experiment=exp, mode=mode, ranked=False, task_scores=[{**row, metric: quality}],
                    model_key=model.removesuffix('-json'), lane='json' if model.endswith('-json') else 'plain')
    return job(model, **{**settings, **changes})


def labels(model, mode=SINGLE, quality=.7, **changes):
    """A complete categorization job in one of the two label modes."""
    row = {**SCORED['categorization'][2], 'classification_mode': mode, 'macro_f1': quality}
    return scored('categorization', model, **{'mode': mode, 'task_scores': [row], **changes})


def failed(record, cause):
    """The same job as the index records it when it failed with this cause."""
    return {**record, 'status': 'failed', 'failure_cause': cause}


def both_modes(runs):
    """The selected version of each categorization workload, in the order of the combined table."""
    groups = {next(iter(group.values())).workload: group for group in rankings.cohorts(runs)}
    return [groups[name] for name in rankings.AGGREGATES['categorization']]


class ExclusionTests(unittest.TestCase):
    def test_an_incomplete_job_is_excluded_in_the_version_of_an_eligible_job_with_its_cause(self):
        good = labels('m')
        result = rankings.measure(good)
        self.assertIsInstance(result, rankings.Result)
        seen = good['observation']
        for change, reason in (({'status': 'failed', 'failure_cause': 'cap'}, 'cap'), ({'status': 'failed', 'failure_cause': 'invalid'}, 'invalid'),
                               ({'status': 'failed', 'failure_cause': 'cap_and_invalid'}, 'cap_and_invalid'),
                               ({'status': 'failed', 'failure_cause': 'errors'}, 'errors'), ({'status': 'failed', 'failure_cause': 'other'}, 'other'),
                               ({'status': 'failed'}, 'other'),      # a record without the key
                               ({'status': 'failed', 'failure_cause': 'novel'}, 'other'),
                               # A job that counts as succeeded with requests that did not: the cause its request classes give.
                               ({'errors': 2, 'outcomes': {'cap_exhausted': 2, 'correct': 8}}, 'cap'), ({'errors': 1}, 'other'),
                               ({'observation': {**seen, 'completed': 9}, 'outcomes': {'error': 1}}, 'errors'),
                               ({'observation': {**seen, 'observations': 9}}, 'other'),
                               # Complete and not eligible: `other`, whatever the record says about a cause.
                               ({'task_scores': [{**good['task_scores'][0], 'unique_tasks': 4}], 'failure_cause': 'cap'}, 'other'),
                               ({'task_scores': [{**good['task_scores'][0], 'missing_tasks': 1}]}, 'other'),
                               ({'task_scores': [{**good['task_scores'][0], 'variability': {'varied': 'seed'}}]}, 'other')):
            with self.subTest(change=change):
                excluded = rankings.measure({**good, **change})
                self.assertIsInstance(excluded, rankings.Excluded)
                self.assertEqual((excluded.workload, excluded.cohort, excluded.reason), (result.workload, result.cohort, reason))
        other_taxonomy = rankings.measure(failed({**good, 'task_scores': [{**good['task_scores'][0], 'taxonomy_sha256': 'u'}]}, 'cap'))
        self.assertNotEqual(other_taxonomy.cohort, result.cohort)      # the digest still tells the versions apart
        self.assertNotEqual(rankings.measure(failed({**good, 'output_cap': 512}, 'cap')).cohort, result.cohort)
        smoke = rankings.measure(job('ok'))
        broken = rankings.measure(job('bad', status='failed', failure_cause='errors'))
        self.assertEqual((broken.workload, broken.cohort, broken.reason), (smoke.workload, smoke.cohort, 'errors'))

    def test_a_job_that_is_no_measured_attempt_or_has_no_version_is_counted_nowhere(self):
        good = labels('m')
        seen = good['observation']
        for change in ({'synthetic': True}, {'class': 'score-only'}, {'os': None}, {'hardware': 'unknown'}, {'requests': 0},
                       {'observation': {**seen, 'schedule': None}}, {'observation': {**seen, 'suites': {}}},
                       {'task_scores': []}, {'task_scores': good['task_scores'] * 2}, {'mode': 'other-mode'},
                       {'task_scores': [{**good['task_scores'][0], 'synthetic': True}]}):
            for record in ({**good, **change}, failed({**good, **change}, 'cap')):
                with self.subTest(change=change, status=record['status']):
                    self.assertIsNone(rankings.measure(record))
        row = dict(corpus={'words': {'rate': .1, 'reference': 27}}, timing={'rtf': 1})
        speech = job(experiment='transcription', mode='transcribe', ranked=False, task_scores=[row], audio_workload='audio')
        self.assertIsInstance(rankings.measure(speech), rankings.Result)
        # The audio workload is unknown unless every request succeeded: a failed transcription job has no version.
        self.assertIsNone(rankings.measure(failed({**speech, 'audio_workload': None}, 'errors')))
        self.assertIsNone(rankings.measure(failed(job(mode='projection'), 'other')))

    def test_a_version_holds_its_newest_excluded_jobs_and_is_yielded_only_with_a_result(self):
        runs = [labels('ok'), failed(labels('x-json'), 'cap'), failed(labels('x-json', created='2026-01-02'), 'errors'),
                labels('nan', quality=float('nan')), labels('old', created='2025-12-31'), failed(labels('old'), 'invalid')]
        group, = rankings.cohorts(runs)
        self.assertIsInstance(group, rankings.Group)
        self.assertEqual(sorted(group), [('ok', 'ollama'), ('old', 'ollama')])      # the latest eligible run stays, as before
        self.assertEqual({key: excluded.reason for key, excluded in group.excluded.items()},
                         {('x-json', 'ollama'): 'errors', ('nan', 'ollama'): 'other', ('old', 'ollama'): 'invalid'})
        self.assertEqual({excluded.cohort for excluded in group.excluded.values()}, {group['ok', 'ollama'].cohort})
        group, = rankings.cohorts(runs[::-1])
        self.assertEqual(group.excluded['x-json', 'ollama'].reason, 'errors')
        # Three failed jobs at another cap are a version of their own. It has no result: never yielded, never selected.
        elsewhere = [failed(labels(name, output_cap=512), 'cap') for name in 'abc']
        self.assertEqual(list(rankings.cohorts(elsewhere)), [])
        for every in (False, True):
            group, = rankings.cohorts(elsewhere + [labels('ok')], all_versions=every)
            self.assertEqual((list(group), group.excluded), ([('ok', 'ollama')], {}))
        self.assertEqual(rankings.not_ranked('categorization', []), {})


class DefaultLaneTests(unittest.TestCase):
    def test_json_output_is_the_default_lane_of_the_bounded_tasks(self):
        self.assertEqual(rankings.JSON_DEFAULT, ('categorization', 'summarization', 'visual-analysis', 'entity-recognition', 'financial-analysis'))
        for exp in rankings.JSON_DEFAULT:
            with self.subTest(experiment=exp):
                # A better plain score earns no place beside a JSON-lane run of the same file on the same server.
                self.assertEqual(ordered([scored(exp, 'm', .9), scored(exp, 'm-json', .6), scored(exp, 'other', .7)]),
                                 [('other', .7), ('m-json', .6)])
                # A JSON-lane attempt that failed leaves the pair unranked, although its plain run is eligible.
                runs = [scored(exp, 'm', .9), failed(scored(exp, 'm-json', .6), 'cap'), scored(exp, 'other', .7)]
                self.assertEqual(ordered(runs), [('other', .7)])
                self.assertEqual(rankings.not_ranked(exp, list(rankings.cohorts(runs))), {'cap': 1})
                # Without a JSON-lane attempt the plain run ranks as before, whatever lane another pair ran in.
                self.assertEqual(ordered([scored(exp, 'm', .9), scored(exp, 'other-json', .7)]), [('m', .9), ('other-json', .7)])
                # The same file on another server is another pair.
                self.assertEqual(ordered([scored(exp, 'm', .9, harness='lmstudio'), scored(exp, 'm-json', .6)]),
                                 [('m', .9), ('m-json', .6)])
                # A plain run that failed is diagnostic too: the JSON-lane run ranks and nothing is counted.
                runs = [failed(scored(exp, 'm', .9), 'errors'), scored(exp, 'm-json', .6)]
                self.assertEqual((ordered(runs), rankings.not_ranked(exp, list(rankings.cohorts(runs)))), ([('m-json', .6)], {}))

    def test_the_version_is_chosen_by_the_pairs_that_the_default_lane_leaves(self):
        # At cap 768 two pairs have an eligible plain run and a JSON-lane run cut at the cap: neither earns a place there.
        low = [run for model in ('a', 'b') for run in (scored('summarization', model, .9, output_cap=768),
                                                       failed(scored('summarization', model + '-json', .6, output_cap=768), 'cap'))]
        high = [scored('summarization', 'c-json', .7, output_cap=1024)]
        self.assertEqual(ordered(low + high), [('c-json', .7)])      # one rankable pair beats none, although 768 has more results
        self.assertEqual(ordered(low), [])      # the only version is still shown, with its count
        self.assertEqual(rankings.not_ranked('summarization', list(rankings.cohorts(low))), {'cap': 2})
        # Outside the default lane every result counts as before: the version with more pairs is chosen.
        wide = [job('a', 9, output_cap=768), job('b', 8, output_cap=768), job('c', 10, output_cap=1024)]
        self.assertEqual(ordered(wide), [('a', .9), ('b', .8)])

    def test_other_experiments_keep_the_best_variant_of_either_lane(self):
        runs = [job('slow', 10, 8, lane='plain'), job('slow-json', 9, 7, model_key='slow', lane='json'),
                job('late', 8, lane='plain'), job('late-json', status='failed', failure_cause='cap', model_key='late', lane='json')]
        self.assertEqual(ordered(runs), [('slow', 1), ('late', .8)])
        self.assertEqual(rankings.not_ranked('model-offloading', list(rankings.cohorts(runs))), {})
        self.assertNotIn('\nNot ranked:', rankings.render(runs))      # the introduction names the line; no table has one

    def test_a_record_without_a_lane_and_a_hand_built_group_rank_as_before(self):
        runs = [scored('summarization', 'm', .9), scored('summarization', 'm-json', .6)]
        for record in runs:
            del record['lane']
        self.assertEqual(ordered(runs), [('m', .9)])      # one place per model file and server, the better variant
        plain = [dict(group) for group in rankings.cohorts(runs)]      # no `excluded`: a group built by hand
        self.assertEqual([row[1][0].job['model'] for row in rankings.eligible_pairs('summarization', plain)], ['m'])
        self.assertEqual(rankings.not_ranked('summarization', plain), {})


class NotRankedTests(unittest.TestCase):
    def runs(self):
        return [labels('ok', SINGLE), labels('ok', MULTI),
                labels('cut-json', SINGLE), failed(labels('cut-json', MULTI), 'cap'),
                failed(labels('both', SINGLE), 'cap'), failed(labels('both', MULTI), 'invalid'),
                failed(labels('errs', SINGLE), 'errors'), failed(labels('errs', MULTI), 'cap'),
                failed(labels('bad', SINGLE), 'invalid'), labels('bad', MULTI),
                labels('half', SINGLE),
                labels('odd', SINGLE), labels('odd', MULTI, task_scores=[{**SCORED['categorization'][2], 'classification_mode': MULTI,
                                                                          'macro_f1': .7, 'unique_tasks': 4}]),
                labels('split', SINGLE), labels('split', MULTI), labels('split-json', SINGLE),
                labels('diag', SINGLE), labels('diag', MULTI),
                failed(labels('diag-json', SINGLE), 'cap'), failed(labels('diag-json', MULTI), 'cap'),
                labels('fine-json', SINGLE), labels('fine-json', MULTI),
                failed(labels('fine', SINGLE), 'errors'), failed(labels('fine', MULTI), 'errors')]

    def test_each_attempted_pair_without_a_row_has_one_reason(self):
        workloads = both_modes(self.runs())
        self.assertEqual([next(iter(group.values())).workload for group in workloads], [MULTI, SINGLE])
        self.assertEqual(sorted(row[1][0].job['model'] for row in rankings.eligible_pairs('categorization', workloads)), ['fine-json', 'ok'])
        # cut: its JSON run was cut on one workload. diag: its JSON runs were cut, and its complete plain runs are diagnostic.
        # half: one workload only. split: a result on each workload, the JSON run on one and the plain run on the other.
        # odd: complete on both, and not eligible on one for a reason that is none of the four causes.
        self.assertEqual(rankings.not_ranked('categorization', workloads),
                         {'cap': 2, 'cap_and_invalid': 1, 'errors': 1, 'invalid': 1, 'not_every_workload': 2, 'other': 1})
        self.assertEqual(rankings.not_ranked('categorization', workloads[::-1]), rankings.not_ranked('categorization', workloads))
        # On one workload alone no pair can miss a workload.
        single = rankings.not_ranked('categorization', workloads[1:])
        self.assertEqual(single, {'cap': 2, 'errors': 1, 'invalid': 1})      # both and diag; errs; bad

    def test_the_table_counts_the_pairs_that_are_not_ranked_after_its_scope(self):
        lines = rankings.table('categorization', both_modes(self.runs()))
        self.assertIn('**Best quality · 2 of 2 eligible pairs.**', lines[0])
        self.assertEqual(lines[1:4], ['', 'Not ranked: 8 pairs. 2 cut at the output cap · 1 invalid output · 1 cut at the cap and invalid output · '
                                      '1 with request errors · 2 not run on every workload · 1 other', ''])
        self.assertTrue(lines[4].startswith('| Rank |'))
        one = [scored('summarization', 'a'), failed(scored('summarization', 'b-json'), 'invalid')]
        lines = rankings.table('summarization', list(rankings.cohorts(one)))
        self.assertEqual(lines[1:4], ['', 'Not ranked: 1 pair. 1 invalid output', ''])      # nonzero parts only, and the singular
        page = rankings.render(one)
        self.assertIn('\n\nNot ranked: 1 pair. 1 invalid output\n\n| Rank |', page)
        self.assertIn('The Not ranked line of a table counts the pairs of model file and server', page)
        self.assertIn('a pair is represented by its run that asked the server for JSON output when it has one', page)
        self.assertEqual(page, rankings.render(one[::-1]))
        every = rankings.table('summarization', list(rankings.cohorts(one[:1])))
        self.assertFalse(any(line.startswith('Not ranked') for line in every))      # every attempted pair has a row: no line

    def test_an_empty_table_still_counts_the_pairs_that_were_attempted(self):
        lines = rankings.table('categorization', both_modes([labels('x', SINGLE), labels('y', MULTI), failed(labels('y', SINGLE), 'cap')]))
        self.assertEqual(lines, ['No model and server combination completed every workload.', '',
                                 'Not ranked: 2 pairs. 1 cut at the output cap · 1 not run on every workload'])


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
