"""Build the top-five guide from published measurements, independently of index-results."""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
from itertools import product
from pathlib import Path
from statistics import mean
from urllib.parse import quote

from llm_eval import outcomes, proxy_calibration, suites
from llm_eval.common import digest
from .evidence import number
from .index import PLATFORMS, _cell, collect, slug
from .recommend import EXPERIMENTS

PAGE = Path('docs/RANKINGS.md')
# The size of the top five: the rows a table prints, and the eligible pairs a held-out or public suite needs before its
# version takes the table of a workload.
TOP = 5
# The agreed share of issue 358. A table whose best-quality tie holds more than this share of its eligible pairs is
# labelled as tied on quality and ordered by speed.
TIE_SHARE = 0.20
# A version whose suites all have a card of one of these roles comes before the other versions of its workload once it
# has TOP eligible pairs.
PREFERRED_ROLES = ('held-out', 'public')
# The workloads of these aggregates are modes of one suite: their combined table needs one suite for all of them, and a
# held-out or public suite takes their tables for all modes at once or stands behind the other suites in all of them.
ONE_SUITE = ('categorization',)
# Display columns in comparison order. Lower is better only for errors and time.
METRICS = {
    'categorization': ('Macro-F1', 'Exact accuracy'),
    'code-generation': ('Hidden tests passed', 'Static checks'),
    'decision-models': ('Decision accuracy', None),
    'embedding-models': ('nDCG@10', 'Recall@10'),
    'entity-recognition': ('Micro-F1', 'Exact texts'),
    'financial-analysis': ('Accuracy', None),
    'hardware-fit': ('Checks passed', None),
    'legal-models': ('All checks passed', 'Critical errors ↓'),
    'model-offloading': ('Checks passed', None),
    'summarization': ('Proxy passes', 'Key fact recall'),
    'tool-use': ('First-trial pass rate', 'Every repetition'),
    'transcription': ('Word error rate ↓', None),
    'visual-analysis': ('Exact accuracy', 'Field accuracy'),
}
# An exploratory workload can earn its own table without changing a published mix.
AGGREGATES = {
    'categorization': ('multi-label', 'single-label'),
    'embedding-models': ('embedding-original-v1', 'legal-summarization-test', 'scifact-test'),
}
# Each workload gets a table of its own, and no average: a tier of code generation or tool use, a test suite of the others.
SEPARATE = ('code-generation', 'entity-recognition', 'financial-analysis', 'tool-use')
# JSON output is the default lane of these experiments: a model file on a server that has a run which asked the server
# for JSON output is ranked by that run, and its plain-output runs are diagnostic.
JSON_DEFAULT = ('categorization', 'summarization', 'visual-analysis', 'entity-recognition', 'financial-analysis')
# These experiments rank the counts of the generic summary, each in one mode. The others rank a task-score row.
SUMMARY_MODES = {'decision-models': 'decision', 'hardware-fit': 'measured', 'model-offloading': 'category-smoke'}
# Why a pair has no row, in the order of the Not ranked line.
NOT_RANKED = (('cap', 'cut at the output cap'), ('invalid', 'invalid output'), ('cap_and_invalid', 'cut at the cap and invalid output'),
              ('errors', 'with request errors'), ('not_every_workload', 'not run on every workload'), ('other', 'other'))
LABELS = {'multi-label': 'Multi', 'single-label': 'Single', 'embedding-original-v1': 'Original',
          'legal-summarization-test': 'Legal', 'scifact-test': 'SciFact'}
NOTES = {
    'decision-models': 'These short tests score router choices. They do not measure the final answer.',
    'entity-recognition': 'Each test suite has a table of its own. A mention counts by its text and type, not by its position in the text.',
    'financial-analysis': 'Each test suite has a table of its own. Accuracy counts every question of the suite, those that the report cannot answer included.',
    'tool-use': 'A lane whose server cannot send a tool call and accept its result is not ranked. Protocol checks describe the server, not the model, and are not ranked.',
    'hardware-fit': 'Only runs with an in-VRAM verdict qualify. Short prompts cannot establish the maximum usable context.',
    'legal-models': '**Candidates for human review only.** These automated checks cover fictional matters. '
                    'Read the critical error rates before choosing a model to investigate.',
    'model-offloading': 'Short answers can pass these smoke checks. Verify sustained output and paging on your workload.',
    'summarization': 'Phrase and citation checks are proxies. A human still needs to check factual accuracy.',
    'transcription': 'Lower is better for both word error rate and real-time factor (processing time divided by audio duration).',
}


@dataclass(frozen=True)
class Result:
    job: dict
    workload: str
    cohort: str
    scope: str
    quality: float
    secondary: float | None
    time: float | None


