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
        self.assertIn('**Best quality · 2 of 2 eligible pairs (100%).**', lines[0])
        self.assertTrue(lines[2].startswith('**Tied on quality; ordered by speed.** 2 of 2 eligible pairs'))      # the two pairs tie
        self.assertEqual(lines[3:6], ['', 'Not ranked: 8 pairs. 2 cut at the output cap · 1 invalid output · 1 cut at the cap and invalid output · '
                                      '1 with request errors · 2 not run on every workload · 1 other', ''])
        self.assertTrue(lines[6].startswith('| Rank |'))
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


def on_suite(record, *hashes, **named):
    """The same job on other suites: only the suite hashes of its observation differ. Keywords give the hashes by suite name."""
    return {**record, 'observation': {**record['observation'], 'suites': named or {'test': list(hashes)}}}


def card(name, role='pilot', *hashes, **changes):
    """A suite card with the fields that the top five read."""
    value = {'id': name, 'experiment': 'categorization', 'role': role, 'location': 'repository' if role == 'pilot' else 'outside',
             'suite_sha256': list(hashes), 'items': 14, 'item_unit': 'items', 'independent_sources': 1, 'source_unit': 'authored scenarios'}
    return {**value, **changes}


class TieTests(unittest.TestCase):
    LABEL = ('**Tied on quality; ordered by speed.** {} of {} eligible pairs share the best quality scores, more than 20% of them. '
             'This test does not separate them: the order among them is by time alone.')

    def table(self, tied, total):
        """The jobs and the table of `total` eligible pairs of which the first `tied` share the best score."""
        runs = [job(f'm{i:02d}', 10 if i < tied else 9, i + 1) for i in range(total)]
        return runs, rankings.table('model-offloading', list(rankings.cohorts(runs)))

    def test_the_scope_line_gives_the_share_of_the_tied_pairs(self):
        for tied, total, share in ((2, 2, '100%'), (3, 10, '30%'), (2, 10, '20%'), (1, 1, '100%'), (1, 3, '33%')):
            with self.subTest(tied=tied, total=total):
                _, lines = self.table(tied, total)
                self.assertTrue(lines[0].endswith(f' **Best quality · {tied} of {total} eligible pairs ({share}).**'), lines[0])

    def test_a_table_is_labelled_when_two_or_more_pairs_tie_above_the_agreed_share(self):
        self.assertEqual(rankings.TIE_SHARE, 0.20)
        # 2 of 10 is exactly the agreed share: not labelled. 9 of 44 prints as 20% and is above it: the exact fraction decides.
        for tied, total, labelled in ((2, 2, True), (3, 10, True), (2, 10, False), (1, 1, False), (1, 3, False), (9, 44, True)):
            with self.subTest(tied=tied, total=total):
                runs, lines = self.table(tied, total)
                found = [line for line in lines if line.startswith('**Tied on quality')]
                self.assertEqual(found, [self.LABEL.format(tied, total)] if labelled else [])
                rows = rankings.eligible_pairs('model-offloading', list(rankings.cohorts(runs)))
                self.assertEqual(rankings.tie(rows), (tied, tied / total, labelled))
                if labelled:      # a paragraph of its own, directly after the scope line
                    self.assertEqual(lines[1:4], ['', found[0], ''])
                    self.assertTrue(lines[4].startswith('| Rank |'))
                else:
                    self.assertEqual(lines[1], '')
                    self.assertTrue(lines[2].startswith('| Rank |'))
        self.assertIn('eligible pairs (20%).**', self.table(9, 44)[1][0])
        self.assertEqual(rankings.tie([]), (0, 0.0, False))

    def test_the_label_stands_before_the_not_ranked_line_and_the_page_states_the_rule(self):
        runs = [scored('summarization', 'a'), scored('summarization', 'b'), failed(scored('summarization', 'c-json'), 'invalid')]
        lines = rankings.table('summarization', list(rankings.cohorts(runs)))
        self.assertIn('**Best quality · 2 of 2 eligible pairs (100%).**', lines[0])
        self.assertEqual(lines[1:6], ['', self.LABEL.format(2, 2), '', 'Not ranked: 1 pair. 1 invalid output', ''])
        self.assertTrue(lines[6].startswith('| Rank |'))
        page = rankings.render(runs)
        self.assertIn('eligible pairs (100%).**\n\n**Tied on quality; ordered by speed.** 2 of 2 eligible pairs', page)
        self.assertIn('by time alone.\n\nNot ranked: 1 pair. 1 invalid output\n\n| Rank |', page)
        self.assertIn('where two or more pairs tie and the share is above 20% the table is labelled "Tied on quality; ordered by speed"', page)
        self.assertNotIn('\n**Tied on quality', rankings.render(runs[:1]))      # one best pair: the introduction names the label, no table has it


