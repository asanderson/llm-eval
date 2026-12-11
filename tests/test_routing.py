import gzip
import json
from pathlib import Path
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from unittest.mock import patch, Mock
from llm_eval.adapters import configured_endpoint
from llm_eval.common import digest, read_json, write_json
from llm_eval.experiments.decision_models.decision import decide
from llm_eval.experiments.decision_models.evaluation import execute, candidate_fingerprint

class RoutingTests(unittest.TestCase):
    def test_systemone_protocol_and_probabilities(self):
        seen=[]
        class Handler(BaseHTTPRequestHandler):
            def log_message(self,*a):pass
            def do_POST(self):
                seen.append(json.loads(self.rfile.read(int(self.headers['Content-Length']))))
                data=json.dumps({'answers':{'route':{'type':'choice','choice':'code','probabilities':{'code':.9,'general':.1}}}}).encode()
                self.send_response(200);self.send_header('Content-Length',str(len(data)));self.end_headers();self.wfile.write(data)
        server=ThreadingHTTPServer(('127.0.0.1',0),Handler)
        t=threading.Thread(target=server.serve_forever);t.start()
        try:
            result=decide({'kind':'systemone','model':'fixture','instructions':'Choose','criteria':{'code':'coding','general':'general'},
                           'endpoint':f'http://127.0.0.1:{server.server_port}/v1/systemone'},[{'role':'user','content':'write Python'}])
            self.assertEqual(result['choice'],'code');self.assertEqual(seen[0]['questions']['route']['type'],'choice')
        finally:server.shutdown();server.server_close();t.join()

    def test_replay_oracle_and_missing_coverage(self):
        with tempfile.TemporaryDirectory() as temp:
            p=Path(temp)
            suite={'tasks':[{'id':'a','messages':[{'role':'user','content':'question'}],'expected_choice':'small'}]}
            candidates={n:{'model':n,'model_revision':'r1','platform':'fixture'} for n in ['small','large']}
            corpus={'suite_sha256':digest(suite),'candidate_fingerprints':{k:candidate_fingerprint(v) for k,v in candidates.items()},
                    'rows':[{'task_id':'a','candidate':n,'quality':q,'cost_usd':0,'latency_s':1} for n,q in [('small',.5),('large',1)]]}
            write_json(p/'suite.json',suite);write_json(p/'corpus.json',corpus)
            job={'mode':'replay','parameters':{'suite':str(p/'suite.json'),'router':{'kind':'fixed','choice':'small'},'candidates':candidates,'replay':str(p/'corpus.json'),'synthetic':True}}
            execute(job,p/'out',p)
            row=json.loads((p/'out/requests.jsonl').read_text())
            self.assertEqual(row['oracle_regret'],.5)
            self.assertEqual(read_json(p/'out/routing-metadata.json')['baseline']['best_fixed_candidate'],'large')
            corpus['rows']=[];write_json(p/'corpus.json',corpus)
            execute(job,p/'missing',p)
            self.assertEqual(json.loads((p/'missing/requests.jsonl').read_text())['status'],'missing')

    def test_category_baseline_reads_prompt_not_ground_truth(self):
        self.assertEqual(decide({'kind':'category','default_category':'general','keywords':{'code':['python']}},
                                [{'role':'user','content':'Write Python'}])['choice'],'code')

    def test_hosted_budget_prevents_request(self):
        with tempfile.TemporaryDirectory() as temp:
            p=Path(temp);write_json(p/'suite.json',{'tasks':[{'id':'a','messages':[{'role':'user','content':'q'}]}]})
            candidate={'model':'x','network':{'kind':'hosted'},'context_tokens':1000,'pricing':{'input_per_million':1000,'output_per_million':1000}}
            job={'mode':'live','parameters':{'suite':str(p/'suite.json'),'router':{'kind':'fixed','choice':'x'},'candidates':{'x':candidate},'budget_usd':.01}}
            with patch('llm_eval.experiments.decision_models.evaluation.HTTPAdapter') as adapter:
                execute(job,p/'out',p);adapter.assert_not_called()
            self.assertEqual(json.loads((p/'out/requests.jsonl').read_text())['status'],'budget_exhausted')

    def test_remote_network_requires_explicit_host_and_tls(self):
        with self.assertRaises(ValueError):configured_endpoint('https://api.example.com/v1')
        with self.assertRaises(ValueError):configured_endpoint('http://api.example.com/v1',{'kind':'hosted','allowed_hosts':['api.example.com']})
        self.assertEqual(configured_endpoint('https://api.example.com/v1',{'kind':'hosted','allowed_hosts':['api.example.com']}).hostname,'api.example.com')

    def test_live_fallback_retains_uncertain_cost_and_attempts(self):
        with tempfile.TemporaryDirectory() as temp:
            p=Path(temp);write_json(p/'suite.json',{'tasks':[{'id':'a','messages':[{'role':'user','content':'q'}],
                                                          'check':{'type':'exact','expected':'yes'}}]})
            candidates={name:{'model':name,'network':{'kind':'hosted'},'context_tokens':1000,
                              'pricing':{'input_per_million':1000,'output_per_million':1000}} for name in ['small','large']}
            job={'mode':'live','parameters':{'suite':str(p/'suite.json'),'router':{'kind':'fixed','choice':'small'},
                                            'policy':{'fallback':'large'},'candidates':candidates,'budget_usd':3}}
            response={'text':'yes','elapsed_s':1,'prompt_tokens':10,'completion_tokens':5}
            adapters=[Mock(generate=Mock(side_effect=TimeoutError('fixture'))),Mock(generate=Mock(return_value=response))]
            with patch('llm_eval.experiments.decision_models.evaluation.HTTPAdapter',side_effect=adapters):
                execute(job,p/'out',p)
            row=json.loads((p/'out/requests.jsonl').read_text())
            self.assertEqual(row['status'],'ok');self.assertTrue(row['fallback_used'])
            self.assertTrue(row['quality_pass'])
            self.assertEqual(row['selected_model'],'large');self.assertEqual(len(row['generation_attempts']),2)
            self.assertAlmostEqual(read_json(p/'out/routing-metadata.json')['cost_charged_or_reserved_usd'],1.271)


