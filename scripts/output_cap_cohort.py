#!/usr/bin/env python3
"""Pair published runs that differ in the output cap and show where the requests cut at the lowest cap ended at a higher one.

Two jobs stand in one group when they agree in experiment and mode, hardware configuration and system, server, published
model ID, lane (JSON or plain output), suite hashes, context and repetition schedule, and in the settings of their resolved
configuration: the model file, the chat template, the request options, speculative decoding and every parameter of the
job but the model label, local paths and the cap (seed, temperature, sampling, repeats and warmups among them). They
differ in the output cap. The newest job at each cap counts. The server version is not held equal, so that a later run at
a higher cap can be set beside an earlier one: each run shows its version, and a group whose runs differ in it says so.
A request is matched between two caps by its benchmark, category, task and repetition. The classes of a request are those of llm_eval.outcomes: `cap_exhausted` is an invalid reply with finish reason
`length`. With --worklist the script lists instead the configurations whose job at their highest published cap still has
requests cut at the cap: what a rerun at a higher cap would have to cover. The script reads the archive and writes nothing.
"""
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))      # a checkout runs it without an installed package

from llm_eval import outcomes
from llm_eval.common import digest
from llm_eval.reporting import evidence
from llm_eval.reporting.index import _cell, collect

SAME = ('experiment', 'mode', 'hardware', 'os', 'harness', 'model', 'lane', 'context')      # and the suites and the schedule
# From the resolved configuration of the job: what must agree besides. The server version is shown, not held equal.
FIXED_CONFIG = ('platform', 'protocol', 'model_sha256', 'template_sha256', 'request_options', 'speculative_decoding')
NOT_SETTINGS = ('identity', 'config', 'suite', 'save_outputs', 'max_output_tokens')      # the label, local paths and the cap
TITLES = {'correct': 'Correct', 'wrong': 'Wrong', 'cap_exhausted': 'Cut at cap', 'invalid_output_contract': 'Invalid',
          'error': 'Error', 'unscored': 'Unscored'}
LANES = {'json': 'JSON lane', 'plain': 'plain lane', None: 'no lane recorded'}


def _age(record):
    return record['created'], record['report'], record['job_id']


def _bundle(record):
    return record['report'].rsplit('/', 1)[0]


def _fixed(root, record, read):
    """The settings of a job's resolved configuration that two jobs of one group share."""
    path = Path(root) / 'docs/results' / _bundle(record) / 'resolved-config.json'
    if path not in read:
        jobs = json.loads(path.read_text(encoding='utf-8')).get('jobs', [])
        read[path] = {job.get('job_id'): job.get('parameters') or {} for job in jobs}
    parameters = read[path].get(record['job_id']) or {}
    config = parameters.get('config') if isinstance(parameters.get('config'), dict) else {}
    return {'config': {key: config.get(key) for key in FIXED_CONFIG},
            'parameters': {key: value for key, value in parameters.items() if key not in NOT_SETTINGS}}


def configurations(root, experiment=None):
    """{settings digest: {output cap: its newest job}} over the measured jobs under `root` that published request rows with
    a complete schedule."""
    found, read = {}, {}
    for r in collect(Path(root)):
        seen = r['observation']
        if (r['synthetic'] or r['class'] not in (None, 'measured') or (experiment and r['experiment'] != experiment)
                or type(r['output_cap']) is not int or not r['outcomes'] or not seen['schedule'] or not seen['suites']):
            continue
        caps = found.setdefault(digest([[r[name] for name in SAME], seen['suites'], seen['schedule'], _fixed(root, r, read)]), {})
        if r['output_cap'] not in caps or _age(r) > _age(caps[r['output_cap']]):
            caps[r['output_cap']] = r
    return found


def _settings(record):
    return {name: record[name] for name in SAME}


def _order(row):
    return [str(row[name]) for name in SAME]


def _requests(root, record, read):
    """The measured request rows of a job's latest attempt, by benchmark, category, task and repetition."""
    bundle = Path(root) / 'docs/results' / _bundle(record)
    if bundle not in read:
        read[bundle] = evidence.read_bundle(bundle)
    return {(row.get('benchmark'), row.get('category'), row.get('task_id'), row.get('repetition')): row
            for row in read[bundle][record['job_id']].requests}


def compare(root, experiment=None):
    """One group per configuration that is published at two output caps or more. `runs` holds the requests of each cap by
    class; `movement` holds, for each cap above the lowest, the classes there of the requests cut at the lowest cap."""
    groups, read = [], {}
    for caps in configurations(root, experiment).values():
        if len(caps) < 2:
            continue
        runs = [caps[cap] for cap in sorted(caps)]
        cut = [key for key, row in _requests(root, runs[0], read).items() if outcomes.outcome(row) == 'cap_exhausted']
        movement = []
        for run in runs[1:]:
            later = _requests(root, run, read)
            movement.append({'output_cap': run['output_cap'], **outcomes.counts(later[key] for key in cut)})
        groups.append({**_settings(runs[0]),
                       'suites': sorted({sha for hashes in runs[0]['observation']['suites'].values() for sha in hashes}),
                       'caps': [run['output_cap'] for run in runs],
                       'runs': [{'output_cap': run['output_cap'], 'job_id': run['job_id'], 'report': _bundle(run),
                                 'created': run['created'], 'status': run['status'], 'backend_version': run['backend_version'],
                                 'requests': dict(run['outcomes'])} for run in runs],
                       'same_server_version': len({run['backend_version'] for run in runs}) == 1,
                       'cut_at_lowest_cap': len(cut), 'movement': movement})
    return sorted(groups, key=_order)