class SuiteCardTests(unittest.TestCase):
    PILOT = card('toy-pilot-v1', 'pilot', 'suite')
    HELD = card('toy-held-out-v1', 'held-out', 'new', items=240, independent_sources=60, source_unit='conversations')
    LINE = 'Suite: [toy-pilot-v1](TEST_DATA.md#suite-cards) · pilot · the whole suite has 14 items from 1 independent source (authored scenarios)'

    def suite_lines(self, lines):
        return [line for line in lines if line.startswith('Suite: ')]

    def test_a_table_names_the_card_of_its_suite_once_after_the_scope_line(self):
        runs = [labels('a', MULTI), labels('a', SINGLE), labels('b', MULTI), labels('b', SINGLE, quality=.6)]
        lines = rankings.table('categorization', both_modes(runs), [self.PILOT, self.HELD])
        self.assertEqual(lines[1:4], ['', self.LINE, ''])      # both workloads are of one suite: its card is named once
        self.assertTrue(lines[4].startswith('| Rank |'))
        for cards in (None, [], [self.HELD]):      # no card lists the suite hash of these jobs: no line
            with self.subTest(cards=cards):
                self.assertEqual(self.suite_lines(rankings.table('categorization', both_modes(runs), cards)), [])
        self.assertEqual(rankings.table('categorization', both_modes(runs)), rankings.table('categorization', both_modes(runs), []))

    def test_the_suite_line_stands_after_the_label_and_before_the_not_ranked_line(self):
        runs = [scored('summarization', 'a'), scored('summarization', 'b'), failed(scored('summarization', 'c-json'), 'invalid')]
        lines = rankings.table('summarization', list(rankings.cohorts(runs)), [self.PILOT])
        self.assertEqual([line.split(' ')[0] for line in lines[2:7:2]], ['**Tied', 'Suite:', 'Not'])
        self.assertEqual((lines[4], lines[7]), (self.LINE, ''))
        self.assertTrue(lines[8].startswith('| Rank |'))

    def test_a_table_of_two_workloads_names_each_card_and_needs_a_card_for_every_workload(self):
        mixed = [labels('a', MULTI), on_suite(labels('a', SINGLE), 'new')]
        lines = rankings.table('categorization', both_modes(mixed), [self.HELD, self.PILOT])
        self.assertEqual(self.suite_lines(lines), [self.LINE + '; [toy-held-out-v1](TEST_DATA.md#suite-cards) · held-out · '
                                                               'the whole suite has 240 items from 60 independent sources (conversations)'])
        # A table is never described by part of its data.
        self.assertEqual(self.suite_lines(rankings.table('categorization', both_modes(mixed), [self.PILOT])), [])

    def test_a_job_with_several_suites_needs_a_card_for_each(self):
        smoke = [card('toy-coding', 'pilot', 'c', items=3, item_unit='tasks', independent_sources=3, source_unit='authored tasks'),
                 card('toy-math', 'pilot', 'm', items=3, item_unit='tasks', independent_sources=3, source_unit='authored tasks')]
        runs = [on_suite(job('m'), math=['m'], coding=['c'])]
        lines = rankings.table('model-offloading', list(rankings.cohorts(runs)), smoke)
        self.assertEqual(self.suite_lines(lines), ['Suite: [toy-coding](TEST_DATA.md#suite-cards) · pilot · the whole suite has 3 tasks from 3 independent sources (authored tasks); '
                                                   '[toy-math](TEST_DATA.md#suite-cards) · pilot · the whole suite has 3 tasks from 3 independent sources (authored tasks)'])
        self.assertEqual(self.suite_lines(rankings.table('model-offloading', list(rankings.cohorts(runs)), smoke[:1])), [])
        by_hash = {'c': smoke[0], 'm': smoke[1]}
        self.assertEqual(rankings.suite_cards(runs[0], by_hash), smoke)
        self.assertEqual(rankings.suite_cards(runs[0], {'c': smoke[0]}), [])
        self.assertEqual(rankings.suite_cards({**runs[0], 'observation': {}}, by_hash), [])      # a job that recorded no suite
        swapped = on_suite(job('m'), a=['m'], b=['c'])      # the order of the suite names decides, not that of the hashes
        self.assertEqual(rankings.suite_cards(swapped, by_hash), smoke[::-1])

    def test_the_page_names_the_suites_only_when_it_gets_the_cards(self):
        runs = [scored('summarization', 'a')]
        self.assertNotIn('\nSuite: ', rankings.render(runs))
        page = rankings.render(runs, cards=[self.PILOT])
        self.assertIn('eligible pairs (100%).**\n\n' + self.LINE + '\n\n| Rank |', page)
        self.assertIn('The Suite line of a table names the [suite card](TEST_DATA.md#suite-cards)', page)
        self.assertIn('the items and independent sources of the whole suite; a table can run part of a suite', page)

    def test_a_legal_table_names_the_card_of_its_suite_lock(self):
        checks = dict(n=16, missing=0, value=.25)
        row = dict(arm='lexical-eligible', run_status='complete', suppressed=False,
                   cohort=dict(suite_lock_sha256='lock', scorer_fingerprint='f', scorer_version='v2'),
                   metrics={'all_pass_deterministic': checks, 'critical_errors': checks, 'status.ok': {'value': 16}})
        # A legal job records no suite in its observation: its rows name the suite lock.
        run = job(experiment='legal-models', mode='generation', legal={'matters': 16}, legal_rows=[row], ranked=False,
                  observation={**job()['observation'], 'suites': {}}, **{'class': 'measured'})
        smoke = card('toy-legal-smoke', 'pilot', 'lock', items=16, item_unit='matters', independent_sources=8, source_unit='matter families')
        self.assertEqual(rankings.suite_cards(run, {'lock': smoke}), [smoke])
        lines = rankings.table('legal-models', list(rankings.cohorts([run])), [smoke])
        self.assertEqual(self.suite_lines(lines), ['Suite: [toy-legal-smoke](TEST_DATA.md#suite-cards) · pilot · the whole suite has 16 matters '
                                                   'from 8 independent sources (matter families)'])
        self.assertEqual(self.suite_lines(rankings.table('legal-models', list(rankings.cohorts([run])), [self.PILOT])), [])
        other = {**row, 'arm': 'reference', 'cohort': {'suite_lock_sha256': 'a-lock'}}      # every row counts, in sorted order
        self.assertEqual(rankings._suite_hashes({**run, 'legal_rows': [row, other, row]}), ['a-lock', 'lock'])
        self.assertEqual(rankings.suite_cards({**run, 'legal_rows': [row, other]}, {'lock': smoke}), [])      # a lock without a card
        self.assertEqual([rankings._suite_hashes(record) for record in ({}, {'observation': {}}, {'legal_rows': [{}]})], [[], [], []])
        # The suites of the observation come first: the lock is read only where none is recorded.
        self.assertEqual(rankings.suite_cards({**run, 'observation': job()['observation']}, {'lock': smoke, 'suite': self.PILOT}), [self.PILOT])

    def test_a_public_legal_suite_takes_the_table_with_five_pairs_that_pass_a_matter(self):
        checks = dict(n=16, missing=0, value=.25)

        def legal(model, lock, value=.25):
            row = dict(arm='lexical-eligible', run_status='complete', suppressed=False,
                       cohort=dict(suite_lock_sha256=lock, scorer_fingerprint='f', scorer_version='v2'),
                       metrics={'all_pass_deterministic': {**checks, 'value': value}, 'critical_errors': checks, 'status.ok': {'value': 16}})
            return job(model, experiment='legal-models', mode='generation', legal={'matters': 16}, legal_rows=[row], ranked=False,
                       observation={**job()['observation'], 'suites': {}}, **{'class': 'measured'})

        def first(runs):
            return sorted(model for model, _ in next(rankings.cohorts(runs, cards=cards)))
        cards = [card('toy-legal-smoke', 'pilot', 'lock'), card('toy-legal-public', 'public', 'other')]
        old, new = [f'm{i}' for i in range(6)], [f'n{i}' for i in range(5)]
        pilot = [legal(name, 'lock') for name in old]
        self.assertEqual(first(pilot + [legal(name, 'other') for name in new[:4]]), old)      # four pairs: no precedence
        # A pair without a pass on any matter is no eligible pair of a legal table, so it does not count towards the five.
        self.assertEqual(first(pilot + [legal(name, 'other', 0 if name == 'n0' else .25) for name in new]), old)
        self.assertEqual(first(pilot + [legal(name, 'other') for name in new]), new)

    def test_update_reads_the_cards_of_the_checkout(self):
        import contextlib
        import io
        import json
        import tempfile
        from unittest.mock import patch
        value = 'a' * 64
        runs = [on_suite(scored('summarization', 'a'), value)]
        shipped = {'id': 'summarization-toy', 'experiment': 'summarization', 'role': 'pilot', 'location': 'repository',
                   'path': 'suite.json', 'file_sha256': value, 'suite_sha256': [value], 'items': 4, 'item_unit': 'tasks',
                   'independent_sources': 4, 'source_unit': 'documents', 'split_rule': 'No split.', 'frozen_on': None,
                   'license': 'CC0-1.0', 'origin': 'Written for the test.'}
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'docs').mkdir()
            (root / 'catalog').mkdir()
            with patch.object(rankings, 'collect', return_value=runs), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(rankings.update(root), 0)      # a checkout without the catalog: the page as before
                without = (root / rankings.PAGE).read_text(encoding='utf-8')
                (root / 'catalog/suites.json').write_text(json.dumps({'schema_version': 1, 'suites': [shipped]}), encoding='utf-8')
                self.assertEqual(rankings.update(root, check=True), 1)
                self.assertEqual(rankings.update(root), 0)
            page = (root / rankings.PAGE).read_text(encoding='utf-8')
        self.assertEqual(without, rankings.render(runs))
        self.assertIn('\n\nSuite: [summarization-toy](TEST_DATA.md#suite-cards) · pilot · the whole suite has 4 tasks from 4 independent sources (documents)\n\n| Rank |', page)