class HeldOutStudyTests(unittest.TestCase):
    root = Path(__file__).resolve().parents[1]
    examples = root / 'experiments' / 'decision-models'

    def test_pooled_f1_counts_first_attempt_even_when_repeats_disagree(self):
        from llm_eval.experiments.decision_models.metrics import decision_report, report_supplement
        rows = [
            {'task_id': 'a', 'category': 'coding', 'expected_choice': 'coding', 'choice': 'coding',
             'probabilities': {'coding': .8, 'math': .2}},
            {'task_id': 'b', 'category': 'math', 'expected_choice': 'math', 'choice': 'coding',
             'probabilities': {'coding': .8, 'math': .2}},
            {'task_id': 'b', 'category': 'math', 'expected_choice': 'math', 'choice': 'math', 'repetition': 2},
        ]
        records = [{'job_id': 'job', 'record_type': 'request', 'latest_attempt': True,
                    'data': {'status': 'ok', 'router_s': .2, 'repetition': 1, **r}} for r in rows]
        records += [{**records[0], 'latest_attempt': False},
                    {**records[0], 'data': {**records[0]['data'], 'warmup': True, 'repetition': 0}}]
        report = decision_report(records)[0]
        self.assertEqual((report['unique_tasks'], report['measured_requests'], report['decision_accuracy']), (2, 3, .5))
        self.assertAlmostEqual(report['macro_f1'], 1 / 3)
        self.assertIn('decision-models-summary.json', report_supplement(records)[1])
        self.assertEqual(report_supplement([]), (None, ''))
        self.assertAlmostEqual(report['mean_multiclass_brier'], .68)
        self.assertEqual([r['recall'] for r in report['per_class']], [1, 0])
        self.assertEqual(report['reliability_bins'][8]['accuracy'], .5)
        self.assertEqual(report['timing_all_measured_repetitions']['router_s']['requests'], 3)
        self.assertEqual(report['threshold_sensitivity'][-1]['accepted_tasks'], 0)
        records[0]['data'].update(status='error', choice=None, probabilities=None)
        failed = decision_report(records)[0]
        self.assertEqual((failed['decision_accuracy'], failed['tasks_without_choice'], failed['probability_tasks']), (0, 1, 1))

    def test_abstained_choice_is_scored_separately_from_fallback_success(self):
        from llm_eval.experiments.decision_models.metrics import decision_metrics
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            write_json(path/'suite.json', {'tasks': [{'id': 't', 'expected_choice': 'math',
                       'messages': [{'role':'user','content':'2+2?'}], 'check': {'type':'exact','expected':'4'}}]})
            case = {'suite': str(path/'suite.json'), 'router': {'kind': 'systemone'},
                    'policy': {'category_models': {'math':'cheap','general':'cheap'}, 'abstain_threshold': .8, 'fallback': 'strong'},
                    'candidates': {c: {'model': c} for c in ('cheap','strong')}}
            decision = {'choice': 'math', 'probabilities': {'math': .6, 'general': .4}, 'router_s': .02}
            with patch('llm_eval.experiments.decision_models.evaluation.decide', return_value=decision), \
                 patch('llm_eval.experiments.decision_models.evaluation.HTTPAdapter') as adapter:
                adapter.return_value.generate.return_value={'text':'4','elapsed_s':1,'prompt_tokens':4,'completion_tokens':1}
                execute({'mode':'live','parameters':case}, path/'out', path)
            row = json.loads((path/'out/requests.jsonl').read_text())
            report = decision_metrics([row])
            self.assertEqual((row['selected_model'], report['abstentions'], report['fallback_answers_passed']), ('strong', 1, 1))
            self.assertEqual(report['decision_accuracy'], 1)
            self.assertEqual(report['accepted_share'], 0)
            self.assertIsNone(report['accepted_accuracy'])

    def test_split_selection_rejects_cross_partition_leaks_and_subset_ids(self):
        from copy import deepcopy
        from llm_eval.experiments.decision_models.workload import selected_tasks
        suite = read_json(self.examples / 'workloads/family-split.json')
        test = selected_tasks(suite, {'split': 'test'})
        self.assertEqual(len(test), 24)
        for field, message in [('family', 'family'), ('source', 'source'), ('messages', 'prompt')]:
            bad = deepcopy(suite)
            bad['tasks'][-1][field] = bad['tasks'][0][field]
            with self.subTest(field=field), self.assertRaisesRegex(ValueError, message):
                selected_tasks(bad, {'split': 'test'})
        with self.assertRaisesRegex(ValueError, 'task_ids'):
            selected_tasks(suite, {'split': 'test', 'task_ids': [suite['tasks'][0]['id']]})
        with self.assertRaisesRegex(ValueError, 'Select'):
            selected_tasks(suite, {})

    def test_prepare_compiles_each_arm_and_keeps_original_criteria_order(self):
        from llm_eval.experiments.decision_models.protocol import prepare
        from llm_eval.orchestration.planner import compile_campaign
        with tempfile.TemporaryDirectory() as directory:
            for mode in ('decision', 'live', 'replay'):
                fixture = mode == 'replay'
                case = 'family-replay-fixture.json' if fixture else 'family-study.example.json'
                out = Path(directory) / mode
                prepare(self.examples / 'cases' / case, self.examples / 'workloads/keyword-router.json',
                        self.root / 'configs/targets/local.example.json', 'raider-ubuntu', mode, 'test', out,
                        self.examples / 'workloads/family-split.fixture-replay.json' if fixture else None)
                plan = compile_campaign(out / 'campaign.json', self.root)
                arms = {j['case_id']: j['parameters'] for j in plan['jobs']}
                if mode == 'decision':
                    self.assertEqual(list(arms['reversed-criteria']['router']['criteria']),
                                     list(reversed(arms['routed']['router']['criteria'])))
                else:
                    self.assertEqual(set(arms), {'routed', 'keyword', 'fixed-cheap', 'fixed-strong'})
                    self.assertNotIn('fallback', arms['fixed-cheap']['policy'])
                self.assertTrue(all(p['split'] == 'test' for p in arms.values()))

    def test_freeze_and_compare_require_matched_prompts_and_report_missing_cost(self):
        from copy import deepcopy
        from llm_eval.experiments.decision_models.protocol import compare, freeze
        names = ('cheap', 'strong')
        candidates = {name: {'model': name, 'model_revision': 'r1', 'platform': 'fixture'} for name in names}
        arms = {}
        for arm_name, choice in (('fixed-cheap', 'cheap'), ('fixed-strong', 'strong'), ('routed', 'strong'), ('keyword', 'cheap')):
            config = {'router': {'kind': 'fixed', 'choice': choice}, 'candidates': candidates, 'split': 'test'}
            tasks = {str(i): {'status': 'ok', 'selected_model': choice, 'prompt_sha256': str(i), 'task_family': str(i),
                              'quality_pass': i == 1 or choice == 'strong', 'elapsed_s': 2, 'generation_s': 1.5,
                              'cost_usd': 0, 'total_cost_usd': 0} for i in range(3)}
            arms[arm_name] = {'mode': 'live', 'hardware_config_id': 'fixture', 'config': config, 'synthetic': True,
                              'suite_sha256': 'suite', 'policy_sha256': 'policy', 'code_revision': 'rev', 'tasks': tasks}
        arms['fixed-cheap']['tasks']['0']['status'] = 'error'
        fixed = freeze(arms)
        self.assertEqual(len(fixed['rows']), 5)
        self.assertEqual(fixed['generation']['seed'], 1)
        self.assertTrue(fixed['synthetic'])
        replay = deepcopy(arms)
        for arm in replay.values():
            arm['mode'] = 'replay'
            for row in arm['tasks'].values():
                row.update(quality=row['quality_pass'], estimated_total_cost_usd=0, estimated_end_to_end_s=1.75)
        arms['routed']['tasks']['1']['total_cost_usd'] = None
        paired = compare(replay, arms)
        self.assertEqual(paired['coverage']['live/routed']['unknown_api_cost_tasks'], 1)
        self.assertEqual(paired['comparisons']['quality']['common_tasks'], 2)
        self.assertEqual(paired['comparisons']['api_usd']['common_tasks'], 1)
        self.assertEqual(paired['quality_resource_tradeoffs']['api_usd']['common_tasks'], 1)
        self.assertEqual(paired['comparisons']['end_to_end_s']['common_task_means']['replay/routed'], 1.75)
        arms['routed']['tasks']['1']['prompt_sha256'] = 'other'
        with self.assertRaisesRegex(ValueError, 'prompt hash'):
            compare(replay, arms)
        arms['routed']['config']['seed'] = 3
        with self.assertRaisesRegex(ValueError, 'settings differ'):
            compare(replay, arms)

    def test_incomplete_utilities_do_not_erase_other_common_tasks(self):
        from llm_eval.experiments.decision_models.evaluation import baseline_scores
        rows = {('a','x'): {'quality': 1}, ('b','x'): {'quality': None}, ('a','y'): {'quality': .7}, ('b','y'): {'quality': .1}}
        result = baseline_scores(rows, [{'id':'a'}, {'id':'b'}], ['x','y'], {})
        self.assertEqual((result['common_coverage_tasks'], result['best_fixed_candidate']), (1, 'x'))
        self.assertEqual(result['candidate_utility']['y'], .7)


