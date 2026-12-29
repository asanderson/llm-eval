import contextlib
import copy
import gzip
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

from llm_eval import outcomes
from llm_eval.common import read_json, write_json
from llm_eval.orchestration.scheduler import initialize
from llm_eval.orchestration.planner import revision
from llm_eval.reporting.experiment import build_report, summaries
from llm_eval.reporting.publish import publish_report, validate_bundle, git as real_git

ROOT=Path(__file__).resolve().parents[1]

class FakeGitHub:
    def __init__(self):self.pr=None;self.created=0;self.fail=False
    def find(self,branch):return self.pr
    def request(self,method,path,body):
        if self.fail:self.fail=False;raise ConnectionError('fixture failure after push')
        if method=='POST':self.created+=1
        self.pr={'state':'open','number':1,'html_url':'https://github.com/asanderson/llm-eval/pull/fixture','body':body['body']}
        return self.pr

class ReportingTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup);self.root=Path(self.tmp.name)
        job={'job_id':'job','experiment_id':'decision-models','experiment_run_id':'routing','case_id':'fixed','mode':'decision',
             'hardware_config_id':'fixture','hardware':{'os_id':'fixture'},'parameters':{'synthetic':True,'router':{'kind':'fixed'}},'status':'planned','reason':None}
        plan={'campaign_id':'fixture','root':str(ROOT),'code_revision':revision(ROOT),'inputs':{},'jobs':[job],
              'experiments':[{'experiment_id':'decision-models','experiment_run_id':'routing','job_ids':['job']}],
              'reporting':{'on_experiment_end':True}}
        self.campaign=initialize(plan,self.root);state=read_json(self.campaign/'campaign.json')
        rel='experiments/routing/jobs/job/attempt';out=self.campaign/rel;out.mkdir(parents=True)
        rows=[{'category':'math','benchmark':'fixture','status':'ok','warmup':False,'synthetic':True,'expected_choice':'math','choice':'math','decision_correct':True,'elapsed_s':2,'output':'private text'},
              {'category':'math','benchmark':'fixture','status':'error','warmup':False,'synthetic':True,'expected_choice':'math','elapsed_s':4},
              {'category':'math','benchmark':'fixture','status':'ok','warmup':True,'synthetic':True,'elapsed_s':999}]
        (out/'requests.jsonl').write_text('\n'.join(json.dumps(r) for r in rows)+'\n')
        write_json(out/'job.json',job);write_json(out/'metadata.json',{'api_key':'not-a-real-secret','endpoint':'http://private.example','config':{'model':'fixture'}})
        (out/'reports').mkdir();(out/'reports/scores.csv').write_text('release,score\nfixture-release,0\n')
        state['jobs']['job']={'status':'failed','attempts':[{'attempt_id':'attempt','output':rel,'status':'failed'}]};state['status']='incomplete'
        write_json(self.campaign/'campaign.json',state)
        self.experiment=self.campaign/'experiments/routing'
        self.report=build_report(self.experiment)

    def test_raw_summary_and_deterministic_export(self):
        spec,manifest,size=validate_bundle(self.report);dest=self.report/'bundle'/spec['report_path']
        rows=read_json(dest/'summary.json');self.assertEqual(rows[0]['requests'],2)
        self.assertEqual(rows[0]['decision_accuracy'],.5);self.assertEqual(rows[0]['elapsed_s_median'],2)
        raw=gzip.decompress((dest/'raw/measurements.jsonl.gz').read_bytes()).decode()
        self.assertNotIn('private text',raw);self.assertNotIn('not-a-real-secret',raw);self.assertNotIn('private.example',raw)
        self.assertEqual(manifest['status'],'incomplete')
        readme=(dest/'README.md').read_text(encoding='utf-8')
        self.assertIn('## Measurements by harness and model',readme)
        self.assertIn('| Harness | Model | Category | Tasks | Quality passes by task | Requests | Errors or missing | Cut at cap / invalid / wrong | Decision accuracy | Median seconds | Output tokens/s | Job |',readme)
        self.assertIn('| fixed | fixed | math | unavailable | unavailable | 2 | 1 | 0 / 0 / 0 | 0.5 | 2 | unavailable | `job` |',readme)      # these rows name no task
        header,rule=readme.splitlines()[readme.splitlines().index('## Measurements by harness and model')+2:][:2]
        self.assertEqual(header.count('|'),rule.count('|'))
        self.assertIn('| fixed | fixture | fixture | fixed | fixed | failed |',readme)
        self.assertEqual(read_json(dest/'benchmark-summary.json')[0]['data']['score'],'0')
        fingerprint=spec['report_fingerprint'];build_report(self.experiment)
        self.assertEqual(validate_bundle(self.report)[0]['report_fingerprint'],fingerprint)

    def test_quality_counts_each_task_once_and_time_counts_every_request(self):
        out=self.campaign/'experiments/routing/jobs/job/attempt'
        def request(task,repetition,passed,**extra):
            return {'category':'math','benchmark':'fixture','task_id':task,'repetition':repetition,'status':'ok','warmup':False,'synthetic':True,
                    'quality_check_applicable':True,'quality_pass':passed,'elapsed_s':2,**extra}
        rows=[request('a',0,True),request('a',1,True),request('a',2,True),      # passes: counted once
              request('b',1,True),request('b',0,False),request('b',2,True),      # its first measured request failed
              request('c',0,True,status='invalid',quality_pass=False),request('c',1,True),request('c',2,True),      # an invalid first answer
              request('d',0,True,quality_check_applicable=False),request('d',1,True,quality_check_applicable=False),      # no check applies
              request('a',0,False,warmup=True)]
        (out/'requests.jsonl').write_text('\n'.join(json.dumps(r) for r in rows)+'\n')
        report=build_report(self.experiment);dest=report/'bundle'/read_json(report/'publication.json')['report_path']
        readme=(dest/'README.md').read_text(encoding='utf-8')
        self.assertIn('| fixed | fixed | math | 4 | 1/3 | 11 | 1 | 0 / 1 / 1 | unavailable | 2 | unavailable | `job` |',readme)      # c's invalid reply, b's wrong one
        self.assertIn('Quality counts each task once, by its first measured request',readme)
        self.assertEqual(read_json(dest/'summary.json')[0]['quality_check_n'],9)      # the summary files keep their request counts

    def test_summary_rows_count_the_request_classes_and_the_table_shows_three_of_them(self):
        out=self.campaign/'experiments/routing/jobs/job/attempt'
        def request(task,**extra):
            return {'category':'math','benchmark':'fixture','task_id':task,'repetition':0,'status':'ok','warmup':False,'synthetic':True,
                    'quality_pass':True,'elapsed_s':2,**extra}
        cut={'status':'invalid','finish_reason':'length','quality_pass':False}
        rows=[request('a'),request('b'),request('c',quality_pass=False),request('d',**cut),request('e',**cut),
              request('f',status='invalid',finish_reason='stop',quality_pass=False),request('g',status='error',quality_pass=False),
              request('h',quality_check_applicable=False),request('a',warmup=True,**cut)]      # the warmup counts nowhere
        (out/'requests.jsonl').write_text('\n'.join(json.dumps(r) for r in rows)+'\n')
        report=build_report(self.experiment);dest=report/'bundle'/read_json(report/'publication.json')['report_path']
        row,=read_json(dest/'summary.json')
        counted={key:value for key,value in row.items() if key.startswith('outcome_')}
        self.assertEqual(counted,{'outcome_correct':2,'outcome_wrong':1,'outcome_cap_exhausted':2,'outcome_invalid_output_contract':1,
                                  'outcome_error':1,'outcome_unscored':1})
        self.assertEqual(list(counted),['outcome_'+name for name in outcomes.CLASSES])
        self.assertEqual(sum(counted.values()),row['requests'])
        self.assertEqual(row['outcome_cap_exhausted']+row['outcome_invalid_output_contract']+row['outcome_error'],row['errors_or_missing'])
        self.assertIn('| fixed | fixed | math | 8 | 2/7 | 8 | 4 | 2 / 1 / 1 | unavailable |',(dest/'README.md').read_text(encoding='utf-8'))
        fields=(dest/'summary.csv').read_text(encoding='utf-8').splitlines()[0].split(',')
        start=fields.index('errors_or_missing')+1
        self.assertEqual(fields[start:start+6],['outcome_'+name for name in outcomes.CLASSES])      # flat fields, beside the counts they split

    def test_a_projection_can_leave_the_request_classes_out_of_its_summary_rows(self):
        records=[{'record_type':'request','latest_attempt':True,'job_id':'j','data':{'status':'ok','warmup':False}}]
        (full,),(bare,)=summaries(records),summaries(records,outcome_classes=False)
        self.assertEqual([key for key in full if key not in bare],['outcome_'+name for name in outcomes.CLASSES])
        self.assertEqual({key:full[key] for key in bare},bare)
        self.assertEqual((full['outcome_unscored'],full['requests']),(1,1))

    def test_only_a_newline_ends_a_record(self):
        """json.dumps(..., ensure_ascii=False) leaves U+2028, U+2029 and U+0085 as they are, and str.splitlines() ends a line at each of them."""
        out=self.campaign/'experiments/routing/jobs/job/attempt';text='one\u2028two\u2029three\x85four'
        def write(path,record):path.write_text(json.dumps(record,ensure_ascii=False)+'\n',encoding='utf-8')
        write(out/'requests.jsonl',{'category':'math','benchmark':'fixture','status':'ok','warmup':False,'synthetic':True,'elapsed_s':2,'output':text,'note':text})
        (out/'model_judgment').mkdir();write(out/'model_judgment/scores.jsonl',{'note':text})
        report=build_report(self.experiment);dest=report/'bundle'/read_json(report/'publication.json')['report_path']
        raw=gzip.decompress((dest/'raw/measurements.jsonl.gz').read_bytes()).decode()
        records=[json.loads(line) for line in raw.split('\n') if line]
        self.assertEqual([r['record_type'] for r in records if r['data'].get('note')==text],['judgment','request'])
        self.assertTrue(publish_report(report,ROOT,dry_run=True)['dry_run'])      # the archive itself holds the three characters

    def test_size_tamper_and_dry_run(self):
        self.assertTrue(publish_report(self.report,ROOT,dry_run=True)['dry_run'])
        spec=read_json(self.report/'publication.json');spec['max_artifact_bytes']=1;write_json(self.report/'publication.json',spec)
        with self.assertRaisesRegex(ValueError,'size'):validate_bundle(self.report)
        spec['max_artifact_bytes']=10000000;write_json(self.report/'publication.json',spec)
        (self.report/'bundle'/spec['report_path']/'summary.csv').write_text('tampered')
        with self.assertRaisesRegex(ValueError,'integrity'):validate_bundle(self.report)

    def test_push_failure_recovery_and_existing_pr_reuse(self):
        bare=self.root/'remote.git';repo=self.root/'repo'
        def run(*args):subprocess.run(args,check=True,capture_output=True)
        run('git','init','--bare',str(bare));run('git','init','-b','main',str(repo))
        (repo/'README.md').write_text('# Test repository\n')
        run('git','-C',str(repo),'add','README.md');run('git','-C',str(repo),'-c','user.name=Fixture','-c','user.email=fixture@example.com','commit','-m','initial')
        run('git','-C',str(repo),'remote','add','origin',str(bare));run('git','-C',str(repo),'push','-u','origin','main')
        api=FakeGitHub();api.fail=True
        def fixture_git(root,*args,**kwargs):
            if args==('remote','get-url','origin'):return 'https://github.com/asanderson/llm-eval.git'
            return real_git(root,*args,**kwargs)
        with patch('llm_eval.reporting.publish.git',side_effect=fixture_git),patch.dict(os.environ,{'GH_TOKEN':'','GITHUB_TOKEN':''}):
            with self.assertRaises(ConnectionError):publish_report(self.report,repo,api=api)
            first=publish_report(self.report,repo,api=api)
            second=publish_report(self.report,repo,api=api)
        self.assertEqual(api.created,1);self.assertEqual(first['commit'],second['commit'])
        self.assertEqual(real_git(repo,'status','--porcelain'),'')
        self.assertTrue(read_json(self.report/'publication.json')['draft'])

    def test_real_local_worker_finishes_and_generates_report(self):
        from llm_eval.orchestration.planner import compile_campaign
        from llm_eval.orchestration.scheduler import run_campaign
        inventory=read_json(ROOT/'configs/targets/local.example.json')
        inventory['targets']['raider']['lock_root']=str(self.root/'worker-locks')
        write_json(self.root/'inventory.json',inventory)
        campaign=read_json(ROOT/'campaigns/routing-smoke.json');campaign['inventory']='inventory.json'
        write_json(self.root/'campaign.json',campaign)
        plan=compile_campaign(self.root/'campaign.json',ROOT)
        with patch('llm_eval.orchestration.resources.lock_root',return_value=self.root/'coordinator-locks'):
            directory=initialize(plan,self.root/'real-worker')
            self.assertEqual(run_campaign(directory),0)
            self.assertEqual(run_campaign(directory),0)
        state=read_json(directory/'campaign.json')
        self.assertEqual(state['status'],'succeeded')
        self.assertEqual(len(next(iter(state['jobs'].values()))['attempts']),1)
        receipt=next(iter(state['reports'].values()))
        self.assertEqual(receipt['status'],'generated')
        self.assertEqual(validate_bundle(directory/receipt['report'])[1]['status'],'complete')