class SuitePrecedenceTests(unittest.TestCase):
    def setUp(self):
        self.pilot = [scored('summarization', f'p{i}') for i in range(6)]
        self.new = [on_suite(scored('summarization', f'h{i}'), 'new') for i in range(5)]
        self.cards = [card('toy-pilot-v1', 'pilot', 'suite'), card('toy-held-out-v1', 'held-out', 'new')]
        self.old_models, self.new_models = [f'p{i}' for i in range(6)], [f'h{i}' for i in range(5)]

    def versions(self, runs, cards=None):
        """The models of each version of the workload, in the order in which the versions are selected."""
        return [sorted(model for model, _ in group) for group in rankings.cohorts(runs, all_versions=True, cards=cards)]

    def test_a_held_out_or_public_version_with_five_pairs_comes_before_a_pilot_with_more(self):
        runs = self.pilot + self.new
        self.assertEqual(rankings.TOP, 5)
        for cards in (None, []):      # without cards the order is by pairs alone, as before
            with self.subTest(cards=cards):
                self.assertEqual(self.versions(runs, cards), [self.old_models, self.new_models])
        self.assertEqual(self.versions(runs, self.cards), [self.new_models, self.old_models])
        self.assertEqual(self.versions(runs[::-1], self.cards), [self.new_models, self.old_models])
        public = [self.cards[0], card('toy-public-v1', 'public', 'new')]
        self.assertEqual(self.versions(runs, public), [self.new_models, self.old_models])
        selected, = rankings.cohorts(runs, cards=self.cards)      # the first version alone is selected
        self.assertEqual(sorted(model for model, _ in selected), self.new_models)

    def test_four_pairs_a_pilot_card_or_a_suite_without_a_card_take_no_precedence(self):
        self.assertEqual(self.versions(self.pilot + self.new[:4], self.cards), [self.old_models, self.new_models[:4]])
        both_pilots = [self.cards[0], card('toy-second-pilot', 'pilot', 'new')]
        self.assertEqual(self.versions(self.pilot + self.new, both_pilots), [self.old_models, self.new_models])
        self.assertEqual(self.versions(self.pilot + self.new, self.cards[:1]), [self.old_models, self.new_models])
        partly = [on_suite(run, first=['new'], second=['no-card']) for run in self.new]      # one of its two suites has no card
        self.assertEqual(self.versions(self.pilot + partly, self.cards), [self.old_models, self.new_models])
        mixed = [on_suite(run, first=['new'], second=['suite']) for run in self.new]      # a held-out suite and a pilot suite
        self.assertEqual(self.versions(self.pilot + mixed, self.cards), [self.old_models, self.new_models])
        # A full top five means five model files: here five published IDs in the plain lane are four files.
        twin = on_suite(scored('summarization', 'h3-q8', model_key='h3'), 'new')
        self.assertEqual(self.versions(self.pilot + self.new[:4] + [twin], self.cards),
                         [self.old_models, ['h0', 'h1', 'h2', 'h3', 'h3-q8']])

    def test_several_held_out_versions_come_before_the_pilot_in_the_order_of_their_pairs(self):
        wide = [on_suite(scored('summarization', f'w{i}', output_cap=512), 'new') for i in range(6)]
        more = [scored('summarization', f'p{i}') for i in range(7)]
        wide_models, more_models = [f'w{i}' for i in range(6)], [f'p{i}' for i in range(7)]
        self.assertEqual(self.versions(more + self.new + wide, self.cards), [wide_models, self.new_models, more_models])
        self.assertEqual(self.versions(more + self.new + wide, None), [more_models, wide_models, self.new_models])
        # A held-out version with five pairs of which one scored nothing still has five eligible pairs.
        weak = self.new[:4] + [on_suite(scored('summarization', 'h4', 0), 'new')]
        self.assertEqual(self.versions(self.pilot + weak, self.cards), [self.new_models, self.old_models])
        # Five results, of which one is the plain run of a pair whose JSON-lane run was cut: four pairs after the default-lane rule.
        cut = self.new[:4] + [on_suite(scored('summarization', 'h4'), 'new'), on_suite(failed(scored('summarization', 'h4-json'), 'cap'), 'new')]
        self.assertEqual(self.versions(self.pilot + cut, self.cards), [self.old_models, self.new_models])

    def test_the_page_shows_the_held_out_table_once_it_has_a_full_top_five(self):
        def section(runs, cards):
            return rankings.render(runs, cards=cards).split('## Summarization')[1].split('## Tool use')[0]
        before, after = section(self.pilot + self.new, None), section(self.pilot + self.new, self.cards)
        self.assertEqual((before.count('| 1 | p0 |'), before.count('| 1 | h0 |')), (1, 0))
        self.assertEqual((after.count('| 1 | p0 |'), after.count('| 1 | h0 |')), (0, 1))
        self.assertIn('Suite: [toy-held-out-v1](TEST_DATA.md#suite-cards) · held-out · ', after)
        early = section(self.pilot + self.new[:1], self.cards)      # one early run does not empty the table
        self.assertEqual((early.count('| 1 | p0 |'), early.count('| Rank |')), (1, 1))


