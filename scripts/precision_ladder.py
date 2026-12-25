#!/usr/bin/env python3
"""Compare the rungs of each precision ladder with its reference rung, task by task, from published or reported bundles.

A job belongs to a rung when it loaded one of the files of catalog/precision-ladders.json, by SHA-256. Two jobs stand in
one comparison only when everything but the file was the same: experiment and mode, hardware configuration and system,
server and its exact version, chat template, context, request options, the measurement settings and the suite. The newest
job of a rung counts. Each task counts once, by its first measured request, and an invalid output is a failed task. The
bootstrap of paired_quality.py resamples the sources of the tasks, against the margin that the ladder declared before
any rung ran. Time and file size are shown beside the verdict and are no part of it.
"""
import argparse
import importlib.util
import json
from pathlib import Path
import statistics
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))      # a checkout runs it without an installed package

from llm_eval import ladders
from llm_eval.common import digest
from llm_eval.reporting import evidence

FIXED_CONFIG = ('platform', 'protocol', 'backend_version', 'template_sha256', 'context_tokens', 'request_options',
                'speculative_decoding', 'max_output_tokens')
NOT_SETTINGS = ('identity', 'config', 'suite', 'save_outputs')      # the model, its file and local paths
SOURCES = ('document_sha256', 'source_sha256', 'text_sha256')
HEADER = ('Rung', 'File GB', 'Passed', 'Difference from {reference}', '95% interval', 'Verdict', 'Only {reference} passed',
          'Only the rung passed', 'Median s', 'Job')