class RenamedExperimentTests(unittest.TestCase):
    """The experiment was `llm-routing` until it became `decision-models`."""
    def test_the_former_id_resolves_to_the_plugin_but_is_not_listed(self):
        from llm_eval.experiments import canonical, get_experiment, list_experiments, plugin_hook, registered
        self.assertIs(get_experiment('llm-routing'),get_experiment('decision-models'))
        self.assertEqual((canonical('llm-routing'),canonical('decision-models'),canonical('model-offloading')),
                         ('decision-models','decision-models','model-offloading'))
        self.assertTrue(registered('llm-routing'));self.assertFalse(registered('no-such-experiment'))
        self.assertEqual(plugin_hook('llm-routing','MANIFEST')['id'],'decision-models')
        self.assertEqual([m['id'] for m in list_experiments()].count('decision-models'),1)
        self.assertNotIn('llm-routing',[m['id'] for m in list_experiments()])
        with self.assertRaisesRegex(ValueError,'Unknown experiment'):get_experiment('no-such-experiment')

    def test_a_campaign_must_name_the_current_id(self):
        from llm_eval.orchestration.planner import compile_campaign
        root=Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            campaign=read_json(root/'campaigns/routing-smoke.json')
            campaign['inventory']=str(root/'configs/targets/local.example.json')
            current=Path(tmp)/'current.json';write_json(current,campaign)
            plan=compile_campaign(current,root)
            self.assertEqual({j['experiment_id'] for j in plan['jobs']},{'decision-models'})
            self.assertTrue(all(j['job_id'].startswith('routing-decision-models-1-') for j in plan['jobs']))
            campaign['phases'][0]['experiments'][0]['id']='llm-routing'
            former=Path(tmp)/'former.json';write_json(former,campaign)
            with self.assertRaisesRegex(ValueError,'Experiment llm-routing was renamed decision-models: use the new id in the campaign'):
                compile_campaign(former,root)