def fixed_routing_report(root, experiment='llm-routing'):
    """A generic decision-models report built from fixed inputs (fixed campaign name, time, revision, attempt): every byte of its
    text files is a function of the reporting code alone. `experiment` is the id its campaign was planned with: by default
    `llm-routing`, the experiment's former id, which the pinned digests below were computed for."""
    from llm_eval.core.contracts import atomic_json
    campaign=Path(root)/'campaign-20261112T000000Z-0000abcd';rel='experiments/routing/jobs/job/attempt';out=campaign/rel;out.mkdir(parents=True)
    job={'job_id':'job','experiment_id':experiment,'experiment_run_id':'routing','case_id':'fixed','mode':'decision','hardware_config_id':'fixture',
         'hardware':{'os_id':'fixture'},'parameters':{'synthetic':True,'router':{'kind':'fixed'}},'status':'planned','reason':None}
    exp={'experiment_id':experiment,'experiment_run_id':'routing','job_ids':['job'],'version':1,'mode':'decision'}
    atomic_json(campaign/'plan.json',{'campaign_id':'fixture','root':str(ROOT),'code_revision':'a'*40,'inputs':{'/fixture/case.json':'b'*64},'jobs':[job],
                                      'experiments':[exp],'reporting':{'on_experiment_end':True}})
    atomic_json(campaign/'campaign.json',{'schema_version':2,'campaign_id':'fixture','created_utc':'2026-11-12T00:00:00+00:00','status':'incomplete','reports':{},
                                          'jobs':{'job':{'status':'failed','reason':None,'attempts':[{'attempt_id':'attempt','output':rel,'status':'failed'}]}}})
    atomic_json(campaign/'experiments/routing/experiment.json',{**exp,'campaign_id':'fixture','code_revision':'a'*40})
    rows=[{'category':'math','benchmark':'fixture','status':'ok','warmup':False,'synthetic':True,'expected_choice':'math','choice':'math','decision_correct':True,'elapsed_s':2,'output':'private text'},
          {'category':'math','benchmark':'fixture','status':'error','warmup':False,'synthetic':True,'expected_choice':'math','elapsed_s':4}]
    (out/'requests.jsonl').write_bytes(''.join(json.dumps(r)+'\n' for r in rows).encode())
    write_json(out/'job.json',job);write_json(out/'metadata.json',{'api_key':'not-a-real-secret','endpoint':'http://private.example','config':{'model':'fixture'}})
    (out/'reports').mkdir();(out/'reports/scores.csv').write_bytes(b'release,score\nfixture-release,0\n')
    return build_report(campaign/'experiments/routing')


