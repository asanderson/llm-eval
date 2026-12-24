#!/usr/bin/env python3
"""Compare two tool-use jobs task by task, from the tool-use-summary.json of their reports or published bundles.

The jobs must have run the same suite and both must be complete. Each task counts once, by its first measured trial,
and its scenario is the source that the bootstrap of paired_quality.py resamples. The exact McNemar p-value uses the
tasks on which the two jobs differ. Declare the margin before reading the result."""
import argparse
import importlib.util
import json
import math
from pathlib import Path
import sys


def mcnemar(only_reference, only_candidate):
    """The exact two-sided McNemar p-value from the two discordant counts."""
    total = only_reference + only_candidate
    if not total:
        return 1.0
    tail = sum(math.comb(total, index) for index in range(min(only_reference, only_candidate) + 1)) / 2 ** total
    return min(1.0, 2 * tail)


def pick(path, job_id):
    """The named job of a summary, or its only one. Protocol jobs score no task and are never picked."""
    jobs = json.loads(Path(path).read_text(encoding='utf-8'))['jobs']
    found = [job for job in jobs if job.get('kind') != 'conformance' and job_id in (None, job['job_id'])]
    if len(found) != 1:
        raise ValueError(f'{path}: name one evaluate job of ' + ', '.join(job['job_id'] for job in jobs))
    if found[0].get('pass_rate') is None:
        raise ValueError(f"{found[0]['job_id']} is not complete: it has no pass rate")
    return found[0]


def study(reference, candidate, margin, minimum_sources):
    """The paired study that paired_quality.py reads: one item per task."""
    if not reference.get('suite_sha256') or reference['suite_sha256'] != candidate.get('suite_sha256'):
        raise ValueError('The jobs ran different suites, so their tasks cannot be paired')
    first = {outcome['task_id']: outcome for outcome in reference['task_outcomes']}
    second = {outcome['task_id']: outcome for outcome in candidate['task_outcomes']}
    if set(first) != set(second):
        raise ValueError('The jobs hold different tasks')
    return {'direction': 'higher', 'max_quality_loss': margin, 'minimum_sources': minimum_sources,
            'items': [{'id': task, 'source': first[task]['scenario'], 'reference': int(first[task]['first_passed']),
                       'candidate': int(second[task]['first_passed']), 'denominator': 1} for task in sorted(first)]}


def _paired_quality():
    spec = importlib.util.spec_from_file_location('paired_quality', Path(__file__).with_name('paired_quality.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('reference', type=Path, help='tool-use-summary.json that holds the reference job')
    parser.add_argument('candidate', type=Path, help='tool-use-summary.json that holds the candidate job')
    parser.add_argument('--reference-job', metavar='JOB_ID')
    parser.add_argument('--candidate-job', metavar='JOB_ID')
    parser.add_argument('--max-quality-loss', type=float, required=True,
                        help='The margin, as a share of tasks, declared before scoring')
    parser.add_argument('--minimum-sources', type=int, default=10)
    parser.add_argument('--study', type=Path, help='Also write the study file for scripts/paired_quality.py')
    args = parser.parse_args(argv)
    try:
        reference, candidate = pick(args.reference, args.reference_job), pick(args.candidate, args.candidate_job)
        pairs = study(reference, candidate, args.max_quality_loss, args.minimum_sources)
        comparison = _paired_quality().compare(pairs)
        if args.study:
            args.study.write_text(json.dumps(pairs, indent=2) + '\n', encoding='utf-8', newline='\n')
    except (KeyError, OSError, TypeError, ValueError) as exc:
        print(f'Cannot compare: {exc}', file=sys.stderr)
        return 2
    lost = sum(item['reference'] > item['candidate'] for item in pairs['items'])
    gained = sum(item['candidate'] > item['reference'] for item in pairs['items'])
    named = {side: {key: job.get(key) for key in ('job_id', 'harness', 'model')}
             for side, job in (('reference', reference), ('candidate', candidate))}
    print(json.dumps({**named, 'suite_sha256': reference['suite_sha256'], 'tasks': len(pairs['items']),
                      'only_reference_passed': lost, 'only_candidate_passed': gained,
                      'mcnemar_exact_p': mcnemar(lost, gained), 'comparison': comparison}, indent=2))
    return 0


if __name__ == '__main__':
    sys.exit(main())
