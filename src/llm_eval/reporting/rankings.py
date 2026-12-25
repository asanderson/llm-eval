"""Build the top-five guide from published measurements, independently of index-results."""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from statistics import mean
from urllib.parse import quote

from llm_eval.common import digest
from .evidence import number
from .index import PLATFORMS, _cell, collect, slug
from .recommend import EXPERIMENTS

PAGE = Path('docs/RANKINGS.md')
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


def legal_result(job):
    """Use only the published aggregate for the retrieved-context generation arm."""
    if job['class'] != 'measured' or job['mode'] != 'generation':
        return None
    rows = [r for r in job['legal_rows'] if r.get('arm') == 'lexical-eligible']
    if len(rows) != 1 or rows[0].get('suppressed') is not False or rows[0].get('run_status') != 'complete':
        return None
    row = rows[0]
    cohort, metrics = row['cohort'], row['metrics']
    n = job['legal'].get('matters')
    checks, errors = metrics.get('all_pass_deterministic', {}), metrics.get('critical_errors', {})
    # Other arms may have errors. Check completeness on this arm alone.
    if (not n or metrics.get('status.ok', {}).get('value') != n
            or any(m.get('n') != n or m.get('missing') != 0 for m in (checks, errors))
            or not cohort.get('suite_lock_sha256') or not cohort.get('scorer_fingerprint')):
        return None
    key = [cohort.get(k) for k in ('suite_lock_sha256', 'scorer_fingerprint', 'split_id', 'rubric_version',
                                   'policy_id', 'policy_version', 'retrieval_sha256', 'prompt_template_sha256')]
    return Result(job, 'generation', digest(key), f"lexical-eligible · {n} matters · {cohort['scorer_version']}",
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


def measure(job, grades=None):
    exp, mode, obs = job['experiment'], job['mode'], job['observation']
    if (job['status'] != 'succeeded' or job['synthetic'] or job['class'] not in (None, 'measured')
            or any(not job[k] or job[k] == 'unknown' for k in ('model', 'harness', 'hardware', 'os'))):
        return None
    if exp == 'legal-models':
        return legal_result(job)
    if (job['errors'] or not obs['schedule'] or not obs['suites'] or not job['requests']
            or obs['completed'] != job['requests'] or obs['observations'] != job['requests']):
        return None

    tasks = obs['tasks']
    scope = f"{tasks} tasks · {job['requests']} requests"
    key = [mode, obs['suites'], obs['schedule'], job['context'], job['output_cap']]
    timing, secondary = obs['wall_s'], None
    workload = mode
    if exp in ('decision-models', 'model-offloading', 'hardware-fit'):
        if not job['ranked'] or not job['score'] or job['score'][1] != job['requests']:
            return None
        if exp == 'decision-models':
            if mode != 'decision' or job['protocol'] != 'systemone' or not job['decisions']:
                return None
        elif exp == 'hardware-fit':
            if mode != 'measured' or obs['fit'].get('verdict') != 'in_vram' or not job['quality']:
                return None
        elif mode != 'category-smoke' or not job['quality']:
            return None
        quality = job['score'][0] / job['requests']
    else:
        if len(job['task_scores']) != 1:
            return None
        row = job['task_scores'][0]
        if row.get('synthetic') or row.get('missing_tasks') or row.get('failed_or_missing_tasks'):
            return None
        if row.get('variability'):      # sampled trials with varied seeds: its own table, never beside a greedy run
            return None
        if exp == 'categorization' and mode in ('single-label', 'multi-label'):
            if row.get('classification_mode') != mode or row.get('unique_tasks') != tasks:
                return None
            key.append(row.get('taxonomy_sha256'))
            quality, secondary = row.get('macro_f1'), row.get('accuracy')
        elif exp == 'embedding-models' and mode == 'retrieval':
            if row.get('planned_queries') != tasks or row.get('scored_queries') != tasks:
                return None
            workload = row['suite']['id']
            scope = f'{tasks} queries'
            quality, secondary = row.get('ndcg_at_10'), row.get('recall_at_10')
        elif exp == 'summarization' and mode == 'evaluate' and row.get('distinct_tasks') == tasks:
            quality, secondary = row.get('proxy_pass_rate'), row.get('key_fact_recall')
        elif exp == 'visual-analysis' and mode == 'evaluate' and row.get('unique_tasks') == tasks:
            quality, secondary = row.get('task_accuracy'), row.get('field_accuracy')
        elif exp == 'transcription' and mode == 'transcribe' and job.get('audio_workload'):
            key.append(job['audio_workload'])
            words = row['corpus']['words']
            quality, timing = words.get('rate'), row['timing'].get('rtf')
            scope = f"{tasks} clips · {words['reference']} reference words"
        elif exp == 'entity-recognition' and mode == 'extraction' and row.get('texts') == tasks:
            workload = str(row.get('benchmark')).removeprefix('entity-recognition-')
            quality, secondary = row.get('micro_f1'), row.get('exact_text_share')
        elif exp == 'financial-analysis' and mode == 'report-qa' and row.get('questions') == tasks:
            workload, quality = str(row.get('benchmark')).removeprefix('financial-analysis-'), row.get('accuracy')
        elif exp == 'code-generation' and mode == 'generate':
            tested = row      # the run tested its own programs, or a later grade job tested the programs of this attempt
            if not row.get('graded_tasks'):
                tested = (grades or {}).get((job['model'], job['harness'], row.get('job_id'), row.get('attempt_id')), row)
            if (tested.get('graded_tasks') != tasks or tested.get('distinct_tasks') != tasks or row.get('distinct_tasks') != tasks
                    or not row.get('tier') or row.get('placement_verdict') in (None, 'not_in_vram', 'load_failed')):
                return None
            workload = f"{row['tier']} · {row['placement_verdict']}"
            quality, secondary = tested.get('pass_at_1'), row.get('static_pass_rate')
        elif exp == 'tool-use' and mode == 'evaluate' and row.get('distinct_tasks') == tasks:
            if (row.get('benchmark') != 'original-tools-v1' or row.get('lane_verdict') != 'qualified' or not row.get('tier')
                    or row.get('placement_verdict') in (None, 'not_in_vram', 'load_failed')):
                return None
            workload = f"{row['tier']} · {row['placement_verdict']}"
            quality, secondary = row.get('pass_rate'), row.get('every_repetition_rate')
        else:
            return None
    if job['context'] is not None:
        scope += f" · {job['context']} context tokens"
    if job['output_cap'] is not None:
        scope += f" · {job['output_cap']} output cap"
    return Result(job, workload, digest(key), scope, quality, secondary, timing)


def cohorts(jobs, *, all_versions=False, grades=None, ladder_rungs=False):
    """Select one comparable version per workload and the newest eligible evidence per pair. `grades` are the late grade
    jobs to draw on, by default those among `jobs`: a grade job may be published under another hardware configuration
    than the run it tested. A job that loaded a rung of a precision ladder other than its reference is left out unless
    `ladder_rungs` asks for it: the rungs are one model, and their comparison has its own table."""
    groups = defaultdict(lambda: defaultdict(dict))
    grades = late_grades(jobs) if grades is None else grades
    for job in sorted(jobs, key=lambda r: (r['created'], r['report'], r['job_id'])):
        if not ladder_rungs and (job.get('ladder') or {}).get('reference') is False:
            continue
        result = measure(job, grades)
        if result is None:
            continue
        exp = job['experiment']
        if not number(result.quality) or result.quality < 0 or (exp != 'transcription' and result.quality > 1):
            continue
        if METRICS[exp][1] and (not number(result.secondary) or not 0 <= result.secondary <= 1):
            continue
        if result.time is not None and (not number(result.time) or result.time < 0):
            continue
        groups[result.workload][result.cohort][job['model'], job['harness']] = result
    for _, variants in sorted(groups.items()):
        # Count distinct combinations, never reruns. Digest breaks equal-coverage ties deterministically.
        def coverage(key):
            pairs = {(r.job['model_key'], r.job['harness']) for r in variants[key].values()}
            return -len(pairs), key
        for key in sorted(variants, key=coverage):
            yield variants[key]
            if not all_versions:
                break


def eligible_pairs(exp, workloads):
    """Each combination must cover the same workloads. A rerun cannot count as another vote."""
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
    return eligible_pairs(exp, workloads)[:5]


def table(exp, workloads):
    first, second = METRICS[exp]
    rows = eligible_pairs(exp, workloads)
    if not rows:
        return ['No model and server combination completed every workload.']
    examples = rows[0][1]
    scope = ' · '.join(f'{_cell(r.workload)} ({_cell(r.scope)})' for r in examples)
    if len(workloads) > 1:
        scope += '. Each column averages the workloads equally. Linked scores follow the same order.'
    tied = sum(row[2:4] == rows[0][2:4] for row in rows)
    scope += f' **Best quality · {tied} of {len(rows)} eligible pairs.**'
    timing = 'RTF ↓' if exp == 'transcription' else 'Median seconds ↓'
    if len(workloads) > 1:
        timing = 'Mean of medians (s) ↓'
    source = 'Scores by workload' if len(workloads) > 1 else 'Report'
    headings = ['Rank', 'Model as tested', 'Server or runtime', first, *([second] if second else []), timing, source]
    lines = [scope, '', '| ' + ' | '.join(headings) + ' |', '|---:|---|---|' + '---:|' * (len(headings)-4) + '---|']
    for rank, (_, runs, quality, secondary, seconds) in enumerate(rows[:5], 1):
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


def workload_tables(exp, groups):
    """Group versions arrive in decreasing coverage order within each workload."""
    selected = {}
    for group in groups:
        result = next(iter(group.values()))
        selected.setdefault(result.workload, group)
    missing = [name for name in AGGREGATES[exp] if name not in selected]
    if missing:
        lines = ['No aggregate. Missing eligible evidence for ' + ', '.join(missing) + '.']
    else:
        required = [selected[name] for name in AGGREGATES[exp]]
        settings = {(r.job['context'], r.job['output_cap']) for group in required for r in group.values()}
        if len(settings) > 1:
            lines = ['No aggregate. Selected workloads use different context or output limits.']
        else:
            lines = table(exp, required)
    lines += ['', '<details><summary>Top five by workload and settings</summary>', '']
    for group in groups:
        lines += table(exp, [group]) + ['']
    return lines + ['</details>']


def render(records, ladder_rungs=False):
    lines = ['# Top 5 model and server combinations by experiment', '',
             '<!-- Generated by python -m llm_eval rank-results -->', '',
             'Choose a hardware profile below to see which combinations to try first. '
             'Each model and server gets one place per table. The model ID preserves settings such as `-json` for reproduction. '
             'Small pilots, repeated prompts and differences in server settings '
             'limit how far these results generalize.', '',
             'Read each table from left to right after the server name. Higher quality wins, then the next score, '
             'then lower time. Arrows (↓) mark lower-is-better columns. '
             'The best-quality count includes every eligible pair matching the leading quality scores before '
             'timing and name break ties. Exact ties on small tests give limited evidence about new inputs. '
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
            workloads = list(cohorts(jobs, all_versions=exp in AGGREGATES, grades=grades, ladder_rungs=ladder_rungs))
            if not workloads:
                sections.append('Synthetic fixtures only. No measured recommendation.' if all(r['synthetic'] for r in jobs)
                                else 'No complete, eligible measurement yet.')
            elif exp == 'legal-models' and not any(r.quality for r in workloads[0].values()):
                sections.append('No recommendation. No eligible run passed all deterministic checks on any matter.')
            elif exp in AGGREGATES:
                sections += workload_tables(exp, workloads)
            elif exp in SEPARATE:
                for group in workloads:
                    sections += table(exp, [group]) + ['']
            else:
                sections += table(exp, workloads)
        lines.append(f'| [{name}](#{exp}) | {" · ".join(links) or "No published jobs"} |')
    return '\n'.join(lines + sections).rstrip() + '\n'


def update(root, *, check=False, ladder_rungs=False):
    target = Path(root) / PAGE
    if ladder_rungs:      # a view on request: printed, never written to the page
        print(render(collect(root), ladder_rungs=True), end='')
        return 0
    page = render(collect(root))
    if target.exists() and target.read_text(encoding='utf-8') == page:
        print(f'{PAGE} is up to date.')
        return 0
    if check:
        print(f'{PAGE} needs an update.')
        return 1
    target.write_text(page, encoding='utf-8', newline='\n')
    print(f'Updated {PAGE}.')
    return 0