def text_digests(report):
    """{bundle file: sha256 of its text, LF line ends; of the decompressed bytes for the archive}; the PNG chart (rendering
    library) and the manifest and receipt (which hash the chart) are left out."""
    out={}
    for p in sorted((report/'bundle').rglob('*')):
        if p.is_file() and p.suffix!='.png' and p.name!='manifest.json':
            data=gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes().replace(b'\r\n',b'\n')
            out[p.relative_to(report/'bundle').as_posix()]=hashlib.sha256(data).hexdigest()
    return out


PUBLICATION='docs/results/llm-routing/campaign-20261112T000000Z-0000abcd-routing/'
# Computed with the reporting code before package F (d3c7cc7) for fixed_routing_report, whose campaign names the former id.
# README.md was computed again on 2026-12-25, when the measurements table got its task columns and the interpretation
# its sentence on them (it was f1a6550e…9454b). README.md, summary.csv and summary.json were computed again on 2026-12-28,
# when the table got the column `Cut at cap / invalid / wrong` and each summary row its six `outcome_*` counts (they were
# 84afdd4b…10bc8, c6006f01…5e479 and a21d1580…d672d); the other four files are as before.
BASE_TEXT_DIGESTS={k:v for k,v in {
    PUBLICATION+'README.md':'92b3c73b04c6c667130749359d9f4a72809909dd4c9a0c37ffdb38d97586792d',
    PUBLICATION+'benchmark-summary.csv':'8333f1dca0f881692f30a4b843dee3428c8162741bb4b1dac8e5b663689732d1',
    PUBLICATION+'benchmark-summary.json':'a260f71a5b074a57fd4c80d4781d10e358a86fa133fbe6f891bb49420d350f47',
    PUBLICATION+'raw/measurements.jsonl.gz':'53f8943aeb558f8346c200a2ae526ab1fdfadb464eb2bcc70675fba539be8f87',
    PUBLICATION+'resolved-config.json':'35125c0d9ee8bf5386eb43add25d14097176a252d0359ef6b94e5e3656955e3b',
    PUBLICATION+'summary.csv':'0631c753c05fb82b0e2f7bd723b44de006a514564b5e30bd1f7b6668eb87ffed',
    PUBLICATION+'summary.json':'9121971646d10a47e39c7b5063193972816c9f6432d7451d07543001869d8c36',
}.items()}