class JointPrecedenceTests(unittest.TestCase):
    """The two label modes of categorization are tasks of one suite: a held-out suite takes both tables or neither."""
    CARDS = [card('toy-pilot-v1', 'pilot', 'suite'), card('toy-held-out-v1', 'held-out', 'new')]

    def held(self, mode, names):
        return [on_suite(labels(name, mode), 'new') for name in names]

    def heads(self, runs, cards):
        """The models of the selected version of each label mode, by mode."""
        return {next(iter(group.values())).workload: sorted(model for model, _ in group) for group in rankings.cohorts(runs, cards=cards)}

    def combined(self, runs, cards):
        return rankings.render(runs, cards=cards).split('## Categorization')[1].split('<details>')[0]

    def setUp(self):
        self.old = [f'p{i}' for i in range(6)]
        self.new = [f'h{i}' for i in range(5)]
        self.pilot = [labels(name, mode) for mode in (MULTI, SINGLE) for name in self.old]

    def test_five_pairs_in_one_mode_alone_leave_the_pilot_tables_and_the_combined_table(self):
        runs = self.pilot + self.held(SINGLE, self.new) + self.held(MULTI, self.new[:4])
        self.assertEqual(self.heads(runs, self.CARDS), {MULTI: self.old, SINGLE: self.old})
        page = self.combined(runs, self.CARDS)
        self.assertNotIn('No aggregate', page)
        self.assertIn('| 1 | p0 |', page)
        self.assertIn('Suite: [toy-pilot-v1](TEST_DATA.md#suite-cards) · pilot · ', page)
        # A mode without any run on the held-out suite: the same.
        self.assertEqual(self.heads(self.pilot + self.held(SINGLE, self.new), self.CARDS), {MULTI: self.old, SINGLE: self.old})

    def test_five_common_pairs_in_both_modes_take_both_tables_and_the_combined_table(self):
        runs = self.pilot + self.held(SINGLE, self.new) + self.held(MULTI, self.new)
        self.assertEqual(self.heads(runs, self.CARDS), {MULTI: self.new, SINGLE: self.new})
        page = self.combined(runs, self.CARDS)
        self.assertIn('| 1 | h0 |', page)
        self.assertNotIn('| p0 |', page)
        self.assertIn('Suite: [toy-held-out-v1](TEST_DATA.md#suite-cards) · held-out · ', page)
        for cards in (None, self.CARDS[:1]):      # no card of a preferred role: the order by pairs
            with self.subTest(cards=cards):
                self.assertEqual(self.heads(runs, cards), {MULTI: self.old, SINGLE: self.old})

    def test_five_pairs_in_each_mode_need_five_in_common(self):
        other = ['h0', 'h1', 'h2', 'h3', 'h9']      # five pairs in multi-label, of which four ran single-label too
        runs = self.pilot + self.held(SINGLE, self.new) + self.held(MULTI, other)
        self.assertEqual(self.heads(runs, self.CARDS), {MULTI: self.old, SINGLE: self.old})
        self.assertIn('| 1 | p0 |', self.combined(runs, self.CARDS))

    def test_other_limits_on_the_held_out_suite_in_one_mode_leave_the_pilot(self):
        runs = self.pilot + self.held(SINGLE, self.new) + [{**run, 'output_cap': 512} for run in self.held(MULTI, self.new)]
        self.assertEqual(self.heads(runs, self.CARDS), {MULTI: self.old, SINGLE: self.old})
        self.assertNotIn('No aggregate', self.combined(runs, self.CARDS))


    def test_a_suite_that_cannot_take_both_modes_stands_behind_the_pilot_in_both(self):
        more = [f'h{i}' for i in range(7)]      # more pairs than the pilot in single-label, four in multi-label
        runs = self.pilot + self.held(SINGLE, more) + self.held(MULTI, more[:4])
        self.assertEqual(self.heads(runs, self.CARDS), {MULTI: self.old, SINGLE: self.old})
        page = self.combined(runs, self.CARDS)
        self.assertNotIn('No aggregate', page)
        self.assertIn('| 1 | p0 |', page)
        versions = [sorted(model for model, _ in group) for group in rankings.cohorts(runs, all_versions=True, cards=self.CARDS)]
        self.assertEqual(versions, [self.old, more[:4], self.old, more])      # every version keeps a table of its own
        # Without the cards the order is by pairs, and the two selected versions are of two suites.
        self.assertEqual(self.heads(runs, None), {MULTI: self.old, SINGLE: more})
        self.assertIn('No aggregate. Selected workloads use different suites.', self.combined(runs, None))
        # A profile without a pilot run: the versions on the held-out suite are all there is, and they have their tables.
        alone = self.held(SINGLE, more[:2]) + self.held(MULTI, more[:2])
        self.assertEqual(self.heads(alone, self.CARDS), {MULTI: more[:2], SINGLE: more[:2]})

    def test_the_same_models_on_both_suites_are_no_common_pairs_across_suites(self):
        runs = self.pilot + self.held(SINGLE, self.old[:5]) + self.held(MULTI, self.old[:4])
        self.assertEqual(self.heads(runs, self.CARDS), {MULTI: self.old, SINGLE: self.old})
        self.assertNotIn('No aggregate', self.combined(runs, self.CARDS))
        both = self.pilot + self.held(SINGLE, self.old[:5]) + self.held(MULTI, self.old[:5])
        self.assertEqual(self.heads(both, self.CARDS), {MULTI: self.old[:5], SINGLE: self.old[:5]})
        self.assertIn('Suite: [toy-held-out-v1](TEST_DATA.md#suite-cards) · held-out · ', self.combined(both, self.CARDS))

    def test_one_label_mode_alone_takes_no_precedence(self):
        runs = [labels(name, SINGLE) for name in self.old] + self.held(SINGLE, self.new)
        self.assertEqual(self.heads(runs, self.CARDS), {SINGLE: self.old})
        self.assertEqual(self.heads(runs[::-1], self.CARDS), {SINGLE: self.old})

    def test_five_common_pairs_are_five_model_files(self):
        names = ['h0', 'h1', 'h2', 'h3', 'h3-json']      # five published IDs in each mode, of which two are one model file
        runs = self.pilot + self.held(SINGLE, names) + self.held(MULTI, names)
        self.assertEqual(self.heads(runs, self.CARDS), {MULTI: self.old, SINGLE: self.old})

    def test_more_runs_at_another_output_cap_do_not_take_the_tables_back(self):
        # The held-out suite at two output caps in multi-label: the versions that fit one combined table are selected,
        # although the version at the other cap has more pairs.
        extra = [{**run, 'output_cap': 512} for run in self.held(MULTI, [f'h{i}' for i in range(7)])]
        runs = self.pilot + self.held(SINGLE, self.new) + self.held(MULTI, self.new) + extra
        for given in (runs, runs[::-1]):
            self.assertEqual(self.heads(given, self.CARDS), {MULTI: self.new, SINGLE: self.new})
        page = self.combined(runs, self.CARDS)
        self.assertNotIn('No aggregate', page)
        self.assertIn('| 1 | h0 |', page)
        versions = [sorted(model for model, _ in group) for group in rankings.cohorts(runs, all_versions=True, cards=self.CARDS)]
        self.assertEqual(versions[:3], [self.new, [f'h{i}' for i in range(7)], self.old])      # then the others by their pairs

    def test_two_output_caps_in_both_modes_select_one_cap_for_both(self):
        runs = self.pilot + [{**run, 'output_cap': cap} for cap in (256, 512) for mode in (MULTI, SINGLE) for run in self.held(mode, self.new)]
        for given in (runs, runs[::-1]):
            caps = {next(iter(group.values())).workload: {result.job['output_cap'] for result in group.values()}
                    for group in rankings.cohorts(given, cards=self.CARDS)}
            self.assertEqual(len(caps[MULTI]), 1)
            self.assertEqual(caps[MULTI], caps[SINGLE])
            self.assertEqual(self.heads(given, self.CARDS), {MULTI: self.new, SINGLE: self.new})
        self.assertNotIn('No aggregate', self.combined(runs, self.CARDS))
        # The pair of versions with more common pairs is selected, whatever its digests.
        wide = runs + [{**run, 'output_cap': 512} for mode in (MULTI, SINGLE) for run in self.held(mode, ['h5'])]
        selected = next(rankings.cohorts(wide, cards=self.CARDS))
        self.assertEqual(({result.job['output_cap'] for result in selected.values()}, len(selected)), ({512}, 6))

    def test_an_aggregate_of_several_suites_keeps_the_precedence_of_each_workload(self):
        def embed(model, value):
            row = dict(suite={'id': 'scifact-test'}, planned_queries=5, scored_queries=5, ndcg_at_10=.8, recall_at_10=.5)
            return on_suite(job(model, experiment='embedding-models', mode='retrieval', task_scores=[row]), value)
        runs = [embed(name, 'old') for name in self.old] + [embed(name, 'new') for name in self.new]
        public = [card('toy-public-v1', 'public', 'new')]
        self.assertEqual(sorted(model for model, _ in next(rankings.cohorts(runs, cards=public))), self.new)
        self.assertEqual(sorted(model for model, _ in next(rankings.cohorts(runs))), self.old)


