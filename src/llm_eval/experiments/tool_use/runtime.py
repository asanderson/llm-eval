"""Run one job's trials and write the evidence files a report reads."""
import json
from contextlib import nullcontext
from pathlib import Path

from llm_eval.common import digest, sha256_file, write_json
from llm_eval.experiments.content_common import CASE_FIELDS, MEASUREMENTS
from llm_eval.experiments.tool_use import conformance, lanes, loop, scoring, tools, workload
from llm_eval.telemetry import Sampler, host_snapshot

PROTOCOL_BENCHMARK = 'tool-protocol-v1'
MAX_OUTPUT_TOKENS = 2048
TRIAL_TIMEOUT_REQUESTS = 3      # the default trial limit, in request timeouts
FIXTURE_CONTEXT = 16384      # a fixture has no server: this is the largest context that a suite is measured in
# Verdicts and reason counts of one trial, copied from the scorer to the row.
SCORE_FIELDS = ('state_pass', 'answer_pass', 'effects_pass', 'behavior_pass', 'clean_pass', 'milestones_reached',
                'milestones_total', 'first_failure', 'reason_codes', 'tool_calls', 'invalid_calls', 'repeated_calls')


def measurement_of(case):
    values = {key: case.get(key, default) for key, default in
              (('repeats', 3), ('warmups', 1), ('max_output_tokens', MAX_OUTPUT_TOKENS),
               ('seed', 0), ('temperature', 0), ('synthetic', False))}
    if case.get('sampling', 'engine') != 'engine':
        values['sampling'] = case['sampling']
    return values


def planned_tasks(suite):
    return [{'task_id': task['id'], 'category': task['category'], 'scenario': task['scenario'],
             'stress_factor': task.get('stress_factor', 'base'), 'quality_pass': False}
            for task in suite['tasks']]


def limits(case):
    """Trial and request time limits and the context the history must fit."""
    config = case.get('config', {})
    request = config.get('timeout_s', 600)
    return {'trial_timeout_s': case.get('trial_timeout_s', TRIAL_TIMEOUT_REQUESTS * request),
            'request_timeout_s': request, 'context_tokens': config.get('context_tokens', FIXTURE_CONTEXT)}


def baselines(suite, gold):
    """How many tasks a model passes by never calling, or by always calling the first tool."""
    counts = {}
    for name, factory in (('never_call', loop.NeverCallClient), ('first_tool', loop.FirstToolClient)):
        counts[name] = 0
        for task in suite['tasks']:
            trial = loop.run_trial(task, gold[task['id']], factory(), system_prompt=suite['system_prompt'],
                                   max_tokens=256, seed=0, temperature=0, context_tokens=10 ** 9,
                                   trial_timeout_s=600)
            counts[name] += scoring.score(task, gold[task['id']], trial)['passed']
    return counts


def _mean(values):
    values = [value for value in values if value is not None]
    return sum(values) / len(values) if values else None


def _total(values):
    return sum(values) if values and all(value is not None for value in values) else None


def _measurements(turns, synthetic):
    """Trial-level values of the request measurements: times and tokens add up over the turns."""
    out = dict.fromkeys((*MEASUREMENTS, 'first_call_s', 'peak_prompt_tokens'))
    out['token_count_source'] = 'not_measured' if synthetic else 'unavailable'
    if not turns:
        return out
    out['finish_reason'] = turns[-1]['finish_reason']
    out['reasoning_chars'] = sum(turn['reasoning_chars'] or 0 for turn in turns)
    if synthetic:
        return out
    before = 0.0
    for turn in turns:
        for key in ('first_visible_s', 'first_call_s'):
            if out[key] is None and turn[key] is not None:
                out[key] = before + turn[key]
        before += turn['elapsed_s']
    out['elapsed_s'] = before
    out['first_output_s'] = turns[0]['first_output_s']
    out['prompt_tokens'] = _total([turn['prompt_tokens'] for turn in turns])
    out['completion_tokens'] = _total([turn['completion_tokens'] for turn in turns])
    out['peak_prompt_tokens'] = max((t['prompt_tokens'] for t in turns if t['prompt_tokens'] is not None), default=None)
    if out['completion_tokens'] is not None and before:
        out['output_tokens_per_wall_second'] = out['completion_tokens'] / before
    out['backend_decode_tps'] = _mean(turn['backend_decode_tps'] for turn in turns)
    out['backend_prefill_tps'] = _mean(turn['backend_prefill_tps'] for turn in turns)
    out['backend_load_s'] = max((t['backend_load_s'] for t in turns if t['backend_load_s'] is not None), default=None)
    if all(turn['token_count_source'] == 'backend_usage' for turn in turns):
        out['token_count_source'] = 'backend_usage'
    return out