@dataclass(frozen=True)
class Excluded:
    """A measured job that cannot be ranked, with the workload and the comparison digest an eligible job of its workload
    version gets. `reason` is the cause of an incomplete job (`cap`, `invalid`, `cap_and_invalid`, `errors`), else `other`."""
    job: dict
    workload: str
    cohort: str
    reason: str


class Group(dict):
    """The results of one workload version, by published model ID and server. `excluded` holds, by the same key, the
    newest job of that version that could not be ranked."""

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.excluded = {}


def legal_result(job):
    """Use only the published aggregate for the retrieved-context generation arm. A measured generation job whose one row
    of that arm names its comparison version and is not eligible gives an Excluded: `errors` when the arm has requests in
    error or missing, `invalid` when it has invalid replies and none of those, else `other`. None for every other job."""
    if job['class'] != 'measured' or job['mode'] != 'generation':
        return None
    rows = [r for r in job['legal_rows'] if r.get('arm') == 'lexical-eligible']
    if len(rows) != 1:
        return None
    row = rows[0]
    cohort, metrics = row.get('cohort') or {}, row.get('metrics') or {}
    if not cohort.get('suite_lock_sha256') or not cohort.get('scorer_fingerprint'):
        return None
    key = digest([cohort.get(k) for k in ('suite_lock_sha256', 'scorer_fingerprint', 'split_id', 'rubric_version',
                                          'policy_id', 'policy_version', 'retrieval_sha256', 'prompt_template_sha256')])
    n = job['legal'].get('matters')
    checks, errors = metrics.get('all_pass_deterministic', {}), metrics.get('critical_errors', {})
    # Other arms may have errors. Check completeness on this arm alone.
    if (job['status'] != 'succeeded' or row.get('suppressed') is not False or row.get('run_status') != 'complete'
            or not n or metrics.get('status.ok', {}).get('value') != n
            or any(m.get('n') != n or m.get('missing') != 0 for m in (checks, errors))):
        def count(name):
            value = (metrics.get(name) or {}).get('value')
            return value if number(value) else 0
        reason = 'errors' if count('status.error') or count('status.missing') else 'invalid' if count('status.invalid') else 'other'
        return Excluded(job, 'generation', key, reason)
    return Result(job, 'generation', key, f"lexical-eligible · {n} matters · {cohort['scorer_version']}",
                  checks.get('value'), errors.get('value'), metrics.get('elapsed_s.median', {}).get('value'))


def late_grades(jobs):
    """Code generation tests a run beyond VRAM in a later grade job. Its row, by the model, the server and the attempt it
    graded; the newest grade job of an attempt counts."""
    grades = {}
    for job in sorted(jobs, key=lambda r: (r['created'], r['report'], r['job_id'])):
        if (job['experiment'] != 'code-generation' or job['mode'] != 'grade' or job['status'] != 'succeeded' or job['synthetic']
                or len(job['task_scores']) != 1):
            continue
        row = job['task_scores'][0]
        if row.get('graded_job_id') and row.get('graded_attempt_id'):
            grades[job['model'], job['harness'], row['graded_job_id'], row['graded_attempt_id']] = row
    return grades


def version(job, row):
    """(workload, comparison digest, scope) of a job, from its record and its task-score row (None for an experiment of
    SUMMARY_MODES). None when the mode is not ranked or the key needs a value that the job lacks. Nothing here depends on
    how the requests ended, so a failed job gets the digest of an eligible job of the same workload version."""
    exp, mode, obs = job['experiment'], job['mode'], job['observation']
    tasks = obs['tasks']
    workload, scope = mode, f"{tasks} tasks · {job['requests']} requests"
    key = [mode, obs['suites'], obs['schedule'], job['context'], job['output_cap']]
    if exp in SUMMARY_MODES:
        if mode != SUMMARY_MODES[exp]:
            return None
    elif exp == 'categorization' and mode in ('single-label', 'multi-label'):
        key.append(row.get('taxonomy_sha256'))
    elif exp == 'embedding-models' and mode == 'retrieval':
        if not isinstance(row.get('suite'), dict) or 'id' not in row['suite']:
            return None
        workload, scope = row['suite']['id'], f'{tasks} queries'
    elif (exp, mode) in (('summarization', 'evaluate'), ('visual-analysis', 'evaluate')):
        pass
    elif exp == 'transcription' and mode == 'transcribe':
        words = (row.get('corpus') or {}).get('words') or {}
        if not job.get('audio_workload') or 'reference' not in words:      # no audio workload unless every request succeeded
            return None
        key.append(job['audio_workload'])
        scope = f"{tasks} clips · {words['reference']} reference words"
    elif exp == 'entity-recognition' and mode == 'extraction':
        workload = str(row.get('benchmark')).removeprefix('entity-recognition-')
    elif exp == 'financial-analysis' and mode == 'report-qa':
        workload = str(row.get('benchmark')).removeprefix('financial-analysis-')
    elif (exp, mode) in (('code-generation', 'generate'), ('tool-use', 'evaluate')):
        if not row.get('tier') or row.get('placement_verdict') is None:
            return None
        workload = f"{row['tier']} · {row['placement_verdict']}"
    else:
        return None
    if job['context'] is not None:
        scope += f" · {job['context']} context tokens"
    if job['output_cap'] is not None:
        scope += f" · {job['output_cap']} output cap"
    return workload, digest(key), scope