class SuiteVersionTests(unittest.TestCase):
    def test_two_jobs_that_differ_in_the_suite_hash_only_never_share_a_table(self):
        old, new = scored('summarization', 'a'), on_suite(scored('summarization', 'b'), 'other')
        first, second = rankings.measure(old), rankings.measure(new)
        self.assertEqual((first.workload, first.scope), (second.workload, second.scope))
        self.assertNotEqual(first.cohort, second.cohort)      # the suite hash alone makes another comparison version
        self.assertEqual(rankings.measure(on_suite(old, 'suite')).cohort, first.cohort)
        versions = [sorted(model for model, _ in group) for group in rankings.cohorts([old, new], all_versions=True)]
        self.assertEqual(sorted(versions), [['a'], ['b']])
        smaller = 'a' if first.cohort < second.cohort else 'b'      # equal coverage: the smaller digest, whatever the input order
        for runs in ([old, new], [new, old]):
            selected, = rankings.cohorts(runs)
            self.assertEqual([model for model, _ in selected], [smaller])
        cards = [card('toy-pilot-v1', 'pilot', 'suite'), card('toy-held-out-v1', 'held-out', 'other')]
        for given in (None, cards):
            with self.subTest(cards=given):
                page = rankings.render([old, new], cards=given).split('## Summarization')[1].split('## Tool use')[0]
                rows = [line for line in page.splitlines() if re.match(r'\| \d+ \| ', line)]
                self.assertEqual((page.count('| Rank |'), len(rows)), (1, 1))      # one table with one of the two jobs

    def test_the_combined_categorization_table_needs_one_suite_for_both_modes(self):
        # The most covered single-label version is on another suite than the multi-label version.
        runs = [labels('a', MULTI), labels('b', MULTI), on_suite(labels('a', SINGLE), 'new'), on_suite(labels('b', SINGLE), 'new'),
                labels('c', SINGLE)]
        section = rankings.render(runs).split('## Categorization')[1].split('## Code generation')[0]
        combined = section.split('<details>')[0]
        self.assertIn('No aggregate. Selected workloads use different suites.', combined)
        self.assertNotIn('| Rank |', combined)
        self.assertEqual(section.count('| Rank |'), 3)      # every version keeps its own table
        pilots = [card('toy-pilot-v1', 'pilot', 'suite'), card('toy-second-pilot', 'pilot', 'new')]      # two suites, no precedence
        self.assertIn('No aggregate. Selected workloads use different suites.',
                      rankings.render(runs, cards=pilots).split('## Categorization')[1].split('<details>')[0])
        same = [labels('a', MULTI), labels('a', SINGLE)]
        self.assertIn('| Rank |', rankings.render(same).split('## Categorization')[1].split('<details>')[0])

    def test_the_retrieval_mix_of_three_suites_keeps_its_combined_table(self):
        def embed(model, suite):
            row = dict(suite={'id': suite}, planned_queries=5, scored_queries=5, ndcg_at_10=.8, recall_at_10=.5)
            return on_suite(job(model, experiment='embedding-models', mode='retrieval', task_scores=[row]), suite + '-hash')
        runs = [embed(model, suite) for suite in rankings.AGGREGATES['embedding-models'] for model in 'ab']
        combined = rankings.render(runs).split('## Embedding models')[1].split('<details>')[0]
        self.assertIn('Best quality · 2 of 2 eligible pairs (100%)', combined)
        self.assertNotIn('No aggregate', combined)