def _over_budget(turns, context_tokens, max_tokens):
    for turn in turns:
        prompt, completion = turn['prompt_tokens'], turn['completion_tokens']
        if completion is not None and completion > max_tokens:
            return 'OutputBudgetExceeded'
        if prompt is not None and prompt + (completion or 0) > context_tokens:
            return 'ContextBudgetExceeded'
    return None


def trial_row(task, gold_entry, trial, suite, *, synthetic, context_tokens, max_tokens, save_outputs):
    result = scoring.score(task, gold_entry, trial)
    turns = trial['turns']
    row = {'quality_pass': result['passed'], **{key: result[key] for key in SCORE_FIELDS},
           **_measurements(turns, synthetic),
           'scenario': task['scenario'], 'stress_factor': task.get('stress_factor', 'base'),
           'stress_level': task.get('stress_level'), 'turns': len(turns),
           'user_turns_sent': sum(turn['followup'] for turn in turns),
           'final_state_sha256': tools.state_hash(trial['state']),
           'prompt_sha256': digest({'system': suite['system_prompt'], 'user': task['message'],
                                    'tools': tools.definitions(task['tools'], task.get('variant'))}),
           'output_sha256': digest(trial['messages'][2:]),
           'turn_log': [{'calls': len(turn['calls']),
                         'errored': sum('error' in call['result'] for call in turn['calls']),
                         'elapsed_s': turn['elapsed_s'], 'prompt_tokens': turn['prompt_tokens'],
                         'completion_tokens': turn['completion_tokens']} for turn in turns]}
    if trial['transport']:
        row.update(status='error', error_type=trial['transport'])
    else:
        over = _over_budget(turns, context_tokens, max_tokens)
        if over:
            row.update(status='invalid', error_type=over, quality_pass=False)
    if save_outputs:
        row['output'] = json.dumps(trial['messages'], ensure_ascii=False)
    return row


def _metadata(job, case, suite, benchmark, planned, repeats):
    config = case.get('config', {})
    measurement = measurement_of(case)
    settings = {key: value for key, value in case.items() if key not in CASE_FIELDS}
    settings.update(scorer_version=scoring.SCORER_VERSION, history='reasoning_dropped', **limits(case))
    suite_hash = sha256_file(case['suite'])
    fingerprint = digest({'config': config, 'measurement': measurement, 'suite_sha256': suite_hash,
                          'gold_sha256': suite['gold']['sha256'], 'experiment_settings': settings})
    synthetic = case.get('synthetic', False)
    return {'experiment_id': job['experiment_id'], 'benchmark': benchmark, 'synthetic': synthetic,
            'identity': case['identity'], 'config': config, 'measurement': measurement,
            'experiment_settings': settings,
            'suite': {'id': suite['id'], 'license': suite['license']},
            'suite_sha256': suite_hash, 'gold_sha256': suite['gold']['sha256'],
            'measurement_sha256': fingerprint, 'distinct_tasks': len(planned),
            'measured_requests': len(planned) * repeats, 'planned_tasks': planned,
            'completed_measured_requests': 0, 'failed_requests': 0,
            'host': None if synthetic else host_snapshot(), 'telemetry': None,
            'provenance_kind': 'user-declared; model/server identity is not independently attested'}


def _write_row(handle, row):
    # ASCII only: a saved reply can hold U+2028, which a line-by-line reader would take for the end of a row.
    handle.write(json.dumps(row, allow_nan=False) + '\n')
    handle.flush()


def _finish(output, metadata, sampler, completed, failed):
    write_json(output / 'telemetry.json', sampler.samples if sampler else [])
    metadata.update(completed_measured_requests=completed, failed_requests=failed,
                    telemetry=sampler.summary() if sampler else None)
    write_json(output / 'metadata.json', metadata)


