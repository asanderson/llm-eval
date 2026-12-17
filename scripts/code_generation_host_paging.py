#!/usr/bin/env python3
"""Show what the memory counters of the Windows host read during each code-generation job beyond VRAM.

On native Windows and under WSL2 a job cannot rule paging out by itself, so the verdict of an xlarge run rests on the
`paging` value that an operator attests in the inventory before the campaign is planned. This script sets the log of a
host logger (a CSV with a `utc` column and counters of the Windows host, sampled every few seconds) beside finished
campaign directories. For the latest attempt of every generate job it prints what the host showed between the start and
the end of the attempt, and what the attestation of that job had said. It changes nothing and decides nothing: the
operator confirms the attestation with these figures, or runs the job again with the value they bear out.

The rule it applies is a working rule, stated with every report. `none`: the samples cover the attempt without a long
gap, the available memory never fell below a floor, and the page file did not grow. `paging`: the page file grew, or
the run read more from the drive than the weights hold, which one reading of a file cannot do. Anything else is
`unclear`. Exit status 1 means that at least one attestation of `none` or `observed` is not borne out."""
import argparse
import csv
import datetime
import json
from pathlib import Path
import re
import sys

KIB_PER_GIB = 2 ** 20
COLUMNS = ('visible_total_kib', 'free_physical_kib', 'pages_input_per_s', 'pages_output_per_s', 'pagefile_used_mb')


def moment(text):
    """A UTC time from the journal (`2026-12-20T10:15:00.123456+00:00`) or from the logger (`...00.1234567Z`), or None."""
    match = re.fullmatch(r'(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)(?:[.,](\d+))?(Z|[+-]\d\d:\d\d)', text.strip()) if isinstance(text, str) else None
    if not match:
        return None
    zone = '+00:00' if match[3] == 'Z' else match[3]
    return datetime.datetime.fromisoformat(f'{match[1]}.{(match[2] or "0")[:6]:0<6}{zone}').astimezone(datetime.timezone.utc)


def read_log(paths):
    """The samples of the logger's files in the order of time. A field that is empty or no number is None, never zero."""
    samples = []
    for path in paths:
        with Path(path).open(encoding='utf-8-sig', newline='') as handle:
            for row in csv.DictReader(handle):
                when = moment(row.get('utc'))
                if when is None:
                    continue
                sample = {'utc': when}
                for column in COLUMNS:
                    try:
                        sample[column] = float(row[column])
                    except (KeyError, TypeError, ValueError):
                        sample[column] = None
                samples.append(sample)
    return sorted(samples, key=lambda sample: sample['utc'])


def _object(path):
    try:
        data = json.loads(Path(path).read_text(encoding='utf-8'))
    except (OSError, ValueError):
        return None
    return data if isinstance(data, dict) else None


def attempts(directory):
    """The latest attempt of every generate job of this experiment in a campaign directory, with its window and its
    placement record. A probe is listed too, marked by its case: its attestation is read like any other."""
    state = _object(directory / 'campaign.json')
    if state is None or not isinstance(state.get('jobs'), dict):
        raise ValueError(f'{directory} holds no campaign.json with jobs: name a directory that `llm-eval run` printed')
    found = []
    for job_id, record in sorted(state['jobs'].items()):
        tries = record.get('attempts') if isinstance(record, dict) else None
        if not tries or not isinstance(tries[-1], dict) or not isinstance(tries[-1].get('output'), str):
            continue
        last = tries[-1]
        folder = directory.joinpath(*re.split(r'[\\/]+', last['output']))
        job = _object(folder / 'job.json') or {}
        if job.get('experiment_id') != 'code-generation' or job.get('mode') != 'generate':
            continue
        placement = (_object(folder / 'result.json') or {}).get('placement')
        identity = (job.get('parameters') or {}).get('identity') if isinstance(job.get('parameters'), dict) else None
        found.append({'campaign': directory.name, 'job_id': job_id, 'case_id': job.get('case_id'), 'status': last.get('status'),
                      'identity': identity if isinstance(identity, dict) else {},
                      'started': moment(last.get('started_utc')), 'finished': moment(last.get('finished_utc')),
                      'placement': placement if isinstance(placement, dict) else {}})
    return found