def measure(job, grades=None):
    """A Result for an eligible job. An Excluded for a measured job of a ranked workload version that is not eligible: with
    the cause of the failure when the job is not complete, else with `other`. None for a job that is no measured attempt
    (a fixture, another class, an unknown identity) or whose workload version cannot be computed. A legal job is judged
    by `legal_result`, from the published row of its retrieved-context arm."""
    exp, obs = job['experiment'], job['observation']
    if (job['synthetic'] or job['class'] not in (None, 'measured')
            or any(not job[k] or job[k] == 'unknown' for k in ('model', 'harness', 'hardware', 'os'))):
        return None
    if exp == 'legal-models':
        return legal_result(job)
    if not obs['schedule'] or not obs['suites'] or not job['requests']:
        return None
    row = None
    if exp not in SUMMARY_MODES:
        rows = job.get('task_scores') or []
        if len(rows) != 1 or rows[0].get('synthetic'):
            return None
        row = rows[0]
    found = version(job, row)
    if found is None:
        return None
    workload, cohort, scope = found
    if (job['status'] != 'succeeded' or job['errors']
            or obs['completed'] != job['requests'] or obs['observations'] != job['requests']):
        # The cause the index recorded for a failed job; for a job that counts as succeeded with requests that are not,
        # the cause its request classes give.
        cause = job.get('failure_cause') or outcomes.failure_cause(job.get('outcomes') or {})
        return Excluded(job, workload, cohort, cause if cause in outcomes.CAUSE_LABELS else 'other')
    other = Excluded(job, workload, cohort, 'other')

    tasks = obs['tasks']
    timing, secondary = obs['wall_s'], None
    if exp in SUMMARY_MODES:
        if not job['ranked'] or not job['score'] or job['score'][1] != job['requests']:
            return other
        if exp == 'decision-models':
            if job['protocol'] != 'systemone' or not job['decisions']:
                return other
        elif exp == 'hardware-fit':
            if obs['fit'].get('verdict') != 'in_vram' or not job['quality']:
                return other
        elif not job['quality']:
            return other
        quality = job['score'][0] / job['requests']
    else:
        if row.get('missing_tasks') or row.get('failed_or_missing_tasks'):
            return other
        if row.get('variability'):      # sampled trials with varied seeds: its own table, never beside a greedy run
            return other
        if exp == 'categorization':
            if row.get('classification_mode') != job['mode'] or row.get('unique_tasks') != tasks:
                return other
            quality, secondary = row.get('macro_f1'), row.get('accuracy')
        elif exp == 'embedding-models':
            if row.get('planned_queries') != tasks or row.get('scored_queries') != tasks:
                return other
            quality, secondary = row.get('ndcg_at_10'), row.get('recall_at_10')
        elif exp == 'summarization' and row.get('distinct_tasks') == tasks:
            quality, secondary = row.get('proxy_pass_rate'), row.get('key_fact_recall')
        elif exp == 'visual-analysis' and row.get('unique_tasks') == tasks:
            quality, secondary = row.get('task_accuracy'), row.get('field_accuracy')
        elif exp == 'transcription':
            quality, timing = row['corpus']['words'].get('rate'), row['timing'].get('rtf')
        elif exp == 'entity-recognition' and row.get('texts') == tasks:
            quality, secondary = row.get('micro_f1'), row.get('exact_text_share')
        elif exp == 'financial-analysis' and row.get('questions') == tasks:
            quality = row.get('accuracy')
        elif exp == 'code-generation':
            tested = row      # the run tested its own programs, or a later grade job tested the programs of this attempt
            if not row.get('graded_tasks'):
                tested = (grades or {}).get((job['model'], job['harness'], row.get('job_id'), row.get('attempt_id')), row)
            if (tested.get('graded_tasks') != tasks or tested.get('distinct_tasks') != tasks or row.get('distinct_tasks') != tasks
                    or row.get('placement_verdict') in ('not_in_vram', 'load_failed')):
                return other
            quality, secondary = tested.get('pass_at_1'), row.get('static_pass_rate')
        elif exp == 'tool-use' and row.get('distinct_tasks') == tasks:
            if (row.get('benchmark') != 'original-tools-v1' or row.get('lane_verdict') != 'qualified'
                    or row.get('placement_verdict') in ('not_in_vram', 'load_failed')):
                return other
            quality, secondary = row.get('pass_rate'), row.get('every_repetition_rate')
        else:
            return other
    return Result(job, workload, cohort, scope, quality, secondary, timing)