def _paired_quality():
    spec = importlib.util.spec_from_file_location('paired_quality', Path(__file__).with_name('paired_quality.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _first_requests(requests):
    """The first measured request of each task."""
    first = {}
    for row in requests:
        task = row.get('task_id')
        if task is not None and (task not in first or row.get('repetition', 0) < first[task].get('repetition', 0)):
            first[task] = row
    return first


def _jobs(results, rungs):
    """Every measured job under `results` that loaded a file of a declared ladder."""
    for manifest_path in sorted(Path(results).glob('*/*/manifest.json')):
        bundle = manifest_path.parent
        resolved_path = bundle / 'resolved-config.json'
        if not resolved_path.is_file():
            continue
        manifest = json.loads(manifest_path.read_text(encoding='utf-8'))
        raw = None
        for job in json.loads(resolved_path.read_text(encoding='utf-8')).get('jobs', []):
            parameters = job.get('parameters') or {}
            config = parameters.get('config') if isinstance(parameters.get('config'), dict) else {}
            rung = rungs.get(config.get('model_sha256')) if isinstance(config.get('model_sha256'), str) else None
            if rung is None or parameters.get('synthetic') or manifest.get('synthetic'):
                continue
            raw = evidence.read_bundle(bundle) if raw is None else raw
            requests = raw[job['job_id']].requests
            if not requests or any(row.get('synthetic') for row in requests):
                continue
            fixed = {'experiment': job.get('experiment_id', manifest.get('experiment_id')), 'mode': job.get('mode'),
                     'hardware': job.get('hardware_config_id'), 'os': (job.get('hardware') or {}).get('os_id'),
                     'config': {key: config.get(key) for key in FIXED_CONFIG},
                     'parameters': {key: value for key, value in parameters.items() if key not in NOT_SETTINGS},
                     'suites': sorted({str(row.get('suite_sha256')) for row in requests})}
            seconds = [row['elapsed_s'] for row in requests if row.get('status') == 'ok' and evidence.number(row.get('elapsed_s'))]
            yield {'ladder': rung['id'], 'precision': rung['precision'], 'reference': rung['reference'], 'fixed': fixed,
                   'settings': digest(fixed), 'job_id': job['job_id'], 'created': str(manifest.get('created_utc')),
                   'report': f'{bundle.parent.name}/{bundle.name}', 'first': _first_requests(requests),
                   'median_s': statistics.median(seconds) if seconds else None}


def _passed(row):
    return row.get('status') == 'ok' and row.get('quality_pass') is True


def _failed_request(job):
    return any(row.get('status') not in ('ok', 'invalid') for row in job['first'].values())


def _row(job, ladder, reference=None, paired=None):
    """One table row. Without `reference` the job is the reference rung itself."""
    files = next(rung['files'] for rung in ladder['rungs'] if rung['precision'] == job['precision'])
    row = {'precision': job['precision'], 'job_id': job['job_id'], 'report': job['report'], 'created': job['created'],
           'file_bytes': sum(item['bytes'] for item in files), 'tasks': len(job['first']),
           'passed': sum(map(_passed, job['first'].values())), 'median_s': job['median_s'],
           'difference': None, 'interval95': None, 'verdict': None, 'only_reference_passed': None, 'only_rung_passed': None}
    if reference is None:
        return row
    if _failed_request(reference):
        return {**row, 'verdict': 'no verdict: a request of the reference failed'}
    if _failed_request(job):
        return {**row, 'verdict': 'no verdict: a request failed'}
    if set(job['first']) != set(reference['first']):
        return {**row, 'verdict': 'no verdict: the tasks differ'}
    items = []
    for task in sorted(reference['first']):
        theirs = reference['first'][task]
        source = next((str(theirs[key]) for key in SOURCES if theirs.get(key)), task)
        items.append({'id': task, 'source': source, 'reference': int(_passed(theirs)),
                      'candidate': int(_passed(job['first'][task])), 'denominator': 1})
    result = paired.compare({'direction': 'higher', 'max_quality_loss': ladder['max_quality_loss'],
                             'minimum_sources': ladder['minimum_sources'], 'items': items})
    return {**row, 'difference': result['candidate_minus_reference'], 'interval95': result['interval95'],
            'verdict': result['quality_margin'], 'sources': result['sources'],
            'only_reference_passed': sum(item['reference'] > item['candidate'] for item in items),
            'only_rung_passed': sum(item['candidate'] > item['reference'] for item in items)}


def compare_ladders(root, results=None):
    """{'groups': one comparison per ladder and settings, 'unpaired': rungs without a reference at their settings}."""
    root = Path(root)
    declared = {ladder['id']: ladder for ladder in ladders.load(root)}
    newest = {}
    for job in _jobs(results or root / 'docs/results', ladders.rungs(declared.values())):
        key = job['ladder'], job['settings'], job['precision']
        if key not in newest or (job['created'], job['job_id']) > (newest[key]['created'], newest[key]['job_id']):
            newest[key] = job
    paired, groups, unpaired = _paired_quality(), [], []
    for ladder_id, settings in sorted({key[:2] for key in newest}):
        ladder = declared[ladder_id]
        jobs = [newest[ladder_id, settings, rung['precision']] for rung in ladder['rungs']
                if (ladder_id, settings, rung['precision']) in newest]
        reference = next((job for job in jobs if job['reference']), None)
        if reference is None:
            unpaired += [{key: job[key] for key in ('ladder', 'precision', 'job_id', 'report')} for job in jobs]
            continue
        if len(jobs) == 1:
            continue      # a reference alone is an ordinary run of that file and misses nothing
        fixed = reference['fixed']
        rows = [_row(job, ladder) if job is reference else _row(job, ladder, reference, paired) for job in jobs]
        sources = {next((str(row[key]) for key in SOURCES if row.get(key)), task) for task, row in reference['first'].items()}
        groups.append({'ladder': ladder_id, 'reference': ladder['reference'], 'experiment': fixed['experiment'],
                       'mode': fixed['mode'], 'harness': fixed['config']['platform'], 'hardware': fixed['hardware'],
                       'os': fixed['os'], 'suites': fixed['suites'], 'context_tokens': fixed['config']['context_tokens'],
                       'max_output_tokens': fixed['parameters'].get('max_output_tokens', fixed['config']['max_output_tokens']),
                       'tasks': len(reference['first']), 'sources': len(sources),
                       'max_quality_loss': ladder['max_quality_loss'], 'minimum_sources': ladder['minimum_sources'],
                       'rungs': rows})
    return {'groups': groups, 'unpaired': sorted(unpaired, key=lambda item: (item['ladder'], item['job_id']))}


def _number(value, pattern):
    return '–' if value is None else format(value, pattern)


def render(result):
    if not result['groups'] and not result['unpaired']:
        return 'No published job loaded a file of a declared ladder.\n'
    lines = ['# Precision ladders', '',
             'Each rung is compared with the reference rung of its ladder on the same tasks, by the first measured request '
             'of each task. An invalid output is a failed task. The difference is the share of tasks the rung passed minus '
             'the share the reference passed; its interval resamples the sources of the tasks. The verdict is `met` when '
             'the interval excludes a loss beyond the margin that the ladder declared before any rung ran. '
             'Time and file size are not part of the verdict.']
    for group in result['groups']:
        reference = group['reference']
        lines += ['', '## ' + ' · '.join(str(group[key]) for key in ('ladder', 'experiment', 'mode', 'harness', 'hardware', 'os')), '',
                  f"Reference {reference} · {group['tasks']} tasks from {group['sources']} sources · margin "
                  f"{group['max_quality_loss']} of the tasks, declared in `{ladders.FILE}` · at least {group['minimum_sources']} "
                  f"sources for an interval · {group['context_tokens']} context tokens · {group['max_output_tokens']} output cap · "
                  f"suite {', '.join(name[:12] for name in group['suites'])}", '',
                  '| ' + ' | '.join(title.format(reference=reference) for title in HEADER) + ' |',
                  '|---|---:|---:|---:|---:|---|---:|---:|---:|---|']
        for row in group['rungs']:
            compared = row['precision'] != reference
            interval = row['interval95']
            cells = [row['precision'] + ('' if compared else ' (reference)'), f"{row['file_bytes'] / 1e9:.2f}",
                     f"{row['passed']}/{row['tasks']}", _number(row['difference'], '+.3f'),
                     '–' if interval is None else f'{interval[0]:+.3f} to {interval[1]:+.3f}', row['verdict'] or '–',
                     _number(row['only_reference_passed'], 'd'), _number(row['only_rung_passed'], 'd'),
                     _number(row['median_s'], '.3g'), row['job_id']]
            lines.append('| ' + ' | '.join(cells) + ' |')
    if result['unpaired']:
        lines += ['', '## Rungs without a reference at the same settings', '',
                  'These jobs loaded a rung, and no job loaded the reference rung with the same settings.', '']
        lines += [f"- {item['ladder']} {item['precision']}: job {item['job_id']} in `{item['report']}`" for item in result['unpaired']]
    return '\n'.join(lines) + '\n'


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1], help='The checkout that holds the catalog')
    parser.add_argument('--results', type=Path, help='A directory of bundles, EXPERIMENT/PUBLICATION; by default docs/results of the checkout')
    parser.add_argument('--json', action='store_true', help='Print the comparisons as JSON')
    args = parser.parse_args(argv)
    try:
        result = compare_ladders(args.root, args.results)
    except (KeyError, OSError, TypeError, ValueError) as exc:
        print(f'Cannot compare: {exc}', file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2) if args.json else render(result), end='\n' if args.json else '')
    return 0


if __name__ == '__main__':
    sys.exit(main())