def proxy(status='pending', experiment='summarization', metric='Proxy passes', **changes):
    """An entry of catalog/proxy-calibration.json; a decided one has the figures of a made-up report."""
    value = {'experiment': experiment, 'proxy': 'proxy_pass_rate', 'metric': metric, 'status': status}
    if status != 'pending':
        value.update(decided_on='2027-02-01', report=f'docs/results/proxy-calibration/{experiment}.md', reviewed_items=30, sampled_from=1204,
                     reviewers=2, raw_agreement=0.8667, kappa=0.7149)
    return {**value, **changes}


class ProxyCalibrationTests(unittest.TestCase):
    PENDING = ('**Proxy not calibrated.** The Proxy passes column is an automated check. Its agreement with a human reviewer has not been '
               'measured: read the rows as candidates for review.')
    KEEP = ('Proxy calibrated: a blind review of 30 of 1,204 outputs agreed with the Proxy passes column on 87% of the outputs compared, '
            'kappa 0.71 ([report](results/proxy-calibration/summarization.md)). Every other output is still awaiting human review.')
    DEMOTE = ('**Candidates only; proxy not validated.** A blind review of 30 of 1,204 outputs did not support the Proxy passes column as a '
              'measure of quality ([report](results/proxy-calibration/summarization.md)): raw agreement 53%, kappa 0.07. '
              'The column stays as a diagnostic.')
    NOTE = 'The word budget no longer counts.'

    def runs(self):
        """Two tied pairs and a pair that is not ranked: the table has a tie label, a Suite line and a Not ranked line."""
        return [scored('summarization', 'a'), scored('summarization', 'b'), failed(scored('summarization', 'c-json'), 'invalid')]

    def paragraph(self, entry, runs=None, cards=None):
        """The table of the summarization runs with this entry, and its proxy calibration paragraph."""
        lines = rankings.table('summarization', list(rankings.cohorts(runs or self.runs())), cards, [entry])
        self.assertEqual(lines[1], '')      # a paragraph of its own, directly after the scope line
        self.assertEqual(lines[3], '')
        return lines, lines[2]

    def test_each_state_has_its_paragraph(self):
        for entry, expected in ((proxy(), self.PENDING), (proxy('keep'), self.KEEP),
                                (proxy('demote', raw_agreement=0.5333, kappa=0.0667), self.DEMOTE),
                                (proxy('re-weight', note=self.NOTE), self.KEEP + ' ' + self.NOTE),
                                (proxy('keep', note=self.NOTE), self.KEEP),      # the note is the sentence of a re-weighting
                                (proxy('keep', kappa=None), self.KEEP.replace('kappa 0.71', 'kappa undefined')),
                                (proxy('demote', raw_agreement=0.5333, kappa=None), self.DEMOTE.replace('kappa 0.07', 'kappa undefined')),
                                (proxy('keep', reviewed_items=1204, raw_agreement=1, kappa=1),
                                 self.KEEP.replace('30 of 1,204', '1,204 of 1,204').replace('87%', '100%').replace('0.71', '1.00'))):
            with self.subTest(status=entry['status'], kappa=entry.get('kappa'), note=entry.get('note')):
                self.assertEqual(self.paragraph(entry)[1], expected)
                self.assertNotIn('\n', expected)      # one line: the nightly comparison reads a paragraph as one item
        legal = proxy(experiment='legal-models', metric='All checks passed', proxy='all_pass_deterministic')
        self.assertEqual(rankings.proxy_lines('legal-models', [proxy(), legal]),
                         ['', self.PENDING.replace('Proxy passes column', 'All checks passed column')])
        hostile = self.paragraph(proxy('re-weight', metric='A|B', note='See [this](x) <now>.'))[1]      # the words of the catalog are inert text
        self.assertIn('agreed with the A\\|B column on', hostile)
        self.assertTrue(hostile.endswith(' See \\[this\\](x) &lt;now&gt;.'))

    def test_the_paragraph_stands_after_the_scope_line_and_before_the_tie_label(self):
        cards = [card('toy-pilot-v1', 'pilot', 'suite')]
        for entry in (proxy(), proxy('keep'), proxy('demote'), proxy('re-weight', note=self.NOTE)):
            with self.subTest(status=entry['status']):
                lines, paragraph = self.paragraph(entry, cards=cards)
                self.assertIn('**Best quality · 2 of 2 eligible pairs (100%).**', lines[0])
                self.assertEqual([line.split(' ')[0] for line in lines[4:9:2]], ['**Tied', 'Suite:', 'Not'])
                self.assertEqual(lines[9], '')
                self.assertTrue(lines[10].startswith('| Rank |'))
                without = rankings.table('summarization', list(rankings.cohorts(self.runs())), cards)
                self.assertEqual(lines[:1] + lines[3:], without)      # nothing else of the table changes
        page = rankings.render(self.runs(), proxies=[proxy()])
        self.assertIn('eligible pairs (100%).**\n\n' + self.PENDING + '\n\n**Tied on quality; ordered by speed.** 2 of 2 eligible pairs', page)

    def test_without_an_entry_the_page_is_as_before(self):
        runs = self.runs() + [job('m')]
        workloads = list(rankings.cohorts(self.runs()))
        plain = rankings.table('summarization', workloads)
        for proxies in (None, [], [proxy(experiment='legal-models', metric='All checks passed')]):
            with self.subTest(proxies=proxies):
                self.assertEqual(rankings.table('summarization', workloads, None, proxies), plain)
                self.assertEqual(rankings.proxy_lines('summarization', proxies), [])
        page = rankings.render(runs)
        self.assertEqual(rankings.render(runs, proxies=None), page)
        self.assertEqual(rankings.render(runs, proxies=[]), page)
        for word in ('Proxy not calibrated', 'Candidates only; proxy not validated', 'Proxy calibrated', 'automated proxy'):
            self.assertNotIn(word, page)      # without an entry the page does not speak of proxies at all
        # With an entry of another experiment the introduction names the three states, and no table has a paragraph.
        other = rankings.render(runs, proxies=[proxy(experiment='legal-models', metric='All checks passed')])
        sentence = ('Where the quality column of a table is an automated proxy, a paragraph after the scope line says how far a blind human '
                    'review supports it: "Proxy not calibrated" while no review has been compared with the proxy, "Proxy calibrated" with '
                    'the agreement that the review found, or "Candidates only; proxy not validated" when the review did not support it. ')
        self.assertEqual(sentence, rankings.PROXY_INTRODUCTION)
        self.assertEqual(other.count(sentence), 1)
        self.assertEqual(other.replace(sentence, ''), page)
        for start in ('\n**Proxy not calibrated.**', '\n**Candidates only; proxy not validated.**', '\nProxy calibrated:'):
            self.assertNotIn(start, other)

    def test_a_table_of_another_experiment_is_untouched(self):
        runs = self.runs() + [job('m')]      # a model-offloading job beside the summarization runs
        page, plain = rankings.render(runs, proxies=[proxy()]), rankings.render(runs)

        def section(text, name, following):
            return text.split('## ' + name)[1].split('## ' + following)[0]
        self.assertEqual(section(page, 'Model offloading', 'Summarization'), section(plain, 'Model offloading', 'Summarization'))
        self.assertIn('| 1 | m |', section(page, 'Model offloading', 'Summarization'))
        self.assertEqual(page.count('\n' + self.PENDING + '\n'), 1)
        self.assertEqual(section(page, 'Summarization', 'Tool use').replace('\n\n' + self.PENDING, ''), section(plain, 'Summarization', 'Tool use'))

    def test_every_table_of_an_experiment_gets_the_paragraph_and_a_table_without_rows_gets_none(self):
        entry = proxy(experiment='categorization', metric='Macro-F1')
        runs = [labels('a', MULTI), labels('a', SINGLE)]      # the combined table and one table per label mode
        section = rankings.render(runs, proxies=[entry]).split('## Categorization')[1].split('## Code generation')[0]
        self.assertEqual((section.count('| Rank |'), section.count('**Proxy not calibrated.** The Macro-F1 column is an automated check.')), (3, 3))
        empty = both_modes([labels('x', SINGLE), labels('y', MULTI), failed(labels('y', SINGLE), 'cap')])
        self.assertEqual(rankings.table('categorization', empty, None, [entry]), rankings.table('categorization', empty))
        self.assertEqual(rankings.table('categorization', empty)[0], 'No model and server combination completed every workload.')

    def test_a_legal_table_carries_the_state_of_its_proxy(self):
        checks = dict(n=16, missing=0, value=.25)
        row = dict(arm='lexical-eligible', run_status='complete', suppressed=False,
                   cohort=dict(suite_lock_sha256='lock', scorer_fingerprint='f', scorer_version='v2'),
                   metrics={'all_pass_deterministic': checks, 'critical_errors': checks, 'status.ok': {'value': 16}})
        run = job(experiment='legal-models', mode='generation', legal={'matters': 16}, legal_rows=[row], ranked=False,
                  observation={**job()['observation'], 'suites': {}}, **{'class': 'measured'})
        entry = proxy(experiment='legal-models', metric='All checks passed', proxy='all_pass_deterministic')
        lines = rankings.table('legal-models', list(rankings.cohorts([run])), None, [entry])
        self.assertEqual(lines[1:4], ['', '**Proxy not calibrated.** The All checks passed column is an automated check. Its agreement with a human '
                                          'reviewer has not been measured: read the rows as candidates for review.', ''])
        self.assertTrue(lines[4].startswith('| Rank |'))

    def test_update_reads_the_proxy_calibration_of_the_checkout(self):
        import contextlib
        import io
        import json
        import tempfile
        from unittest.mock import patch
        runs = [scored('summarization', 'a')]

        def catalog(root, *entries):
            (root / 'catalog/proxy-calibration.json').write_text(json.dumps({'schema_version': 1, 'proxies': list(entries)}), encoding='utf-8')
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / 'docs').mkdir()
            (root / 'catalog').mkdir()
            (root / 'experiments/summarization').mkdir(parents=True)
            with patch.object(rankings, 'collect', return_value=runs), contextlib.redirect_stdout(io.StringIO()):
                self.assertEqual(rankings.update(root), 0)      # a checkout without the catalog: the page as before
                without = (root / rankings.PAGE).read_text(encoding='utf-8')
                catalog(root, proxy())
                self.assertEqual(rankings.update(root, check=True), 1)
                self.assertEqual(rankings.update(root), 0)
                pending = (root / rankings.PAGE).read_text(encoding='utf-8')
                # A decision without its published report stops the update, and the page keeps its text.
                catalog(root, proxy('keep'))
                with self.assertRaisesRegex(ValueError, '^Proxy calibration: summarization: docs/results/proxy-calibration/summarization.md is missing; '
                                                        'summarization: docs/results/proxy-calibration/summarization.json is missing$'):
                    rankings.update(root)
                self.assertEqual((root / rankings.PAGE).read_text(encoding='utf-8'), pending)
                folder = root / 'docs/results/proxy-calibration'
                folder.mkdir(parents=True)
                (folder / 'summarization.md').write_text('# Proxy calibration: summarization\n', encoding='utf-8')
                figures = {'experiment': 'summarization', 'reviewed_items': 30, 'sampled_from': 1204, 'reviewers': 2, 'raw_agreement': 0.8667}
                (folder / 'summarization.json').write_text(json.dumps({**figures, 'kappa': 0.5}), encoding='utf-8')
                with self.assertRaisesRegex(ValueError, 'kappa is 0.7149 in the catalog and 0.5 in docs/results/proxy-calibration/summarization.json'):
                    rankings.update(root)      # the page never shows a figure that the report does not hold
                (folder / 'summarization.json').write_text(json.dumps({**figures, 'kappa': 0.7149}), encoding='utf-8')
                self.assertEqual(rankings.update(root), 0)
                kept = (root / rankings.PAGE).read_text(encoding='utf-8')
        self.assertEqual(without, rankings.render(runs))
        self.assertIn('eligible pairs (100%).**\n\n' + self.PENDING + '\n\n| Rank |', pending)
        self.assertIn('eligible pairs (100%).**\n\n' + self.KEEP + '\n\n| Rank |', kept)
        self.assertEqual(pending, rankings.render(runs, proxies=[proxy()]))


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