def cohorts(jobs, *, all_versions=False, grades=None, ladder_rungs=False, cards=None):
    """Select one comparable version per workload and the newest eligible evidence per pair. `grades` are the late grade
    jobs to draw on, by default those among `jobs`: a grade job may be published under another hardware configuration
    than the run it tested. A job that loaded a rung of a precision ladder other than its reference is left out unless
    `ladder_rungs` asks for it: the rungs are one model, and their comparison has its own table.
    Each version is a Group: its `excluded` holds the newest job of each published model ID and server that belongs to
    the version and cannot be ranked. Only results count for the choice of a version, and a version without a result is
    never yielded.
    The versions of a workload come in this order. First those whose suites all have a card of `cards` with a role of
    PREFERRED_ROLES and which hold at least TOP eligible pairs; then all others. Within each part the version with the
    most distinct pairs after the default-lane rule comes first. Without cards the order is by pairs alone. So a held-out
    or public suite takes the table of its workload once a full top five exists on it, and one early run on it does not.
    For an experiment of ONE_SUITE the choice is made for all workloads of its aggregate at once. Among the versions on
    held-out or public suites, one per workload, that fit one combined table (one suite, the same context and output
    limits) and share at least TOP eligible pairs there, those with the most common pairs come first in their workloads;
    the smallest digests break a tie. While no such versions exist, every version on a held-out or public suite stands
    behind the other versions of its workload, so the tables of the pilot stay until the new suite can take them all."""
    groups = defaultdict(lambda: defaultdict(Group))
    by_hash = suites.by_hash(cards or [])
    grades = late_grades(jobs) if grades is None else grades
    for job in sorted(jobs, key=lambda r: (r['created'], r['report'], r['job_id'])):
        if not ladder_rungs and (job.get('ladder') or {}).get('reference') is False:
            continue
        result = measure(job, grades)
        if result is None:
            continue
        exp = job['experiment']
        if isinstance(result, Result) and (
                not number(result.quality) or result.quality < 0 or (exp != 'transcription' and result.quality > 1)
                or (METRICS[exp][1] and (not number(result.secondary) or not 0 <= result.secondary <= 1))
                or (result.time is not None and (not number(result.time) or result.time < 0))):
            result = Excluded(job, result.workload, result.cohort, 'other')      # a score outside its range
        group = groups[result.workload][result.cohort]
        (group.excluded if isinstance(result, Excluded) else group)[job['model'], job['harness']] = result

    def experiment(group):
        return next(iter(group.values())).job['experiment']

    def on_cards(group):
        """Every suite of the version has a card, and each card has a role of PREFERRED_ROLES."""
        found = suite_cards(next(iter(group.values())).job, by_hash)
        return bool(found) and all(card.get('role') in PREFERRED_ROLES for card in found)

    def ordered(variants, later):
        # `later(group)` puts a version behind the others. Then count distinct combinations, never reruns, and only those
        # the default-lane rule leaves: a plain-output result that earns no place is no coverage. Digest breaks
        # equal-coverage ties deterministically.
        def coverage(key):
            group = variants[key]
            return bool(later(group)), -len({_pair(r) for r in lanes(experiment(group), group)[0].values()}), key
        return [variants[key] for key in sorted((key for key in variants if variants[key]), key=coverage)]

    def alone(group):      # a workload on its own: a full top five on held-out or public suites comes first
        return not (on_cards(group) and len(eligible_pairs(experiment(group), [group])) >= TOP)

    order = {workload: ordered(variants, alone if by_hash else lambda group: False) for workload, variants in groups.items()}
    for exp in ONE_SUITE if by_hash else ():
        names = [name for name in AGGREGATES[exp] if order.get(name) and experiment(order[name][0]) == exp]
        best = None
        if len(names) == len(AGGREGATES[exp]):
            options = [[(key, group) for key, group in sorted(groups[name].items()) if group and on_cards(group)] for name in names]
            for choice in product(*options):
                picked = [group for _, group in choice]
                common = 0 if _no_aggregate(exp, picked) else len(eligible_pairs(exp, picked))
                rank = -common, [key for key, _ in choice]
                if common >= TOP and (best is None or rank < best[0]):
                    best = rank, picked
        for index, name in enumerate(names):
            first = best[1][index] if best else None
            # All workloads at once: the chosen versions first, or every version on held-out and public suites last.
            order[name] = ordered(groups[name], (lambda group, first=first: group is not first) if best else on_cards)
    for workload in sorted(order):
        for group in order[workload]:
            yield group
            if not all_versions:
                break


def _pair(result):
    """The model file and the server of a Result or an Excluded: what gets one place."""
    return result.job['model_key'], result.job['harness']