PROVENANCE = {'backend_version': '0.40.21', 'placement_notes': 'all 37 layers on the GPU; ollama ps showed 100% GPU',
              'hardware_attestation': 'Windows 11 Pro; RTX 5090 Laptop GPU, 24 GiB; AC power, Balanced plan'}
SYSTEMONE = {'kind': 'systemone', 'platform': 'ollama', 'model': 'nimble', 'model_revision': 'a' * 64,
             'instructions': 'Choose', 'criteria': {'code': 'coding', 'general': 'other'}}


def provenance_report(root, router):
    """A generic decision-models report built from fixed inputs whose one job routes with `router`."""
    from llm_eval.core.contracts import atomic_json
    from llm_eval.reporting.experiment import build_report
    campaign = Path(root) / 'campaign-20261211T000000Z-0000abcd'
    rel = 'experiments/routing/jobs/job/attempt'
    out = campaign / rel
    out.mkdir(parents=True)
    job = {'job_id': 'job', 'experiment_id': 'decision-models', 'experiment_run_id': 'routing', 'case_id': 'provenance',
           'mode': 'decision', 'hardware_config_id': 'fixture', 'hardware': {'os_id': 'fixture'},
           'parameters': {'router': router, 'repeats': 1}, 'status': 'planned', 'reason': None}
    exp = {'experiment_id': 'decision-models', 'experiment_run_id': 'routing', 'job_ids': ['job'], 'version': 1, 'mode': 'decision'}
    atomic_json(campaign / 'plan.json', {'campaign_id': 'fixture', 'root': str(root), 'code_revision': 'a' * 40, 'inputs': {},
                                         'jobs': [job], 'experiments': [exp], 'reporting': {'on_experiment_end': True}})
    atomic_json(campaign / 'campaign.json', {'schema_version': 2, 'campaign_id': 'fixture', 'created_utc': '2026-12-11T00:00:00+00:00',
                                             'status': 'succeeded', 'reports': {}, 'jobs': {'job': {
                                                 'status': 'succeeded', 'reason': None,
                                                 'attempts': [{'attempt_id': 'attempt', 'output': rel, 'status': 'succeeded'}]}}})
    atomic_json(campaign / 'experiments/routing/experiment.json', {**exp, 'campaign_id': 'fixture', 'code_revision': 'a' * 40})
    row = {'task_id': 'a', 'category': 'coding', 'benchmark': 'fixture', 'status': 'ok', 'warmup': False, 'repetition': 0,
           'synthetic': False, 'expected_choice': 'code', 'choice': 'code', 'decision_correct': True,
           'probabilities': {'code': .9, 'general': .1}, 'router_s': .05, 'elapsed_s': .05}
    (out / 'requests.jsonl').write_bytes((json.dumps(row) + '\n').encode())
    write_json(out / 'job.json', job)
    write_json(out / 'routing-metadata.json', {'experiment_id': 'decision-models', 'mode': 'decision', 'config': job['parameters'],
                                               'status': 'completed'})
    report = build_report(campaign / 'experiments/routing')
    return report / 'bundle' / read_json(report / 'publication.json')['report_path']