class ProjectionTests(unittest.TestCase):
    setUp=ReportingTests.setUp
    def test_the_renamed_experiment_changes_only_its_id_in_the_bundle(self):
        """A campaign planned before the rename (former id `llm-routing`) still reports the pinned bundle; one planned with
        `decision-models` gives the same bundle with the new id in its paths and text, and nothing else changed."""
        def texts(report,experiment):
            return {p.relative_to(report/'bundle').as_posix().replace(experiment,'ID'):
                    (gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes()).replace(b'\r\n',b'\n').replace(experiment.encode(),b'ID')
                    for p in sorted((report/'bundle').rglob('*')) if p.is_file() and p.suffix!='.png' and p.name!='manifest.json'}
        with tempfile.TemporaryDirectory() as old,tempfile.TemporaryDirectory() as new:
            former,current=fixed_routing_report(old),fixed_routing_report(new,'decision-models')
            self.assertEqual(text_digests(former),BASE_TEXT_DIGESTS)
            self.assertTrue(read_json(current/'publication.json')['report_path'].startswith('docs/results/decision-models/'))
            self.assertEqual(texts(former,'llm-routing'),texts(current,'decision-models'))
    def test_generic_experiments_keep_their_bundle(self):
        # Pinned against the digests the reporting code produced before package F (d3c7cc7) for the same fixed inputs.
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(text_digests(fixed_routing_report(tmp)),BASE_TEXT_DIGESTS)
        spec,manifest,_=validate_bundle(self.report)
        files=sorted(manifest['files'])
        self.assertEqual(sorted(Path(f).name for f in files),['README.md','benchmark-summary.csv','benchmark-summary.json','latency.png',
                                                             'measurements.jsonl.gz','resolved-config.json','summary.csv','summary.json'])
        self.assertNotIn('projection',manifest);self.assertNotIn('canonical_bytes',manifest)
        plan=read_json(self.campaign/'plan.json');plan['reporting']['include_outputs']=True;write_json(self.campaign/'plan.json',plan)
        report=build_report(self.experiment);dest=report/'bundle'/read_json(report/'publication.json')['report_path']
        self.assertIn('private text',gzip.decompress((dest/'raw/measurements.jsonl.gz').read_bytes()).decode())