def _suite_hashes(job):
    """The suite hashes that a job recorded, in the order of the names they were recorded under. A legal job records no
    suite there: its rows name the SHA-256 of the suite lock, which is the suite hash of its card."""
    recorded = (job.get('observation') or {}).get('suites') or {}
    found = [value for _, values in sorted(recorded.items()) for value in values]
    if not found:
        locks = {(row.get('cohort') or {}).get('suite_lock_sha256') for row in job.get('legal_rows') or []}
        found = sorted(value for value in locks if isinstance(value, str) and value)
    return found


def _no_aggregate(exp, required):
    """The sentence that says why the selected versions of an aggregate cannot share a table; None when they can."""
    settings = {(r.job['context'], r.job['output_cap']) for group in required for r in group.values()}
    if len(settings) > 1:
        return 'No aggregate. Selected workloads use different context or output limits.'
    if exp in ONE_SUITE and len({frozenset(_suite_hashes(next(iter(group.values())).job)) for group in required}) > 1:
        return 'No aggregate. Selected workloads use different suites.'
    return None


def suite_cards(job, by_hash):
    """The suite cards of a job, each once, in the order of its suite hashes; `by_hash` is `suites.by_hash` of the cards.
    Empty unless every suite hash that the job recorded belongs to a card: a job is never described by part of its data."""
    found = []
    for value in _suite_hashes(job):
        card = by_hash.get(value)
        if card is None:
            return []
        if card not in found:
            found.append(card)
    return found


def lanes(exp, group):
    """(results, excluded) of one workload group after the default-lane rule. For an experiment of JSON_DEFAULT, a model
    file on a server that has any attempt in the JSON lane in this group, eligible or excluded, is judged by that lane
    alone: its plain-output attempts are diagnostic and are left out. Every other pair and experiment keeps all of them."""
    results, excluded = dict(group), dict(getattr(group, 'excluded', {}))
    if exp not in JSON_DEFAULT:
        return results, excluded
    asked = {_pair(r) for r in (*results.values(), *excluded.values()) if r.job.get('lane') == 'json'}

    def kept(attempts):
        return {key: r for key, r in attempts.items() if _pair(r) not in asked or r.job.get('lane') == 'json'}
    return kept(results), kept(excluded)


def eligible_pairs(exp, workloads):
    """Each combination must cover the same workloads. A rerun cannot count as another vote. Where JSON output is the
    default lane, the plain-output results of a pair with a JSON-lane attempt are left out before anything else."""
    workloads = [lanes(exp, group)[0] for group in workloads]
    common = set.intersection(*(set(group) for group in workloads))
    rows = []
    for model, server in common:
        runs = [group[model, server] for group in workloads]
        if len({r.job['model_key'] for r in runs}) != 1:
            continue
        if exp == 'legal-models' and not runs[0].quality:
            continue
        quality = mean(r.quality for r in runs)
        secondary = mean(r.secondary for r in runs) if METRICS[exp][1] else None
        timing = mean(r.time for r in runs) if all(r.time is not None for r in runs) else None
        key = (quality if exp == 'transcription' else -quality,
               secondary if exp == 'legal-models' else -(secondary or 0),
               timing if timing is not None else float('inf'), model, server)
        rows.append((key, runs, quality, secondary, timing))
    # A published identifier may include a format or quantization suffix. Show the winning
    # variant for reproduction, but allow only one place per model artifact and server.
    unique = {}
    for row in sorted(rows, key=lambda row: row[0]):
        job = row[1][0].job
        unique.setdefault((job['model_key'], job['harness']), row)
    return list(unique.values())


def top_five(exp, workloads):
    return eligible_pairs(exp, workloads)[:TOP]


def tie(rows):
    """(tied, share, labelled) of the rows of `eligible_pairs`, best first. `tied` counts the pairs that match the first on
    every unrounded quality metric, before time and names break the tie; `share` is that count over all eligible pairs.
    The table is labelled as tied on quality when at least two pairs are tied and the exact share is above TIE_SHARE:
    a single best pair is no tie, and a share of exactly TIE_SHARE is not labelled."""
    if not rows:
        return 0, 0.0, False
    tied = sum(row[2:4] == rows[0][2:4] for row in rows)
    share = tied / len(rows)
    return tied, share, tied >= 2 and share > TIE_SHARE


def tie_lines(rows):
    """The label of a table whose test does not separate its best pairs, after an empty line; nothing for any other table."""
    tied, _, labelled = tie(rows)
    if not labelled:
        return []
    return ['', f'**Tied on quality; ordered by speed.** {tied} of {len(rows)} eligible pairs share the best quality scores, '
                f'more than {TIE_SHARE:.0%} of them. This test does not separate them: the order among them is by time alone.']