def run_suite(job, output, root, *, client=None):
    """The fixture or evaluate attempt. `client` talks to the server; without one, scripted replies are played."""
    case = job['parameters']
    suite, gold = workload.load(case['suite'])
    synthetic = case.get('synthetic', False)
    repeats, warmups = case.get('repeats', 3), case.get('warmups', 1)
    measurement, bounds = measurement_of(case), limits(case)
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    planned = planned_tasks(suite)
    metadata = _metadata(job, case, suite, suite['id'], planned, repeats)
    metadata['baselines'] = baselines(suite, gold)
    write_json(output / 'metadata.json', metadata)
    sampler = None if synthetic else Sampler(case['config'].get('backend_pid'))
    failed = completed = requests = 0
    reason = None
    with (sampler or nullcontext()), (output / 'requests.jsonl').open('w', encoding='utf-8') as handle:
        if not synthetic:
            verdicts, reason = conformance.preflight(client, seed=measurement['seed'],
                                                     temperature=measurement['temperature'],
                                                     max_tokens=measurement['max_output_tokens'])
            metadata.update(preflight=verdicts, lane_verdict=reason or 'qualified',
                            lane=lanes.record(case, lanes.server_report(case['config'])))
        for task, empty in zip(suite['tasks'], planned if reason is None else []):
            for index in range(warmups + repeats):
                warmup = index < warmups
                gold_entry = gold[task['id']]
                model = client if not synthetic else loop.ReplayClient(
                    gold_entry.get('fixture', {}).get('turns') or gold_entry['turns'])
                trial = loop.run_trial(task, gold_entry, model, system_prompt=suite['system_prompt'],
                                       max_tokens=measurement['max_output_tokens'], seed=measurement['seed'],
                                       temperature=measurement['temperature'], **bounds)
                row = {**empty, 'benchmark': suite['id'], 'synthetic': synthetic, 'warmup': warmup,
                       'repetition': index if warmup else index - warmups, 'status': 'ok',
                       'quality_check_applicable': True, 'suite_sha256': metadata['suite_sha256'],
                       'measurement_sha256': metadata['measurement_sha256']}
                row.update(trial_row(task, gold_entry, trial, suite, synthetic=synthetic,
                                     context_tokens=bounds['context_tokens'],
                                     max_tokens=measurement['max_output_tokens'],
                                     save_outputs=case.get('save_outputs', False)))
                requests += 1
                failed += row['status'] != 'ok'
                completed += not warmup
                _write_row(handle, row)
    _finish(output, metadata, sampler, completed, failed)
    result = {'status': 'failed' if failed or reason else 'succeeded', 'requests': requests,
              'failed_requests': failed, 'synthetic': synthetic}
    if reason:
        result['reason'] = reason
    return result


def run_conformance(job, output, root, *, client, fetch=None):
    """The protocol checks of one lane. A failing check is a finding, not a failed job."""
    case = job['parameters']
    suite, _ = workload.load(case['suite'])
    measurement = measurement_of(case)
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    planned = [{'task_id': check, 'category': 'conformance', 'scenario': name} for check, name in conformance.CHECKS]
    metadata = _metadata(job, case, suite, PROTOCOL_BENCHMARK, planned, 1)
    write_json(output / 'metadata.json', metadata)
    sampler = Sampler(case['config'].get('backend_pid'))
    with sampler:
        checks = conformance.run_checks(client, case['config'], seed=measurement['seed'],
                                        temperature=measurement['temperature'],
                                        max_tokens=measurement['max_output_tokens'], fetch=fetch)
    verdicts = {row['check']: row['verdict'] for row in checks}
    with (output / 'requests.jsonl').open('w', encoding='utf-8') as handle:
        for check in checks:
            _write_row(handle, {
                'task_id': check['check'], 'category': 'conformance', 'scenario': check['name'],
                'benchmark': PROTOCOL_BENCHMARK, 'synthetic': False, 'warmup': False, 'repetition': 0,
                'status': 'ok', 'quality_check_applicable': False, 'verdict': check['verdict'],
                'detail': check['detail'], 'elapsed_s': check['elapsed_s'],
                'measurement_sha256': metadata['measurement_sha256']})
    metadata.update(lane_verdict='qualified' if conformance.qualified(verdicts) else 'not_qualified',
                    lane=lanes.record(case, lanes.server_report(case['config'])))
    _finish(output, metadata, sampler, len(checks), 0)
    return {'status': 'succeeded', 'requests': len(checks), 'failed_requests': 0, 'synthetic': False}


def unserved(job, output, suite, placement):
    """The attempt of a job whose server never ran a trial: the planned tasks stay in the denominators."""
    case = job['parameters']
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    planned = planned_tasks(suite)
    metadata = _metadata(job, case, suite, suite['id'], planned, case.get('repeats', 3))
    (output / 'requests.jsonl').write_text('', encoding='utf-8')
    _finish(output, metadata, None, 0, 0)
    return {'status': 'failed', 'reason': placement['reason'], 'requests': 0, 'failed_requests': 0,
            'synthetic': False, 'placement': placement}
