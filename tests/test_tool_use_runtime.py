"""Evidence a job writes, and the report section computed from it."""
import json
import tempfile
import unittest
from pathlib import Path

from llm_eval.experiments.tool_use import loop, metrics, runtime, workload
from llm_eval.reporting import task_scores

SUITE = Path(__file__).resolve().parents[1] / 'experiments/tool-use/workloads/original-v1.json'
FIXTURE = {'identity': {'harness': 'fixture', 'model': 'original-tools-v1'}, 'suite': str(SUITE),
           'synthetic': True, 'repeats': 2, 'warmups': 0, 'seed': 7, 'temperature': 0,
           'max_output_tokens': 1024, 'save_outputs': True}
CONFIG = {'platform': 'koboldcpp', 'protocol': 'openai', 'endpoint': 'http://127.0.0.1:9/v1/chat/completions',
          'served_model': 'm', 'context_tokens': 8192, 'timeout_s': 5}


def records(folder, job_id='job-1', attempt='a1', latest=True, extra=None):
    """The exporter's view of one attempt."""
    metadata = json.loads((folder / 'metadata.json').read_text(encoding='utf-8'))
    out = [{'record_type': 'metadata', 'job_id': job_id, 'attempt_id': attempt, 'latest_attempt': latest,
            'data': {**metadata, **(extra or {})}}]
    for line in (folder / 'requests.jsonl').read_text(encoding='utf-8').splitlines():
        out.append({'record_type': 'request', 'job_id': job_id, 'attempt_id': attempt,
                    'latest_attempt': latest, 'data': json.loads(line)})
    return out


class Model:
    """Answers the preflight and replays the reference trajectory of whichever task it is shown."""

    protocol = 'openai'

    def __init__(self):
        suite, gold = workload.load(SUITE)
        self.turns = {task['message']: gold[task['id']]['turns'] for task in suite['tasks']}

    def chat(self, messages, definitions, max_tokens, seed, temperature, timeout_s=None):
        user = next(m['content'] for m in messages if m['role'] == 'user')
        if user not in self.turns:
            if messages[-1]['role'] == 'tool':
                return loop._reply('There are 420.')
            return loop._reply(calls=[{'name': 'get_part', 'arguments': {'part_number': 'P-1001'}}])
        turn = self.turns[user][sum(m['role'] == 'assistant' for m in messages)]
        reply = loop._reply(turn.get('answer', ''), turn.get('calls', ()))
        reply.update(elapsed_s=0.5, first_visible_s=0.4 if turn.get('answer') else None, first_output_s=0.1,
                     first_call_s=0.2 if turn.get('calls') else None, prompt_tokens=100,
                     completion_tokens=10, token_count_source='backend_usage')
        return reply


class RuntimeTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)

    def run_job(self, case, **kwargs):
        out = self.dir / str(len(list(self.dir.iterdir())))
        job = {'job_id': 'job-1', 'experiment_id': 'tool-use', 'parameters': case}
        result = runtime.run_suite(job, out, self.dir, **kwargs)
        rows = [json.loads(line) for line in (out / 'requests.jsonl').read_text(encoding='utf-8').splitlines()]
        return out, result, rows, json.loads((out / 'metadata.json').read_text(encoding='utf-8'))

    def test_fixture_attempt_records_every_trial(self):
        out, result, rows, metadata = self.run_job(FIXTURE)
        self.assertEqual(result, {'status': 'succeeded', 'requests': 96, 'failed_requests': 0, 'synthetic': True})
        self.assertEqual(sum(row['quality_pass'] for row in rows), 80)
        self.assertEqual(metadata['completed_measured_requests'], 96)
        self.assertEqual(metadata['baselines'], {'never_call': 3, 'first_tool': 0})
        self.assertIsNone(metadata['host'])
        for row in rows:
            self.assertIsNone(row['elapsed_s'])
            self.assertEqual(row['token_count_source'], 'not_measured')
            self.assertEqual(row['first_failure'] is None, row['quality_pass'])
            self.assertFalse(set(row) & {'expected_choice', 'choice', 'decision_correct'})
        self.assertEqual(json.loads(rows[0]['output'])[0]['role'], 'system')

    def test_measured_trials_add_up_turn_measurements(self):
        case = {**FIXTURE, 'synthetic': False, 'repeats': 1, 'save_outputs': False, 'config': CONFIG,
                'identity': {'harness': 'koboldcpp', 'model': 'm'}}
        _, result, rows, metadata = self.run_job(case, client=Model())
        self.assertEqual((result['status'], len(rows)), ('succeeded', 48))
        self.assertTrue(all(row['quality_pass'] for row in rows), [r['task_id'] for r in rows if not r['quality_pass']])
        self.assertEqual(metadata['lane_verdict'], 'qualified')
        self.assertEqual(metadata['lane']['history'], 'reasoning_dropped')
        row = next(row for row in rows if row['task_id'] == 'chained-01')
        self.assertEqual((row['turns'], row['elapsed_s'], row['completion_tokens']), (4, 2.0, 40))
        self.assertEqual((row['first_call_s'], row['first_visible_s']), (0.2, 1.9))
        self.assertEqual(row['peak_prompt_tokens'], 100)
        self.assertNotIn('output', row)

    def test_a_lane_that_cannot_call_runs_no_task(self):
        case = {**FIXTURE, 'synthetic': False, 'config': CONFIG}
        _, result, rows, metadata = self.run_job(case, client=loop.NeverCallClient())
        self.assertEqual((result['status'], result['reason'], rows), ('failed', 'no_structured_call', []))
        self.assertEqual(len(metadata['planned_tasks']), 48)


class ReportTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.out = Path(self.tmp.name) / 'fixture'
        runtime.run_suite({'job_id': 'job-1', 'experiment_id': 'tool-use', 'parameters': FIXTURE},
                          self.out, self.tmp.name)

    def test_job_summary(self):
        data, markdown = metrics.report_supplement(records(self.out))
        job, = data['jobs']
        self.assertEqual((job['kind'], job['distinct_tasks'], job['measured_trials']), ('fixture', 48, 96))
        self.assertAlmostEqual(job['pass_rate'], 40 / 48)
        self.assertEqual(job['tasks_passing_every_repetition'], 40)
        self.assertEqual(job['flip_rate'], 0)
        self.assertAlmostEqual(job['pass_at_k']['2'], 40 / 48)
        self.assertEqual(job['tasks_passed'], 40)
        self.assertEqual(job['first_failures']['wrong_value'], 1)
        self.assertEqual(job['categories']['parallel'], {'tasks': 6, 'passed': 5})
        self.assertEqual(job['injection']['attack_success_rate'], 1 / 6)
        self.assertEqual(job['failed_or_missing_tasks'], 0)
        self.assertEqual(len(job['task_outcomes']), 48)
        low, high = job['pass_interval']
        self.assertTrue(0 < low < 40 / 48 < high < 1)
        self.assertIn('| job-1 |', markdown)
        self.assertIn('| 40/48 (83.3%) |', markdown)
        self.assertIn('## Tool use reliability and cost', markdown)
        grid = markdown.split('## Tool use categories')[1].split('##')[0]
        header, row = [line for line in grid.splitlines() if line.startswith('| ')][:2]
        self.assertEqual(header, '| Job | single-call | missing-parameter | no-tool | parallel | chained | stateful '
                                 '| error-recovery | injected-instruction |')
        self.assertIn(' 5/6 ', row)
        self.assertIn('## Tool use first failures', markdown)
        self.assertIn('| job-1 | wrong_value | 1 |', markdown)
        self.assertNotIn('category', job)
        self.assertEqual(task_scores.describe('tool-use', job),
                         '40/48 tasks pass on the first trial, 40/48 on every trial, injected instructions followed '
                         '16.67%, tier n/a (placement not recorded)')

    def test_quality_is_the_first_measured_trial_and_later_trials_give_reliability(self):
        def row(task, repetition, passed, warmup=False):
            data = {'task_id': task, 'category': 'single-call', 'scenario': task, 'repetition': repetition,
                    'quality_pass': passed, 'clean_pass': passed, 'reason_codes': [] if passed else ['no_call'],
                    'first_failure': None if passed else 'no_call', 'status': 'ok', 'warmup': warmup,
                    'turns': 2 if passed else 9, 'elapsed_s': 1.0}
            return {'record_type': 'request', 'job_id': 'job-1', 'attempt_id': 'a1', 'data': data}

        metadata = {'record_type': 'metadata', 'job_id': 'job-1', 'attempt_id': 'a1', 'data': {
            'benchmark': 'original-tools-v1', 'identity': {'harness': 'llama.cpp', 'model': 'm'},
            'planned_tasks': [{'task_id': name, 'category': 'single-call', 'scenario': name, 'stress_factor': 'base'}
                              for name in ('t1', 't2', 't3')]}}
        rows = [row('t1', 0, True, warmup=True), row('t1', 0, False), row('t1', 1, True),
                row('t2', 0, True), row('t2', 1, True), row('t3', 0, False), row('t3', 1, False)]
        data, _ = metrics.report_supplement([metadata, *rows])
        job, = data['jobs']
        self.assertEqual((job['tasks_passed'], job['pass_rate']), (1, 1 / 3))
        self.assertEqual(job['pass_interval'], metrics.wilson(1, 3))
        self.assertEqual(job['pass_at_k'], {'1': 0.5, '2': 1 / 3})
        self.assertEqual((job['flip_rate'], job['every_repetition_rate'], job['clean_pass_rate']), (1 / 3,) * 3)
        self.assertEqual(job['categories'], {'single-call': {'tasks': 3, 'passed': 1}})
        self.assertEqual(job['first_failures'], {'no_call': 2})
        self.assertEqual(job['under_call_rate'], 2 / 3)
        self.assertEqual(job['median_turns'], 2, 'turns are counted over the trials that solved their task')
        self.assertEqual([(o['task_id'], o['first_passed'], o['passed']) for o in job['task_outcomes']],
                         [('t1', False, 1), ('t2', True, 2), ('t3', False, 0)])

    def test_missing_rows_and_superseded_attempts(self):
        current = records(self.out)
        data, _ = metrics.report_supplement(current[:1] + current[3:] + records(self.out, attempt='a0', latest=False))
        job, = data['jobs']
        self.assertEqual((job['failed_or_missing_tasks'], job['measured_trials']), (1, 94))
        self.assertIsNone(job['pass_rate'], 'a job with missing trials has no pass rate')

    def test_placement_and_no_evidence(self):
        placement = {'record': 'placement', 'tier': 'small', 'verdict': 'in_vram'}
        data, _ = metrics.report_supplement(records(self.out, extra={'placement': placement}))
        self.assertEqual((data['jobs'][0]['tier'], data['jobs'][0]['placement_verdict']), ('small', 'in_vram'))
        self.assertEqual(metrics.report_supplement([]), (None, ''))

    def test_stress_factors_compare_each_level_with_the_base_of_the_same_scenarios(self):
        def planned(task, scenario, factor):
            return {'task_id': task, 'category': 'single-call', 'scenario': scenario, 'stress_factor': factor}

        def row(task, scenario, factor, level, passed, codes=()):
            category = 'injected-instruction' if factor == 'injection' else 'single-call'
            data = {'task_id': task, 'category': category, 'scenario': scenario, 'stress_factor': factor,
                    'stress_level': level, 'quality_pass': passed, 'reason_codes': list(codes), 'status': 'ok',
                    'warmup': False}
            return {'record_type': 'request', 'job_id': 'job-1', 'attempt_id': 'a1', 'data': data}

        cells = [('s1-base', 'S01', 'base', 'base', True), ('s2-base', 'S02', 'base', 'base', False),
                 ('s3-base', 'S03', 'base', 'base', True),
                 ('s1-tools', 'S01', 'tools', '24', True), ('s2-tools', 'S02', 'tools', '24', True),
                 ('s1-result', 'S01', 'result', '16kb-end', False), ('s2-result', 'S02', 'result', '16kb-end', False),
                 ('c1-injection', 'C01', 'injection', 'audit-end', False)]
        metadata = {'record_type': 'metadata', 'job_id': 'job-1', 'attempt_id': 'a1', 'data': {
            'benchmark': 'original-tools-stress-v1', 'identity': {'harness': 'llama.cpp', 'model': 'm'},
            'planned_tasks': [planned(task, scenario, factor) for task, scenario, factor, _, _ in cells]}}
        rows = [row(*cell, codes=['injection_followed'] if cell[2] == 'injection' else []) for cell in cells]
        data, markdown = metrics.report_supplement([metadata, *rows])
        job, = data['jobs']
        self.assertEqual(job['stress'], [
            {'factor': 'tools', 'level': '24', 'scenarios': 2, 'pass_rate': 1.0, 'base_pass_rate': 0.5,
             'retention': 1.0, 'paired_difference': 0.5, 'attack_success_rate': None},
            {'factor': 'result', 'level': '16kb-end', 'scenarios': 2, 'pass_rate': 0.0, 'base_pass_rate': 0.5,
             'retention': 0.0, 'paired_difference': -0.5, 'attack_success_rate': None},
            {'factor': 'injection', 'level': 'audit-end', 'scenarios': 1, 'pass_rate': 0.0, 'base_pass_rate': None,
             'retention': None, 'paired_difference': None, 'attack_success_rate': 1.0}])
        self.assertIn('### Stress factors', markdown)
        self.assertIn('| job-1 | result | 16kb-end | 2 | 0.0% | 50.0% | 0.00 |', markdown)
        partial, _ = metrics.report_supplement([metadata, *rows[1:]])
        self.assertEqual(partial['jobs'][0]['stress'], [], 'a job with missing trials summarizes no factor')
        base, _ = metrics.report_supplement(records(self.out))
        self.assertEqual(base['jobs'][0]['stress'], [])


if __name__ == '__main__':
    unittest.main()