# The sentence of the page introduction on the proxy calibration paragraphs; printed when the catalog holds an entry.
PROXY_INTRODUCTION = ('Where the quality column of a table is an automated proxy, a paragraph after the scope line says how far a blind human '
                      'review supports it: "Proxy not calibrated" while no review has been compared with the proxy, "Proxy calibrated" with '
                      'the agreement that the review found, or "Candidates only; proxy not validated" when the review did not support it. ')


def proxy_lines(exp, proxies):
    """The paragraph that says how far the automated quality score of an experiment is calibrated, after an empty line;
    nothing for an experiment without an entry in `proxies`, the entries of catalog/proxy-calibration.json. `pending`: no
    blind review has been compared with the proxy. `demote`: a review did not support it, and the rows are candidates
    only. `keep` and `re-weight`: the agreement that the review found; `re-weight` adds the note of the entry. The figures
    are those of the entry, which the published report holds: the outputs reviewed, the outputs the sample was drawn from,
    and raw agreement and kappa over the outputs compared. A kappa of null prints as undefined."""
    entry = proxy_calibration.by_experiment(proxies or []).get(exp)
    if entry is None:
        return []
    metric = _cell(entry['metric'])
    if entry['status'] == 'pending':
        return ['', f'**Proxy not calibrated.** The {metric} column is an automated check. Its agreement with a human reviewer has not '
                    'been measured: read the rows as candidates for review.']
    kappa = 'kappa undefined' if entry['kappa'] is None else f"kappa {entry['kappa']:.2f}"
    review = f"blind review of {entry['reviewed_items']:,} of {entry['sampled_from']:,} outputs"
    link = f"[report]({quote(entry['report'].removeprefix('docs/'), safe='/')})"      # the page lies in docs/
    if entry['status'] == 'demote':
        return ['', f'**Candidates only; proxy not validated.** A {review} did not support the {metric} column as a measure of quality '
                    f"({link}): raw agreement {entry['raw_agreement']:.0%}, {kappa}. The column stays as a diagnostic."]
    note = ' ' + _cell(entry['note']) if entry['status'] == 're-weight' and entry.get('note') else ''
    # The agreement is over the outputs that were compared: an output on which two reviewers differ is reviewed and not compared.
    return ['', f"Proxy calibrated: a {review} agreed with the {metric} column on {entry['raw_agreement']:.0%} of the outputs compared, "
                f'{kappa} ({link}). Every other output is still awaiting human review.{note}']


def suite_lines(examples, cards):
    """The Suite line of a table, after an empty line: the card of each suite of its workloads, each card once, with its
    role and the items and independent sources of the whole suite, in the units of the card. A table can run part of a
    suite, such as one label mode: its scope line gives the tasks it ran. `examples` holds one result per workload.
    Nothing unless every workload has cards for all its suites."""
    by_hash = suites.by_hash(cards or [])
    found = []
    for result in examples:
        matched = suite_cards(result.job, by_hash)
        if not matched:
            return []
        found += [card for card in matched if card not in found]
    parts = []
    for card in found:
        sources = card['independent_sources']
        parts.append(f"[{_cell(card['id'])}](TEST_DATA.md#suite-cards) · {_cell(card['role'])} · the whole suite has {card['items']} "
                     f"{_cell(card['item_unit'])} from {sources} independent source{'' if sources == 1 else 's'} "
                     f"({_cell(card['source_unit'])})")
    return ['', 'Suite: ' + '; '.join(parts)] if parts else []


def not_ranked(exp, workloads):
    """{reason: pairs} over the pairs of model file and server that have an attempt in one of the workload groups, a result
    or an excluded job after the default-lane rule, and are not among `eligible_pairs` (of which a table prints five). The reason of a pair comes from its
    excluded jobs in the groups where it has no result: `errors` if one of them has request errors; else `cap_and_invalid`
    if one has both kinds of invalid reply or the two kinds occur between them; else `cap`; else `invalid`. Without such a
    cause it is `not_every_workload` when, of several groups, the pair has no attempt in one, or has a result in each but
    under no one published model ID; and `other` in every other case."""
    if not workloads:
        return Counter()
    ranked = {_pair(runs[0]) for _, runs, *_ in eligible_pairs(exp, workloads)}
    attempts = []      # per workload group: the pairs with a result, and the exclusion reasons of each pair
    for results, excluded in (lanes(exp, group) for group in workloads):
        reasons = {}
        for attempt in excluded.values():
            reasons.setdefault(_pair(attempt), set()).add(attempt.reason)
        attempts.append(({_pair(r) for r in results.values()}, reasons))
    counts = Counter()
    for pair in set().union(*(done | set(reasons) for done, reasons in attempts)) - ranked:
        found = set().union(*(reasons[pair] for done, reasons in attempts if pair not in done and pair in reasons))
        if 'errors' in found:
            reason = 'errors'
        elif 'cap_and_invalid' in found or {'cap', 'invalid'} <= found:
            reason = 'cap_and_invalid'
        elif 'cap' in found or 'invalid' in found:
            reason = 'cap' if 'cap' in found else 'invalid'
        elif len(attempts) > 1 and (any(pair not in done and pair not in reasons for done, reasons in attempts)
                                    or all(pair in done for done, _ in attempts)):
            reason = 'not_every_workload'
        else:
            reason = 'other'
        counts[reason] += 1
    return counts