class RouterProvenanceTests(unittest.TestCase):
    """A router's optional backend_version, placement_notes and hardware_attestation: validated, published, and read as a
    setting (the version) or as notes on a run (the other two)."""

    def suite(self, directory):
        path = Path(directory) / 'suite.json'
        write_json(path, {'tasks': [{'id': 'a', 'messages': [{'role': 'user', 'content': 'Write Python'}], 'expected_choice': 'code'},
                                    {'id': 'b', 'messages': [{'role': 'user', 'content': 'What is 2+2?'}], 'expected_choice': 'general'}]})
        return str(path)

    def test_the_fields_are_optional_nonempty_strings(self):
        from llm_eval.experiments.decision_models import validate
        with tempfile.TemporaryDirectory() as tmp:
            router = {**SYSTEMONE, 'endpoint': 'http://127.0.0.1:11434/v1/systemone'}
            case = {'suite': self.suite(tmp), 'router': router}
            self.assertIsNone(validate(case, tmp))
            self.assertIsNone(validate({**case, 'router': {**router, **PROVENANCE}}, tmp))
            # A fixed or category router serves no model, so it has no platform to record (and freeze() compares a fixed
            # arm's router exactly).
            for other in ({'kind': 'category', 'default_category': 'general'}, {'kind': 'fixed', 'choice': 'small'}):
                self.assertIsNone(validate({**case, 'router': other}, tmp))
                for key in PROVENANCE:
                    with self.subTest(kind=other['kind'], key=key), self.assertRaisesRegex(ValueError, f'router.{key} applies to a SystemOne router only'):
                        validate({**case, 'router': {**other, key: PROVENANCE[key]}}, tmp)
            for key in PROVENANCE:
                for bad in ('', ' \n', None, 4, ['0.40.21'], {'version': '0.40.21'}):
                    with self.subTest(key=key, value=bad), self.assertRaisesRegex(ValueError, f'router.{key} must be a nonempty string'):
                        validate({**case, 'router': {**router, key: bad}}, tmp)
            with self.assertRaisesRegex(ValueError, 'Unknown fields: backend_commit'):
                validate({**case, 'router': {**router, 'backend_commit': 'abc'}}, tmp)

    def test_a_decision_run_records_the_fields_and_never_sends_them(self):
        from llm_eval.experiments.decision_models import execute as run
        seen = []

        class Handler(BaseHTTPRequestHandler):
            def log_message(self, *a): pass

            def do_POST(self):
                seen.append(json.loads(self.rfile.read(int(self.headers['Content-Length']))))
                data = json.dumps({'answers': {'route': {'type': 'choice', 'choice': 'code',
                                                         'probabilities': {'code': .9, 'general': .1}}}}).encode()
                self.send_response(200); self.send_header('Content-Length', str(len(data))); self.end_headers(); self.wfile.write(data)
        server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
        thread = threading.Thread(target=server.serve_forever)
        thread.start()
        try:
            with tempfile.TemporaryDirectory() as tmp:
                router = {**SYSTEMONE, 'endpoint': f'http://127.0.0.1:{server.server_port}/v1/systemone', **PROVENANCE}
                result = run({'mode': 'decision', 'parameters': {'suite': self.suite(tmp), 'router': router}}, Path(tmp) / 'out', tmp)
                meta = read_json(Path(tmp) / 'out/routing-metadata.json')
        finally:
            server.shutdown(); server.server_close(); thread.join()
        self.assertEqual(result['status'], 'succeeded')
        self.assertEqual({k: meta['config']['router'][k] for k in PROVENANCE}, PROVENANCE)
        self.assertEqual(len(seen), 2)
        self.assertEqual([sorted(payload) for payload in seen], [['model', 'questions', 'state']] * 2)

    def test_the_bundle_publishes_the_fields_and_the_report_adds_only_the_version_table(self):
        from llm_eval.experiments.decision_models.metrics import report_supplement
        with tempfile.TemporaryDirectory() as a, tempfile.TemporaryDirectory() as b:
            plain, noted = provenance_report(a, SYSTEMONE), provenance_report(b, {**SYSTEMONE, **PROVENANCE})
            readme = (noted / 'README.md').read_text(encoding='utf-8')
            block = ('\n\n## Router provenance\n\nThe serving platform and version each router recorded. Placement notes and host '
                     'attestations, where recorded, are in the [resolved configuration](resolved-config.json).\n\n'
                     '| Case | Hardware | Platform | Version | Model |\n|---|---|---|---|---|\n| provenance | fixture | ollama | 0.40.21 | nimble |')
            self.assertIn(block, readme)
            self.assertEqual(readme.replace(block, '', 1), (plain / 'README.md').read_text(encoding='utf-8'))
            self.assertNotIn('Router provenance', (plain / 'README.md').read_text(encoding='utf-8'))
            for name in ('summary.json', 'summary.csv', 'benchmark-summary.json', 'benchmark-summary.csv', 'decision-models-summary.json'):
                self.assertEqual((noted / name).read_bytes(), (plain / name).read_bytes(), name)
            router = read_json(noted / 'resolved-config.json')['jobs'][0]['parameters']['router']
            self.assertEqual({k: router[k] for k in PROVENANCE}, PROVENANCE)
            records = [json.loads(line) for line in gzip.decompress((noted / 'raw/measurements.jsonl.gz').read_bytes()).splitlines()]
            published = {r['source_file']: r['data'] for r in records if r['record_type'] == 'metadata'}
            self.assertEqual({k: published['job.json']['parameters']['router'][k] for k in PROVENANCE}, PROVENANCE)
            self.assertEqual({k: published['routing-metadata.json']['config']['router'][k] for k in PROVENANCE}, PROVENANCE)
        job = {'job_id': 'j', 'record_type': 'metadata', 'latest_attempt': True, 'source_file': 'job.json',
               'data': {'case_id': 'c', 'hardware_config_id': 'h', 'parameters': {'router': {**SYSTEMONE, 'backend_version': '1.0'}}}}
        self.assertIn('| c | h | ollama | 1.0 | nimble |', report_supplement([job])[1])      # no request yet: no scores, still the version
        self.assertIsNone(report_supplement([job])[0])
        job['data']['parameters']['router'] = SYSTEMONE
        self.assertEqual(report_supplement([job]), (None, ''))

    def test_replay_and_live_pair_across_notes_but_not_across_versions(self):
        from copy import deepcopy
        from llm_eval.experiments.decision_models.protocol import cohort, compare, freeze, router_settings

        def arms(router):
            candidates = {name: {'model': name, 'model_revision': 'r1', 'platform': 'fixture'} for name in ('cheap', 'strong')}
            result = {}
            for name, arm_router, choice in (('fixed-cheap', {'kind': 'fixed', 'choice': 'cheap'}, 'cheap'),
                                             ('fixed-strong', {'kind': 'fixed', 'choice': 'strong'}, 'strong'), ('routed', router, 'strong')):
                tasks = {str(i): {'status': 'ok', 'selected_model': choice, 'prompt_sha256': str(i), 'task_family': str(i),
                                  'quality_pass': True, 'elapsed_s': 2, 'generation_s': 1.5, 'cost_usd': 0, 'total_cost_usd': 0}
                         for i in range(2)}
                result[name] = {'mode': 'live', 'hardware_config_id': 'fixture', 'synthetic': True, 'suite_sha256': 'suite',
                                'policy_sha256': 'policy', 'code_revision': 'rev', 'tasks': tasks,
                                'config': {'router': deepcopy(arm_router), 'candidates': candidates, 'split': 'test'}}
            return result
        router = {**SYSTEMONE, 'criteria': {'cheap': 'easy', 'strong': 'hard'}}
        plain, noted = arms(router), arms({**router, **PROVENANCE})
        self.assertEqual([cohort(arm) for arm in noted.values()], [cohort(arm) for arm in plain.values()])
        self.assertEqual(freeze(noted), freeze(plain))
        replay = deepcopy(noted)
        for arm in replay.values():
            arm['mode'] = 'replay'
            for row in arm['tasks'].values():
                row.update(quality=1, estimated_total_cost_usd=0, estimated_end_to_end_s=1.75)
        live = deepcopy(noted)
        live['routed']['config']['router'].update(placement_notes='22 of 37 layers on the GPU', hardware_attestation='another run')
        self.assertEqual(compare(replay, live)['candidate_tasks'], 2)
        for change in ({'backend_version': '0.40.22'}, {'backend_version': None}):
            other = deepcopy(live)
            other['routed']['config']['router'].update(change)
            if change['backend_version'] is None:
                del other['routed']['config']['router']['backend_version']
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, 'settings differ for routed'):
                compare(replay, other)
        self.assertEqual(router_settings({**router, **PROVENANCE}), {**router, 'backend_version': '0.40.21'})

    def test_matched_comparisons_ignore_the_notes_and_keep_the_version(self):
        from llm_eval.experiments.decision_models import ROUTER_NOTES
        from llm_eval.reporting.evidence import DECISION_ROUTER_NOTES, Evidence, comparison_controls
        from llm_eval.reporting.index import matched
        self.assertEqual(DECISION_ROUTER_NOTES, ROUTER_NOTES)      # the reporting copy of the decision router's notes

        def record(model, **router):
            job = {'experiment_version': 1, 'hardware': {'os_id': 'windows-11-native'},
                   'parameters': {'repeats': 2, 'warmups': 1, 'router': {**SYSTEMONE, 'model': model, 'model_revision': model[0] * 64, **router}}}
            row = {'ranked': True, 'synthetic': False, 'status': 'succeeded', 'score': (2, 2), 'requests': 2, 'os': 'windows-11-native',
                   'hardware': 'raider-windows', 'harness': 'ollama', 'experiment': 'decision-models', 'mode': 'decision',
                   'publication': 'publication', 'model': model, 'job_id': model}
            raw = Evidence(requests=[{'status': 'ok', 'synthetic': False, 'task_id': 't', 'category': 'coding', 'benchmark': 'routing',
                                      'prompt_sha256': '3' * 64, 'repetition': i, 'decision_correct': True} for i in (1, 2)],
                           suites={'coding': {'4' * 64}})
            controls = comparison_controls({'synthetic': False, 'code_revision': '1' * 40}, job, raw, row)
            return {**row, 'controls': controls, 'comparison': digest(controls)}
        plain = [record('a'), record('b')]
        self.assertEqual(sorted(plain[0]['controls']['parameters']['router']), ['criteria', 'instructions', 'kind', 'platform'])
        self.assertEqual(len(matched(plain)), 1)
        noted = [record('a', **PROVENANCE), record('b', **{**PROVENANCE, 'placement_notes': '12 of 37 layers on the GPU',
                                                         'hardware_attestation': 'another sentence'})]
        self.assertEqual(noted[0]['comparison'], noted[1]['comparison'])
        self.assertEqual(noted[0]['controls']['parameters']['router']['backend_version'], '0.40.21')
        self.assertNotIn('placement_notes', noted[0]['controls']['parameters']['router'])
        self.assertEqual(matched([record('a', backend_version='0.40.21'), record('b', backend_version='0.40.22')]), {})

    def test_the_index_and_result_inputs_name_the_router_version(self):
        from llm_eval.reporting.index import collect
        from llm_eval.reporting.reproduction import result_inputs
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name, extra in (('noted', PROVENANCE), ('plain', {})):
                dest = root / 'docs/results/decision-models' / ('campaign-' + name)
                (dest / 'raw').mkdir(parents=True)
                write_json(dest / 'manifest.json', {'experiment_id': 'decision-models', 'publication_id': 'campaign-' + name,
                                                    'campaign_id': 'fixture', 'created_utc': '2026-12-11T00:00:00+00:00',
                                                    'status': 'complete', 'synthetic': False, 'code_revision': 'b' * 40,
                                                    'coverage': [{'job_id': name, 'status': 'succeeded'}]})
                write_json(dest / 'resolved-config.json', {'jobs': [{
                    'job_id': name, 'mode': 'decision', 'case_id': 'ollama-nimble', 'hardware_config_id': 'raider-windows',
                    'hardware': {'os_id': 'windows-11-native'}, 'parameters': {'router': {**SYSTEMONE, **extra}}}]})
                (dest / 'raw/measurements.jsonl.gz').write_bytes(gzip.compress(b''))
            records = {r['job_id']: r for r in collect(root)}
            self.assertEqual((records['noted']['backend_version'], records['plain']['backend_version']), ('0.40.21', None))
            self.assertEqual((records['noted']['harness'], records['noted']['model']), ('ollama', 'nimble'))
            routers = {name: result_inputs(root / 'docs/results/decision-models' / ('campaign-' + name), name)['router']
                       for name in ('noted', 'plain')}
            self.assertEqual(routers['plain'], {'kind': 'systemone', 'model': 'nimble', 'model_revision': 'a' * 64, 'platform': 'ollama'})
            self.assertEqual(routers['noted'], {**routers['plain'], 'backend_version': '0.40.21'})


if __name__=='__main__':unittest.main()