def worklist(root, experiment=None):
    """The configurations whose newest job at their highest published cap has requests cut at the cap."""
    rows = []
    for caps in configurations(root, experiment).values():
        top = caps[max(caps)]
        if top['outcomes'].get('cap_exhausted'):
            rows.append({**_settings(top), 'output_cap': top['output_cap'], 'cut_at_cap': top['outcomes']['cap_exhausted'],
                         'requests': sum(top['outcomes'].values()), 'job_id': top['job_id'], 'report': _bundle(top)})
    return sorted(rows, key=_order)


def _row(cells):
    return '| ' + ' | '.join(_cell(cell) for cell in cells) + ' |'


def _title(group):
    return ' · '.join(_cell(group[name]) for name in ('experiment', 'mode', 'harness', 'model', 'hardware', 'os'))


def render(groups):
    if not groups:
        return 'No published configuration ran at two output caps.\n'
    lines = ['# Output cap cohorts', '',
             'Each group holds the newest published job at each output cap of one configuration: the same experiment, mode, '
             'hardware, system, server, model ID, lane, suite, context and repetition schedule, and the same model file, chat '
             'template, request options and job parameters but the cap. The server version is shown for each run and is not '
             'held equal. Counts are measured requests of the latest attempt. Cut at cap is an invalid reply with finish '
             'reason `length`. Invalid is a complete reply in the wrong format. The second table of a group follows the '
             'requests cut at the lowest cap to each higher cap, matched by task and repetition.']
    for group in groups:
        lines += ['', '## ' + _title(group), '',
                  f"{LANES.get(group['lane'], _cell(group['lane']))} · {_cell(group['context'])} context tokens · "
                  f"suite {', '.join(sha[:12] for sha in group['suites'])} · output caps {', '.join(map(str, group['caps']))}", '',
                  _row(['Output cap', 'Requests', *TITLES.values(), 'Job status', 'Server version', 'Job', 'Report']),
                  '|---:|---:|' + '---:|' * len(TITLES) + '---|---|---|---|']
        for run in group['runs']:
            lines.append(_row([run['output_cap'], sum(run['requests'].values()), *(run['requests'][name] for name in TITLES),
                               run['status'], run['backend_version'], run['job_id'], 'docs/results/' + run['report']]))
        if not group['same_server_version']:
            lines += ['', 'The runs of this group differ in the server version: a difference between the caps can come from it too.']
        lines += ['', f"Of the {group['cut_at_lowest_cap']} requests cut at output cap {group['caps'][0]}:", '',
                  _row(['At output cap', *('Still cut at cap' if name == 'cap_exhausted' else title for name, title in TITLES.items())]),
                  '|---:|' + '---:|' * len(TITLES)]
        lines += [_row([moved['output_cap'], *(moved[name] for name in TITLES)]) for moved in group['movement']]
    return '\n'.join(lines) + '\n'


def render_worklist(rows):
    if not rows:
        return 'No published configuration has requests cut at its highest output cap.\n'
    lines = ['# Output caps to raise', '',
             'Each row is one configuration whose newest job at its highest published output cap has requests cut at the '
             'cap (invalid replies with finish reason `length`). No job of the same configuration is published at a higher '
             'cap. Whether a higher cap gives valid or correct answers is not known until it is run.', '',
             _row(['Experiment', 'Mode', 'Hardware', 'System', 'Server', 'Model', 'Lane', 'Context', 'Output cap',
                   'Cut at cap / requests', 'Job', 'Report']),
             '|---|---|---|---|---|---|---|---:|---:|---:|---|---|']
    for row in rows:
        lines.append(_row([*(row[name] for name in SAME), row['output_cap'], f"{row['cut_at_cap']} / {row['requests']}",
                           row['job_id'], 'docs/results/' + row['report']]))
    return '\n'.join(lines) + '\n'


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--root', '--project-root', dest='root', type=Path, default=Path(__file__).resolve().parents[1],
                        help='The checkout that holds docs/results')
    parser.add_argument('--experiment', help='Only the jobs of this experiment, for example categorization')
    parser.add_argument('--worklist', action='store_true',
                        help='List the configurations with requests cut at their highest published cap instead')
    parser.add_argument('--json', action='store_true', help='Print the result as JSON')
    args = parser.parse_args(argv)
    try:
        result = worklist(args.root, args.experiment) if args.worklist else compare(args.root, args.experiment)
    except (KeyError, OSError, TypeError, ValueError) as exc:
        print(f'Cannot compare: {exc}', file=sys.stderr)
        return 2
    text = render_worklist(result) if args.worklist else render(result)
    print(json.dumps(result, indent=2) if args.json else text, end='\n' if args.json else '')
    return 0


if __name__ == '__main__':
    sys.exit(main())