def not_ranked_lines(exp, workloads):
    """The Not ranked line of a table, after an empty line; nothing when every attempted pair is eligible."""
    counts = not_ranked(exp, workloads)
    total = sum(counts.values())
    if not total:
        return []
    parts = ' · '.join(f'{counts[reason]} {label}' for reason, label in NOT_RANKED if counts[reason])
    return ['', f"Not ranked: {total} pair{'' if total == 1 else 's'}. {parts}"]


def table(exp, workloads, cards=None, proxies=None):
    """The lines of one table: the scope line with the best-quality count and its share, then, each as a paragraph of its
    own where it applies, the proxy calibration paragraph of `proxies`, the tie label, the Suite line of `cards` and the
    Not ranked line, then up to TOP rows."""
    first, second = METRICS[exp]
    rows = eligible_pairs(exp, workloads)
    if not rows:
        return ['No model and server combination completed every workload.', *not_ranked_lines(exp, workloads)]
    examples = rows[0][1]
    scope = ' · '.join(f'{_cell(r.workload)} ({_cell(r.scope)})' for r in examples)
    if len(workloads) > 1:
        scope += '. Each column averages the workloads equally. Linked scores follow the same order.'
    tied, share, _ = tie(rows)
    scope += f' **Best quality · {tied} of {len(rows)} eligible pairs ({share:.0%}).**'
    timing = 'RTF ↓' if exp == 'transcription' else 'Median seconds ↓'
    if len(workloads) > 1:
        timing = 'Mean of medians (s) ↓'
    source = 'Scores by workload' if len(workloads) > 1 else 'Report'
    headings = ['Rank', 'Model as tested', 'Server or runtime', first, *([second] if second else []), timing, source]
    lines = [scope, *proxy_lines(exp, proxies), *tie_lines(rows), *suite_lines(examples, cards), *not_ranked_lines(exp, workloads), '',
             '| ' + ' | '.join(headings) + ' |', '|---:|---|---|' + '---:|' * (len(headings)-4) + '---|']
    for rank, (_, runs, quality, secondary, seconds) in enumerate(rows[:TOP], 1):
        job = runs[0].job
        evidence = []
        for r in runs:
            report = quote(r.job['report'], safe='/')
            label = _cell(r.job['date'])
            if len(workloads) > 1:
                label = f'{_cell(LABELS.get(r.workload, r.workload))} {r.quality:.2%}'
            evidence.append(f"[{label}](results/{report} \"Job {_cell(r.job['job_id'])}\")")
        cells = [str(rank), _cell(job['model']), _cell(PLATFORMS.get(job['harness'], job['harness'])), f'{quality:.2%}']
        if second:
            cells.append(f'{secondary:.2%}')
        cells += [f'{seconds:.4g}' if seconds is not None else '—', ' · '.join(evidence)]
        lines.append('| ' + ' | '.join(cells) + ' |')
    return lines


def workload_tables(exp, groups, cards=None, proxies=None):
    """Group versions arrive in the order of `cohorts` within each workload: the first of a workload is the selected one.
    For an experiment of ONE_SUITE the selected versions must be of one suite, or an old and a new suite would share the
    combined table."""
    selected = {}
    for group in groups:
        result = next(iter(group.values()))
        selected.setdefault(result.workload, group)
    missing = [name for name in AGGREGATES[exp] if name not in selected]
    if missing:
        lines = ['No aggregate. Missing eligible evidence for ' + ', '.join(missing) + '.']
    else:
        required = [selected[name] for name in AGGREGATES[exp]]
        problem = _no_aggregate(exp, required)
        lines = [problem] if problem else table(exp, required, cards, proxies)
    lines += ['', '<details><summary>Top five by workload and settings</summary>', '']
    for group in groups:
        lines += table(exp, [group], cards, proxies) + ['']
    return lines + ['</details>']