class BytesTests(unittest.TestCase):
    setUp=ReportingTests.setUp

    def create_remotes(self):
        # An upstream base, an outsider's fork, then an ordinary clone of the fork.
        upstream=self.root/'upstream.git'
        fork=self.root/'fork.git'
        repo=self.root/'repo'
        fixture=self.root/'base'
        def run(*args):
            subprocess.run(['git',*map(str,args)],check=True,capture_output=True)
        run('init','-b','main',fixture)
        (fixture/'README.md').write_bytes(b'# Test repository\n')
        (fixture/'.gitattributes').write_bytes((ROOT/'.gitattributes').read_bytes())
        run('-C',fixture,'add','.')
        run('-C',fixture,'-c','user.name=Fixture','-c','user.email=f@example.com','commit','-m','fixture')
        run('clone','--bare',fixture,upstream)
        run('clone','--bare',upstream,fork)
        run('clone',fork,repo)
        real_git(repo,'config','core.autocrlf','true')
        real_git(repo,'remote','add','upstream',upstream)
        return upstream,fork,repo

    @staticmethod
    def fixture_git(root,*args,**kwargs):
        if args==('remote','get-url','upstream'):
            return 'https://github.com/asanderson/llm-eval.git'
        if args==('remote','get-url','--push','--all','origin'):
            return 'https://github.com/contributor/llm-eval.git'
        if args==('remote','get-url','origin'):
            return 'https://github.com/asanderson/llm-eval.git'
        return real_git(root,*args,**kwargs)

    def test_contributor_prepares_reviews_and_pushes_only_to_fork(self):
        upstream,fork,repo=self.create_remotes()
        (repo/'README.md').write_bytes(b'private uncommitted work\n')
        branches=real_git(upstream,'show-ref','--heads')
        spec,manifest,_=validate_bundle(self.report)
        with patch('llm_eval.reporting.publish.git',side_effect=self.fixture_git), \
                patch.dict(os.environ,{'GH_TOKEN':'','GITHUB_TOKEN':''}), \
                patch('llm_eval.reporting.publish.GitHub',side_effect=AssertionError('fork preparation contacted GitHub')):
            receipt=publish_report(self.report,repo,prepare_fork='contributor/llm-eval')
            from llm_eval.reporting.cli import main
            output=io.StringIO()
            with contextlib.redirect_stdout(output):
                self.assertEqual(main(['publish-results','--input',str(self.report),'--project-root',str(repo),
                                       '--prepare-fork','contributor/llm-eval']),0)
            again=json.loads(output.getvalue())
        self.assertEqual(receipt,again)
        self.assertEqual((repo/'README.md').read_bytes(),b'private uncommitted work\n')
        self.assertEqual(real_git(repo,'branch','--show-current'),'main')
        self.assertEqual(real_git(fork,'show-ref','--heads'),branches)
        self.assertTrue(receipt['draft'])
        self.assertIn('asanderson/llm-eval/compare/main...contributor:',receipt['compare_url'])
        subprocess.run(receipt['push'].split(),cwd=repo,check=True,capture_output=True)
        self.assertEqual(real_git(upstream,'show-ref','--heads'),branches)
        clone=self.root/'viewer'
        subprocess.run(['git','clone','--branch',receipt['branch'],str(fork),str(clone)],check=True,capture_output=True)
        for name,sha in manifest['files'].items():
            data=(clone/name).read_bytes()
            self.assertEqual(hashlib.sha256(data).hexdigest(),sha,name)
            if name.endswith(('.csv','.json','.md')):
                self.assertNotIn(b'\r',data)
        self.assertEqual((clone/spec['report_path']/'manifest.json').read_bytes(),
                         (self.report/'bundle'/spec['report_path']/'manifest.json').read_bytes())

    def test_generic_staged_and_committed_byte_checks_block_a_push(self):
        _,bare,repo=self.create_remotes()
        spec,_,_=validate_bundle(self.report)
        for timing in ('stage','commit'):
            def race(root,*args,**kwargs):
                if ((timing=='stage' and args[:3]==('add','-f','-A'))
                    or (timing=='commit' and args[0]=='-c' and 'commit' in args)):
                    path=Path(root)/spec['report_path']/'summary.csv'
                    path.write_bytes(path.read_bytes()+b'corrupt\n')
                    real_git(root,'add','--',str(path))
                return self.fixture_git(root,*args,**kwargs)
            with self.subTest(timing=timing),patch('llm_eval.reporting.publish.git',side_effect=race), \
                    self.assertRaisesRegex(ValueError,'bytes differ.*summary.csv'):
                publish_report(self.report,repo,api=FakeGitHub())
            self.assertEqual(real_git(bare,'for-each-ref','--format=%(refname:short)','refs/heads'),'main')

if __name__=='__main__':unittest.main()