def observe(attempt, samples, available_gib, pagefile_mb, gap_s):
    """The figures of one attempt and what they show: `none`, `paging`, `unclear` or `no evidence`."""
    placement, start, end = attempt['placement'], attempt['started'], attempt['finished']
    inside = [sample for sample in samples if start and end and start <= sample['utc'] <= end]

    def values(column):
        return [sample[column] for sample in inside if sample[column] is not None]
    times = [start, *(sample['utc'] for sample in inside), end] if inside else []
    longest = max((later - earlier).total_seconds() for earlier, later in zip(times, times[1:])) if inside else None
    free, total, pagefile = values('free_physical_kib'), values('visible_total_kib'), values('pagefile_used_mb')
    growth = max(pagefile) - pagefile[0] if pagefile else None
    read, weights = placement.get('disk_read_run_gib'), placement.get('weight_gib')
    reread = isinstance(read, (int, float)) and isinstance(weights, (int, float)) and read > weights
    figures = {'samples': len(inside), 'longest_gap_s': longest,
               'available_gib_min': min(free) / KIB_PER_GIB if free else None,
               'host_used_gib_peak': (max(total) - min(free)) / KIB_PER_GIB if free and total else None,
               'pagefile_mb_first': pagefile[0] if pagefile else None, 'pagefile_mb_max': max(pagefile) if pagefile else None,
               'pagefile_growth_mb': growth,
               'pages_output_per_s_max': max(values('pages_output_per_s'), default=None),
               'pages_input_per_s_max': max(values('pages_input_per_s'), default=None),
               'disk_read_load_gib': placement.get('disk_read_load_gib'), 'disk_read_run_gib': read, 'weight_gib': weights}
    if (growth is not None and growth > pagefile_mb) or reread:
        shown = 'paging'
    elif not inside or longest > gap_s:
        shown = 'no evidence'
    elif free and min(free) / KIB_PER_GIB >= available_gib and growth is not None:
        shown = 'none'
    else:
        shown = 'unclear'
    attested = placement.get('host_paging') if placement.get('host_paging_basis') == 'operator_attestation' else None
    borne_out = None if attested is None else (attested == 'none' and shown == 'none') or (attested == 'observed' and shown == 'paging')
    return {'campaign': attempt['campaign'], 'job_id': attempt['job_id'], 'case_id': attempt['case_id'], 'status': attempt['status'],
            'harness': attempt['identity'].get('harness'), 'model': attempt['identity'].get('model'),
            'tier': placement.get('tier'), 'verdict': placement.get('verdict'), 'attested': attested,
            'sampled_swap_activity': placement.get('sampled_swap_activity'), 'host_showed': shown, 'attestation_borne_out': borne_out,
            'started_utc': start.isoformat() if start else None, 'finished_utc': end.isoformat() if end else None, **figures}


def cell(value, digits=1):
    return 'n/a' if value is None else f'{value:.{digits}f}' if isinstance(value, float) else str(value)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--log', type=Path, nargs='+', required=True, metavar='CSV', help='The windows-host-memory.csv files of the host logger')
    parser.add_argument('--campaigns', type=Path, nargs='+', required=True, metavar='CAMPAIGN_DIR', help='Finished campaign directories')
    parser.add_argument('--json', type=Path, metavar='FILE', help='Also write every figure to this file')
    parser.add_argument('--available-gib', type=float, default=2.0, help='`none` needs at least this much available memory in every sample (default 2.0)')
    parser.add_argument('--pagefile-mb', type=float, default=256.0, help='The page file grew when its use rose by more than this (default 256)')
    parser.add_argument('--gap-s', type=float, default=30.0, help='Samples further apart than this do not cover an attempt (default 30)')
    args = parser.parse_args(argv)
    try:
        samples = read_log(args.log)
        found = [attempt for directory in args.campaigns for attempt in attempts(directory.resolve())]
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    rows = [observe(attempt, samples, args.available_gib, args.pagefile_mb, args.gap_s) for attempt in found]
    print(f'Rule: none = samples no more than {args.gap_s:g} s apart, at least {args.available_gib:g} GiB available throughout, and the page file '
          f'grew by no more than {args.pagefile_mb:g} MB; paging = the page file grew by more, or the run read more from the drive than the weights hold.')
    print('campaign | case | verdict | attested | host showed | borne out | available GiB min | host used GiB peak | page file MB first -> max | '
          'pages out/s max | pages in/s max | read in run GiB | weights GiB | samples | longest gap s')
    for row in rows:
        print(' | '.join((row['campaign'].rsplit('-', 1)[-1], str(row['case_id']), cell(row['verdict']), cell(row['attested']), row['host_showed'],
                          {True: 'yes', False: 'NO', None: 'nothing attested'}[row['attestation_borne_out']],
                          cell(row['available_gib_min']), cell(row['host_used_gib_peak']),
                          f"{cell(row['pagefile_mb_first'], 0)} -> {cell(row['pagefile_mb_max'], 0)}", cell(row['pages_output_per_s_max'], 0),
                          cell(row['pages_input_per_s_max'], 0), cell(row['disk_read_run_gib'], 2), cell(row['weight_gib'], 2),
                          str(row['samples']), cell(row['longest_gap_s'], 0))))
    if args.json:
        args.json.write_text(json.dumps({'rule': {'available_gib': args.available_gib, 'pagefile_mb': args.pagefile_mb, 'gap_s': args.gap_s},
                                         'jobs': rows}, indent=2) + '\n', encoding='utf-8', newline='\n')
    failed = [row for row in rows if row['attestation_borne_out'] is False]
    print(f'{len(rows)} jobs; {len(failed)} with an attestation that the counters do not bear out')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