def render(records, ladder_rungs=False, cards=None, proxies=None):
    lines = ['# Top 5 model and server combinations by experiment', '',
             '<!-- Generated by python -m llm_eval rank-results -->', '',
             'Choose a hardware profile below to see which combinations to try first. '
             'Each model and server gets one place per table. The model ID preserves settings such as `-json` for reproduction. '
             'The Not ranked line of a table counts the pairs of model file and server that were attempted on its workloads '
             'and are not among its eligible pairs, by reason: replies cut at the output cap, invalid output, both, request errors, a workload '
             'that was not run, or another reason. '
             'For categorization, summarization, visual analysis, entity recognition and financial analysis, a pair is '
             'represented by its run that asked the server for JSON output when it has one. '
             'Small pilots, repeated prompts and differences in server settings '
             'limit how far these results generalize.', '',
             'Read each table from left to right after the server name. Higher quality wins, then the next score, '
             'then lower time. Arrows (↓) mark lower-is-better columns. '
             'The best-quality count includes every eligible pair matching the leading quality scores before '
             'timing and name break ties. Exact ties on small tests give limited evidence about new inputs. '
             f'The percentage after the count is its share of the eligible pairs, and where two or more pairs tie and the share is above {TIE_SHARE:.0%} '
             'the table is labelled "Tied on quality; ordered by speed", because its test does not separate those pairs. '
             'The Suite line of a table names the [suite card](TEST_DATA.md#suite-cards) of its test data, with its role and the items and independent sources of the whole suite; '
             'a table can run part of a suite, and its scope line gives the tasks it ran. '
             + (PROXY_INTRODUCTION if proxies else '') +      # only a page with entries can carry such a paragraph
             'Some older times are shorter because the server used speculative decoding: Qwen3.5 and Qwen 3.8 on LM Studio, '
             'and Gemma 4 26B and E4B on Ollama '
             '([correction](results/README.md#correction-runs-that-used-speculative-decoding-2026-12-17)). '
             '[What to test next](EXPERIMENT_REVIEW.md) · [Selection rules](RESULTS.md#how-the-top-five-are-selected) · [Test data](TEST_DATA.md) · '
             '[Reproduce a run](REPRODUCE.md)', '',
             '| Experiment | Tested environments |', '|---|---|']
    sections = []
    for exp, (name, *_) in sorted(EXPERIMENTS.items()):
        profiles = defaultdict(list)
        for r in records:
            if r['experiment'] == exp:
                profiles[r['hardware'], r['os'] or 'unknown'].append(r)
        sections += ['', f'## {name}', '', f'[Experiment guide](../experiments/{exp}/README.md) · [All rankings](#top-5-model-and-server-combinations-by-experiment)']
        if exp in NOTES:
            sections += ['', NOTES[exp]]
        if not profiles:
            sections += ['', 'No published jobs yet.']
        links = []
        grades = late_grades([r for r in records if r['experiment'] == exp])
        for (hardware, system), jobs in sorted(profiles.items()):
            anchor = f'{exp}-{slug(hardware)}-{slug(system)}'
            links.append(f'[{_cell(hardware)}](#{anchor})')
            sections += ['', f'<a id="{anchor}"></a>', '', f'### {_cell(hardware)} · {_cell(system)}', '',
                         f'[All runs and settings](results/index/recommended/{slug(hardware)}/{exp}.md)', '']
            workloads = list(cohorts(jobs, all_versions=exp in AGGREGATES, grades=grades, ladder_rungs=ladder_rungs, cards=cards))
            if not workloads:
                sections.append('Synthetic fixtures only. No measured recommendation.' if all(r['synthetic'] for r in jobs)
                                else 'No complete, eligible measurement yet.')
            elif exp == 'legal-models' and not any(r.quality for r in workloads[0].values()):
                sections.append('No recommendation. No eligible run passed all deterministic checks on any matter.')
            elif exp in AGGREGATES:
                sections += workload_tables(exp, workloads, cards, proxies)
            elif exp in SEPARATE:
                for group in workloads:
                    sections += table(exp, [group], cards, proxies) + ['']
            else:
                sections += table(exp, workloads, cards, proxies)
        lines.append(f'| [{name}](#{exp}) | {" · ".join(links) or "No published jobs"} |')
    return '\n'.join(lines + sections).rstrip() + '\n'


def update(root, *, check=False, ladder_rungs=False):
    target = Path(root) / PAGE
    cards = suites.load(root)      # the suite cards of the checkout: none without the catalog file
    proxies = proxy_calibration.load(root)      # the proxy calibration entries of the checkout: none without the catalog file
    problems = proxy_calibration.check(root, proxies)
    if problems:      # the page never shows a figure that the published report does not hold
        raise ValueError('Proxy calibration: ' + '; '.join(problems))
    if ladder_rungs:      # a view on request: printed, never written to the page
        print(render(collect(root), ladder_rungs=True, cards=cards, proxies=proxies), end='')
        return 0
    page = render(collect(root), cards=cards, proxies=proxies)
    if target.exists() and target.read_text(encoding='utf-8') == page:
        print(f'{PAGE} is up to date.')
        return 0
    if check:
        print(f'{PAGE} needs an update.')
        return 1
    target.write_text(page, encoding='utf-8', newline='\n')
    print(f'Updated {PAGE}.')
    return 0
