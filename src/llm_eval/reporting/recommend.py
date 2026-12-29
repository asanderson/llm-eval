"""Reader-facing evidence cards, setup pages and machine-readable matched comparisons."""
from __future__ import annotations

import json
import os
import re
import shutil
from collections import Counter, defaultdict
from pathlib import Path
from statistics import median

from llm_eval.outcomes import CAUSE_LABELS, COUNT_LABELS
from . import task_scores
from .index import CHARTS, PLATFORMS, _cell, _link, matched, slug, table, us_model

UNKNOWN = 'not recorded'
FIT = 'hardware-fit'
# The causes of failed jobs in the short words of a table cell, in the order of CAUSE_LABELS.
CAUSE_WORDS = {'cap': 'cap', 'invalid': 'invalid', 'cap_and_invalid': 'cap+invalid', 'errors': 'errors', 'other': 'other'}


def failure_causes(records):
    """{cause: failed jobs} among `records`, in the order of CAUSE_LABELS, causes that occur only. A failed job whose record
    names no cause counts nowhere; a cause this code does not know counts as `other`."""
    found = Counter()
    for r in records:
        cause = r.get('failure_cause') if r['status'] == 'failed' else None
        if cause:
            found[cause if cause in CAUSE_LABELS else 'other'] += 1
    return {cause: found[cause] for cause in CAUSE_LABELS if found[cause]}


def value(v):
    if isinstance(v, float):
        v = int(v) if v.is_integer() else f'{v:.3g}'
    return UNKNOWN if v is None else _cell(v)


def span(values):
    if not values:
        return UNKNOWN
    return value(min(values)) if min(values) == max(values) else f'{value(min(values))}–{value(max(values))}'


def sources(r, prefix, names=('Report', 'Config', 'CSV', 'Raw')):
    files = {'Report': 'README.md', 'Config': 'resolved-config.json', 'CSV': 'summary.csv', 'Raw': 'raw/measurements.jsonl.gz',
             'Manifest': 'manifest.json', 'Cohorts': 'legal-summary.json'}
    base = prefix + r['report'].rsplit('/', 1)[0] + '/'
    return ' · '.join(f'[{name}]({base}{files[name]})' for name in names
                      if name == 'Report' or files[name] in r['downloads'])


def detail(r, index):
    return f"{index}recommended/{slug(r['hardware'])}/{slug(r['experiment'])}.md"


def placement(r):
    f = r['observation']['fit']
    if r['mode'] == 'projection':
        return 'capacity estimate'
    if f.get('fit_class') in ('capacity_failure', 'loader_failure'):
        return _cell(f['fit_class']).replace('_', ' ') + ' (' + _cell(f.get('reason')).replace('_', ' ') + ')'
    if r['status'] == 'failed' and r['observation']['completed'] == 0:
        return 'failed before any request completed'
    count, total = f.get('layers_offloaded'), f.get('layers_total')
    if count is not None and total is not None:
        text = f'{value(count)} of {value(total)} layers reported on GPU'
        host = f.get('host_model_buffer_mib')
        # Judged without the input tables that stay in host memory: every layer is on the GPU, but not every weight.
        if f.get('rise_basis') not in (None, 'weights') and isinstance(host, (int, float)):
            text += f', {host:.0f} MiB of weights in host memory'
        return text
    if f.get('placement') not in (None, 'unobserved'):
        return 'backend reported ' + _cell(f['placement']).replace('_', ' ')
    if f.get('verdict') == 'in_vram' and 'gpu_telemetry' in (f.get('evidence_basis') or []):
        return 'fit inferred from device memory, layer count unknown'
    return 'layer placement unknown'


def completion(r):
    obs = r['observation']
    if r['mode'] == 'projection':
        return 'no model call'
    return f"{obs['completed']}/{obs['observations']}" if obs['completed'] is not None else UNKNOWN


def status(r):
    failures = r['observation'].get('warmup_failures', 0)
    label = _cell(r['status'])
    if failures:
        label += f" ({failures} failed warmup{'s' if failures != 1 else ''})"
    return label


def checks(r):
    return _cell(task_scores.headline(r) or r['decisions'] or r['quality'] or 'unscored')


def workload(r):
    obs = r['observation']
    if r['mode'] == 'projection':
        return 'capacity estimates'
    if r.get('legal') and r['legal'].get('matters') is not None:
        return f"{value(r['legal']['matters'])} fictional matters"
    if obs['tasks'] is None:
        return UNKNOWN
    return f"{obs['tasks']} tasks × {span(obs['repeat_range'])} measured attempts"


def fit_rows(records, prefix):
    lines = ['| Model and runtime | Job status | Completed | Checks passed | Prompt tokens observed | Time until text appears (median s) | Placement evidence | Source |',
             '|---|---|---:|---:|---:|---:|---|---|']
    for r in records:
        obs = r['observation']
        name = _cell(r['model']) + ' · ' + _cell(PLATFORMS.get(r['harness'], r['harness']))
        lines.append(f"| {name} | {_cell(r['status'])} | {completion(r)} | {checks(r)} | {span(obs['prompt_range'])} | "
                     f"{value(obs['visible_s'])} | {placement(r)} | {sources(r, prefix, ('Report',))} |")
    return lines


def hardware_run_rows(records, report_prefix):
    """List every published job in a hardware/experiment group, including reruns."""
    experiment = records[0]['experiment']
    fit = experiment == FIT
    latency_label, latency_key = ('Wall time (median s)', 'wall_s') if experiment in ('decision-models', 'embedding-models', 'tool-use') else ('First text (median s)', 'visible_s')
    quality_label = 'Task quality' if experiment in task_scores.SUPPLEMENTS else 'Checks passed'
    columns = ['Model', 'Harness', 'Mode', 'Status', 'Workload', 'Completed', quality_label, latency_label]
    if fit:
        columns += ['Input / configured context (tokens)', 'Placement evidence']
    columns.append('Publication / job')
    lines = ['| ' + ' | '.join(columns) + ' |', '|' + '---|' * len(columns)]
    # collect() already orders newest first. Keep that order within a model/harness pair.
    for r in sorted(records, key=lambda job: (job['model'], job['harness'])):
        kind = r['class'] or ('fixture' if r['synthetic'] else None)
        mode = _cell(r['mode'])
        if kind and kind != r['mode']:
            mode += ' · ' + _cell(kind)
        obs = r['observation']
        cells = [_cell(r['model']), _cell(PLATFORMS.get(r['harness'], r['harness'])), mode, status(r),
                 workload(r), completion(r), checks(r), value(obs[latency_key])]
        if fit:
            cells += [f"{span(obs['prompt_range'])} / {value(r['context'])}", placement(r)]
        cells.append(f"[{_cell(r['created'])} · {_cell(r['job_id'])}]({report_prefix}{r['report']})")
        lines.append('| ' + ' | '.join(cells) + ' |')
    return lines


EXPERIMENTS = {
    'categorization': (
        'Categorization', 'Does the model assign the right labels?',
        'Exact accuracy checks the entire label set. Macro-F1 gives each class equal weight.'),
    'code-generation': (
        'Code generation', 'Does the program pass its hidden tests?',
        'Models in each size tier write Python functions for static checks and testing in isolated containers.'),
    'decision-models': (
        'Decision models', 'Which model should handle a request?',
        'Decision runs score the router’s choice. Live runs also assess the final answer, latency and cost.'),
    'embedding-models': (
        'Embedding models', 'Does a search return relevant passages near the top?',
        'The test scores the first ten results and measures query embedding time and indexing speed.'),
    'entity-recognition': (
        'Entity recognition', 'Does the model find every named entity and give it the right type?',
        'A mention counts only when its text and its type are right. Micro-F1 pools the mentions of all texts.'),
    'financial-analysis': (
        'Financial analysis', 'Does the model answer questions about a report’s tables and text correctly?',
        'The test covers numbers, yes-or-no answers, text answers and questions that the report cannot answer.'),
    'hardware-fit': (
        'Hardware fit', 'Can the model stay in GPU memory?',
        'The test checks placement, free GPU memory and answer quality at each input length tested.'),
    'legal-models': (
        'Legal models', 'Can the model draft a supported memo from fictional case files?',
        'Automated checks flag critical errors and citation problems for human review.'),
    'model-offloading': (
        'Model offloading', 'How well do models larger than GPU memory run?',
        'Compare answer quality, speed and memory use as the server splits weights between GPU and system RAM.'),
    'summarization': (
        'Summarization', 'Does the summary preserve key facts?',
        'Checks cover key phrases, citation IDs and length. Human review catches errors these checks can miss.'),
    'tool-use': (
        'Tool use', 'Does the model call the right tool and finish the task?',
        'Scripted tasks on simulated tools score the final state and the answer. Server protocol checks are reported apart from model scores.'),
    'transcription': (
        'Transcription', 'How accurately and quickly does the model transcribe speech?',
        'Compare word error rate and processing time relative to the recording length.'),
    'visual-analysis': (
        'Visual analysis', 'Can the model read images and follow a sequence of frames?',
        'The test scores complete answers, individual fields and response format separately.'),
}


def overview_status(records):
    """Summarize published coverage, keeping fixture-only profiles explicit."""
    if not records:
        return 'No experiment results have been published yet.'
    latest = records[0]  # collect() returns newest publication first
    reports = len({r['report'] for r in records})
    experiments = len({r['experiment'] for r in records})

    def counted(n, unit):
        return f"{n} {unit}{'s' if n != 1 else ''}"

    summary = (f"**Latest published results ({_cell(latest['date'])} UTC).** "
               f"The archive contains {counted(len(records), 'job')} across {counted(experiments, 'experiment')} "
               f"in {counted(reports, 'report')}. [Latest report](docs/results/{latest['report']})")
    coverage = []
    for hardware, name in (('raider-windows', 'Native Windows'), ('raider-wsl', 'WSL2'),
                           ('raider-ubuntu', 'Native Ubuntu')):
        jobs = [r for r in records if r['hardware'] == hardware]
        if jobs:
            unit = 'synthetic fixture' if all(r['synthetic'] for r in jobs) else 'job'
            coverage.append(f"[{name} ({counted(len(jobs), unit)})](#runs-{hardware})")
    if coverage:
        summary += '\n\n**Raider coverage** · ' + ' · '.join(coverage)
    return summary


def experiment_guide(records):
    lines = ['| Experiment | Summary | Published jobs | Rankings |', '|---|---|---|---|']
    counts = defaultdict(Counter)
    for r in records:
        kind = r['class'] or ('fixture' if r['synthetic'] else r['mode'] if r['mode'] in ('projection', 'replay') else 'run')
        counts[r['experiment']][kind] += 1
    labels = {'measured': 'measured run', 'score-only': 'rescore', 'legacy': 'legacy job', 'invalid': 'invalid job'}
    for key, (name, question, summary) in sorted(EXPERIMENTS.items(), key=lambda item: item[1][0].casefold()):
        runs = counts[key]
        evidence = ', '.join(f'{n} {labels.get(kind, kind)}' + ('s' if n != 1 else '') for kind, n in sorted(runs.items()))
        if runs:
            evidence = f'[{evidence}](docs/results/index/experiment/{key}.md)'
        lines.append(f'| [{name}](experiments/{key}/README.md) | {question} {summary} | {evidence or "No published jobs"} | '
                     f'[Top 5](docs/RANKINGS.md#{key}) |')
    return '\n'.join(lines)


def review_notice(records, index):
    lines = []
    pending = [r for r in records if any('all_pass_reviewed' in (row.get('metrics') or {}) for row in r['legal_rows'])
               and r['legal'].get('review_required') and not r['legal'].get('reviewer_fingerprint')]
    if pending:
        lines += ['', f"**Human review is pending** in {len(pending)} published legal jobs on fictional matters. "
                  f"See the [review denominators]({detail(pending[0], index)}#legal-evaluation)."]
    return lines


def coverage_map(records):
    """Keep the entry page proportional to experiments and profiles, including empty cells."""
    if not records:
        return 'No published jobs yet.'
    index = 'docs/results/index/'
    groups = pairs(records)
    hosts = sorted({r['hardware'] for r in records})
    columns = [f'<a id="runs-{slug(h)}"></a>[{_cell(h)}]({index}hardware/{slug(h)}.md)' for h in hosts]
    lines = [
        '### What ran on this hardware?', '',
        'Choose an experiment for its **top five**, or a cell for the settings and reports on that host. '
        'Fractions count **successful model jobs / attempted model jobs**, including reruns. '
        'Success means the job ran. Check the task scores before choosing a setup. '
        'The parentheses after a fraction give the cause of each failed job, by its measured requests: `cap` for replies cut '
        'at the output cap (invalid, finish reason `length`), `invalid` for complete replies in the wrong format, `cap+invalid` '
        'for both, `errors` for at least one request that ended in an error or is missing, and `other` for a job whose published '
        'request rows show no cause: it failed outside its measured requests, or its report publishes no request rows. '
        'Each failed job counts once, and one with a request error counts under `errors` '
        'whatever its other replies were. '
        'A dash means no publication. Other evidence is counted separately.', '',
        '| Experiment | ' + ' | '.join(columns) + ' |', '|---|' + '---|' * len(hosts)]
    for exp in sorted(EXPERIMENTS.keys() | {r['experiment'] for r in records}):
        cells = [f'[{EXPERIMENTS[exp][0]}](docs/RANKINGS.md#{exp})' if exp in EXPERIMENTS else _cell(exp)]
        for host in hosts:
            jobs = groups.get((exp, host))
            if not jobs:
                cells.append('—')
                continue
            other = Counter()
            runs = passed = 0
            attempted = []
            for job in jobs:
                kind = job['class'] or ('fixture' if job['synthetic'] else job['mode'])
                if kind in ('projection', 'replay', 'fixture', 'score-only', 'legacy', 'invalid'):
                    other['rescore' if kind == 'score-only' else kind] += 1
                else:
                    runs += 1
                    passed += job['status'] == 'succeeded'
                    attempted.append(job)
            causes = failure_causes(attempted)
            why = ' (' + ' · '.join(f'{n} {CAUSE_WORDS[cause]}' for cause, n in causes.items()) + ')' if causes else ''
            parts = [f'{passed}/{runs}{why}'] if runs else []
            parts.extend(f"{n} {kind}" + ('s' if n != 1 else '') for kind, n in sorted(other.items()))
            anchor = f'runs-{slug(host)}-{slug(exp)}'
            cells.append(f'<a id="{anchor}"></a>[{" · ".join(parts)}]({detail(jobs[0], index)})')
        lines.append('| ' + ' | '.join(cells) + ' |')
    lines += review_notice(records, index)
    lines += ['', '[Every job, including failures](docs/results/README.md#what-ran-on-this-hardware) · '
              '[Evidence and reproduction](docs/results/index/recommended/README.md) · '
              '[Browse by model or server](docs/results/index/README.md)']
    return '\n'.join(lines)


def highlights(records, index, report_prefix):
    lines = ['### What ran on this hardware?', '']
    if not records:
        return '\n'.join(lines + ['No published jobs yet.'])
    by_hardware = defaultdict(lambda: defaultdict(list))
    for r in records:
        by_hardware[r['hardware']][r['experiment']].append(r)
    lines += ['Every published job appears once below, grouped by hardware configuration and experiment. '
              'Within each experiment, find the model and harness alphabetically, then its runs newest first. '
              'Expand an experiment to see every model, harness and job, including failed runs. Each job links to its source report.', '',
              'Jump to ' + ' · '.join(f'[{_cell(h)}](#runs-{slug(h)})' for h in by_hardware) + '.', '']
    lines += ['| Experiment and hardware | Evidence available | Read the runs |', '|---|---|---|']
    for (experiment, hardware), group in pairs(records).items():
        mode_labels = {'measured': 'model run', 'category-smoke': 'model run', 'decision': 'model run',
                       'livebench': 'LiveBench job', 'live': 'live routing job', 'matched-performance': 'performance job',
                       'replay': 'replay job', 'projection': 'projection'}
        counts = Counter(r['class'] or ('fixture' if r['synthetic'] else mode_labels.get(r['mode'], 'job')) for r in group)
        names = {'measured': 'measured model run', 'score-only': 'rescore'}
        state = ', '.join(f'{n} {_cell(names.get(k, k))}' + ('s' if n != 1 else '') for k, n in sorted(counts.items()))
        failed = sum(r['status'] == 'failed' for r in group)
        causes = ', '.join(f'{n} {COUNT_LABELS[cause]}' for cause, n in failure_causes(group).items())
        state += f" ({failed} failed{': ' + causes if causes else ''})" if failed else ''
        anchor = f"runs-{slug(hardware)}-{slug(experiment)}"
        lines.append(f"| [{_cell(experiment)} · {_cell(hardware)}](#{anchor}) | {state} | [Evidence and reproduction]({detail(group[0], index)}) |")
    lines += review_notice(records, index)
    if any(r['hardware'] == 'raider-ubuntu' and r['synthetic'] for r in records) and all(
            r['synthetic'] or r['mode'] == 'projection' for r in records if r['hardware'] == 'raider-ubuntu'):
        lines += ['', 'Native Ubuntu on the Raider has fixture coverage only. A measured result there is still open.']
    for hardware, experiments in by_hardware.items():
        jobs = [r for group in experiments.values() for r in group]
        systems = sorted({r['os'] for r in jobs if r['os']})
        gpus = sorted({value(r['gpu']['name']) + (f" ({value(r['gpu']['vram_gib'])} GiB)" if r['gpu'].get('vram_gib') is not None else '')
                       for r in jobs if r['gpu'].get('name')})
        lines += ['', f'<a id="runs-{slug(hardware)}"></a>', '', f'#### {_cell(hardware)}', '',
                  ' · '.join([f"{len(jobs)} published job" + ('s' if len(jobs) != 1 else ''),
                              *(_cell(os_id) for os_id in systems), *gpus])]
        for experiment, group in sorted(experiments.items()):
            lines += ['', f'<a id="runs-{slug(hardware)}-{slug(experiment)}"></a>', '', f'##### {_cell(experiment)}', '',
                      f'<details><summary>Show all {len(group)} published jobs</summary>', '',
                      *hardware_run_rows(group, report_prefix), '', '</details>', '',
                      f'[Run settings and experiment details]({detail(group[0], index)}).']
    lines += ['', f'[Browse by model, date or runtime]({index}README.md) · [US model results]({index}origin/us.md).']
    return '\n'.join(lines)


def pairs(records):
    groups = defaultdict(list)
    for r in records:
        groups[(r['experiment'], r['hardware'])].append(r)
    return groups


def matched_section(records):
    groups = matched(records)
    lines = ['## Matched model comparisons', '',
             'A group changes the model package within one publication on one hardware configuration and runtime. '
             'The suite hashes, exact prompts, measured repetitions, scorer code and recorded request settings must match. '
             'The package includes its tokenizer and template. Failed jobs and runs with incomplete controls remain in the run history.', '']
    if not groups:
        return lines + ['No two successful model packages have complete matching controls in these bundles.']
    lines += ['Times are descriptive. Host paging, model-specific defaults, cache reuse and independent sessions can be unobserved. '
              'Each row shows this run’s observed median among completed requests. Repeated prompts on one host do not establish '
              'uncertainty across machines or general model quality. The downloadable manifest contains each full comparison key and its inputs.']
    for key, group in groups.items():
        r = group[0]
        lines += ['', f"### {_cell(r['harness'])} · {_cell(r['date'])} · {key[:12]}", '',
                  f"Fixed workload and settings include {workload(r)}, protocol {value(r['protocol'])}, "
                  f"mode {value(r['mode'])} and hardware {value(r['hardware'])}. Backend version: {value(r['backend_version'])}. "
                  f"Comparison question: {_cell(r['controls']['question'])}.",
                  '', '| Model package | Completed | Checks passed | Wall time (median s) | Time until text appears (median s) | Backend decode (median tok/s) |',
                  '|---|---:|---:|---:|---:|---:|']
        for r in group:
            o = r['observation']
            lines.append(f"| {_cell(r['model'])} | {completion(r)} | {checks(r)} | {value(o['wall_s'])} | "
                         f"{value(o['visible_s'])} | {value(o['decode_tps'])} |")
        baseline = group[0]
        base_times = baseline['observation']['task_wall_medians']
        if base_times:
            lines += ['', f"Paired wall-time differences use {_cell(baseline['model'])} as the alphabetically first reference. "
                      'For each identical prompt, subtract the reference median from the other model’s median. '
                      'The range spans the observed prompts. Negative values mean a shorter wait.', '',
                      '| Model package | Paired prompts | Median difference (s) | Observed range (s) |',
                      '|---|---:|---:|---:|']
            for other in group[1:]:
                times = other['observation']['task_wall_medians']
                delta = [other_t - base_times[task] for task, other_t in times.items() if task in base_times]
                lines.append(f"| {_cell(other['model'])} | {len(delta)} | {value(median(delta) if delta else None)} | {span(delta)} |")
    return lines


def legal_section(records):
    lines = ['## Legal evaluation', '', 'The unit is a fictional matter within one arm. Rates and denominators come from the public '
             'cohort summaries. Each stage has its own eligible matters. A missing review has no reviewed score.', '',
             '| Run / class | Arm | Exact-version recall (mean, n) | Citations resolve (rate, n) | All deterministic checks (rate, n) | Human-reviewed all-pass (rate, n) |',
             '|---|---|---|---|---|---|']
    for r in records:
        for cohort in r['legal_rows']:
            metrics = cohort.get('metrics') or {}
            def measure(key):
                v = metrics.get(key) or {}
                if not v.get('n'):
                    return ('pending, n=0' if key == 'all_pass_reviewed' and key in metrics and r['legal'].get('review_required')
                            and not r['legal'].get('reviewer_fingerprint') else 'unavailable')
                return f"{value(v.get('value'))}, n={value(v['n'])}"
            cells = [measure(k) for k in ('retrieval.exact_version_recall', 'criterion.citations_resolve',
                                          'all_pass_deterministic', 'all_pass_reviewed')]
            lines.append(f"| {_cell(r['date'])} {_cell(r['mode'])} ({_cell(r['class'])}) | {_cell(cohort.get('arm'))} | " + ' | '.join(cells) + ' |')
    return lines


def fit_memory(records):
    lines = ['## Memory at the tested prompts', '', 'Device-wide memory includes other processes. The reserve is the minimum '
             'free memory the experiment requests. Each peak covers the whole job, across prompt lengths.', '',
             '| Date / model / runtime | Prompt tokens observed | Context window requested (tokens) | Peak used / total (MiB) | Reserve (MiB) | Fit verdict |',
             '|---|---:|---:|---:|---:|---|']
    for r in records:
        f = r['observation']['fit']
        if r['mode'] == 'projection':
            continue
        lines.append(f"| {_cell(r['date'])} · {_cell(r['model'])} · {_cell(r['harness'])} | {span(r['observation']['prompt_range'])} | "
                     f"{value(r['context'])} | {value(f.get('peak_used_mib'))} / {value(f.get('total_mib'))} | "
                     f"{value(f.get('reserve_mib'))} | {value(f.get('verdict'))} |")
    return lines


def fit_chart(records, path):
    """A job-level peak cannot be assigned to a particular prompt. Plot the observed range against job headroom."""
    points = []
    for r in records:
        f, prompt = r['observation']['fit'], r['observation']['prompt_range']
        if (r['status'] == 'succeeded' and not r['synthetic'] and prompt and
                all(isinstance(f.get(k), (int, float)) for k in ('total_mib', 'reserve_mib', 'peak_used_mib'))):
            points.append((prompt, (f['total_mib'] - f['peak_used_mib']) / 1024, f['reserve_mib'] / 1024,
                           bool(f.get('layers_total') and f.get('layers_offloaded') is not None)))
    if not points:
        return False
    from . import charts
    if not charts.available():
        return False
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    fig, ax = plt.subplots(figsize=(7.5, 3.8), layout='constrained')
    for known, marker, color, label in ((True, 'o', '#23537d', 'Layer count recorded'), (False, '^', '#9b5817', 'Layer count unknown')):
        values = [p for p in points if p[3] == known]
        if values:
            for (lo, hi), left, _, _ in values:
                ax.plot([lo, hi], [left, left], color=color, alpha=.65)
            ax.scatter([p[0][1] for p in values], [p[1] for p in values], marker=marker, color=color, label=label)
    for reserve in sorted({p[2] for p in points}):
        ax.axhline(reserve, color='#444', linestyle='--', label=f'Reserve {reserve:g} GiB')
    ax.set(xlabel='Observed prompt length range (tokens)', ylabel='GPU memory free at job peak (GiB)',
           title=f'Memory headroom across {len(points)} measured jobs')
    ax.legend(fontsize=8)
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(path, dpi=150, metadata={'Software': 'llm-eval'})
    plt.close(fig)
    return True


def example(records, prefix):
    measured = next((r for r in records if not r['synthetic'] and r['class'] is None and r['mode'] != 'projection' and
                     r['status'] == 'succeeded' and r['observation']['tasks']), None)
    if not measured:
        if all(r['synthetic'] for r in records):
            return ['These runs exercised a synthetic fixture. A measured model run on this configuration is still open.']
        return []
    r, o = measured, measured['observation']
    if r['experiment'] in task_scores.SUPPLEMENTS:
        return [f"**One recent run** · {_cell(r['date'])} · {_cell(r['model'])} on {_cell(r['harness'])}. "
                f"{workload(r)}. {completion(r)} measured requests completed. {checks(r)}.", '', sources(r, prefix)]
    lines = [f"**One recent run** · {_cell(r['date'])} · {_cell(r['model'])} on {_cell(r['harness'])}. "
             f"{workload(r)}. {completion(r)} requests completed and {checks(r)} checks passed."]
    if r['mode'] == 'decision':
        lines += ['', 'Each check asks whether the router selected the expected label. The timing covers the decision. '
                  'Downstream answer quality and end-to-end generation cost require a different experiment.']
    elif r['mode'] == 'category-smoke':
        lines += ['', f"The median time until text appeared was {value(o['visible_s'])} s. The observed prompts used "
                  f"{span(o['prompt_range'])} tokens and the outputs used {span(o['output_range'])} tokens. "
                  'The deterministic checks cover the short answers in this workload.']
    if r['mode'] == 'category-smoke':
        lines += ['', f"Requested context {value(r['context'])} tokens, output cap {value(r['output_cap'])} tokens. "
                  f"Requested GPU layers {value(r['launch'].get('gpu_layers'))}, GPU share {value(r['launch'].get('gpu_offload'))}. "
                  f"Observed placement: {placement(r)}."]
    return lines + ['', sources(r, prefix)]


def speech_evidence(records, directory, page_dir):
    from . import charts
    from .evidence import number
    groups = defaultdict(list)
    for r in records:
        if r.get('audio_workload'):
            row = r['task_scores'][0]
            wer = ((row.get('corpus') or {}).get('words') or {}).get('rate')
            rtf = (row.get('timing') or {}).get('rtf')
            if number(wer) and number(rtf) and rtf > 0:
                groups[r['audio_workload']].append(r)
    lines = []
    for key, group in sorted(groups.items()):
        if len(group) < 2:
            continue
        group.sort(key=lambda r: r['task_scores'][0]['corpus']['words']['rate'])
        first = group[0]['task_scores'][0]
        lines += ['', f"### Same {value(first.get('planned_tasks'))} clips · {len(group)} measured jobs", '',
                  'Word-error rate (WER) counts word edits per reference word. Real-time factor (RTF) is processing '
                  'seconds per second of audio. Lower values are better for both. Jobs below share the scored clips, '
                  'reference hashes, suite, normalization and planned request count. Each row describes its complete pipeline.', '',
                  '| Model and runtime | Word errors / reference words | WER | RTF | Source |', '|---|---:|---:|---:|---|']
        for r in group:
            row = r['task_scores'][0]
            words = row['corpus']['words']
            lines.append(f"| {_cell(r['model'])} · {_cell(r['harness'])} | {value(words.get('errors'))}/{value(words.get('reference'))} "
                         f"| {task_scores.percent(words['rate'])} | {row['timing']['rtf']:.3f} | {sources(r, '../../../', ('Report',))} |")
        image = directory / f"transcription-{slug(group[0]['hardware'])}-{key[:12]}.png"
        if charts.speech_tradeoff(group, image):
            relative = Path(os.path.relpath(image, page_dir)).as_posix()
            lines += ['', f'![Word-error rate versus real-time factor for the pipelines in the preceding table.]({relative})']
        lines += ['', 'Use fresh speakers and recordings to assess whether small error differences generalize.']
    return lines


def page(records, chart, speech=()):
    r = records[0]
    base = '../../../'
    docs = '../../../../'
    lines = [f"# {_cell(r['experiment'])} on {_cell(r['hardware'])}", '',
             '[Setup evidence](../README.md) · [Results index](../../README.md)']
    if r['experiment'] == FIT:
        lines += ['', '## Can the model run here?', ''] + fit_rows([v for v in records if v['mode'] != 'projection'], base)
        lines += ['', *fit_memory(records)]
        if chart:
            lines += ['', f'![Free GPU memory at the sampled job peak across the short prompt ranges listed above.]({chart})']
    elif speech:
        lines += list(speech)
    elif r['experiment'] != 'legal-models':
        lines += ['', *example(records, base)]
    if any(v['legal_rows'] for v in records):
        lines += ['', *legal_section(records)]
    if any(v['ranked'] and not v['synthetic'] for v in records):
        lines += ['', *matched_section(records)]
    lines += ['', '## Reproduce a run', '',
              'Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, '
              'input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. '
              'Some older bundles omit artifacts or runtime details. Local paths have been removed.',
              '', f"[Read the reproduction recipe]({docs}REPRODUCE.md) · [Download the comparison manifest]({slug(r['experiment'])}.json).",
              ]
    bundle = 'docs/results/' + r['report'].rsplit('/', 1)[0]
    if re.fullmatch(r'[\w./-]+', bundle) and re.fullmatch(r'[\w.-]+', r['job_id']):
        lines += ['', f"For the newest listed job ({_cell(r['case'])}) run this from the repository root.", '',
                  '```sh', f"llm-eval result-inputs --input {bundle} --job {r['job_id']}", '```']
    commands = []
    for job in records[1:]:
        location = 'docs/results/' + job['report'].rsplit('/', 1)[0]
        if re.fullmatch(r'[\w./-]+', location) and re.fullmatch(r'[\w.-]+', job['job_id']):
            commands += [f"{_cell(job['date'])} · {_cell(job['model'])} · {_cell(job['harness'])}", '',
                         '```sh', f"llm-eval result-inputs --input {location} --job {job['job_id']}", '```', '']
    if commands:
        lines += ['', '<details><summary>Copy the input command for another job</summary>', '', *commands, '</details>']
    lines += ['', '## Run history', '', 'One row per published job, newest first. A completed request can still fail its check. '
              'Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. '
              'Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.', '',
              f"| Date | Model / runtime | Mode and status | Actual workload | Completed | {'Task quality' if r['experiment'] in task_scores.SUPPLEMENTS else 'Checks passed'} | Median wall s | First visible text s | Backend decode tok/s | Evidence |",
              '|---|---|---|---|---:|---:|---:|---:|---:|---|']
    for v in records:
        o = v['observation']
        kind = v['class'] or ('fixture' if v['synthetic'] else v['mode'])
        lines.append(f"| {_cell(v['date'])} | {_cell(v['model'])} · {_cell(v['harness'])} | {_cell(kind)} · {status(v)} | "
                     f"{workload(v)} | {completion(v)} | {checks(v)} | {value(o['wall_s'])} | {value(o['visible_s'])} | "
                     f"{value(o['decode_tps'])} | {sources(v, base, ('Report', 'Config', 'Manifest', 'CSV', 'Raw', 'Cohorts'))} |")
    return '\n'.join(lines) + '\n'


def manifest(records):
    return {'schema_version': 1, 'comparison_unit': 'model package within a single publication, workload and named runtime',
            'matched_groups': {key: {'controls': group[0]['controls'], 'job_ids': [r['job_id'] for r in group]}
                               for key, group in matched(records).items()},
            'jobs': [{'job_id': r['job_id'], 'report': r['report'], 'case': r['case'], 'model': r['model'], 'runtime': r['harness'],
                      'precision': r['precision'], 'ladder': r['ladder'],
                      'status': r['status'], 'code_revision': r['revision'], 'config_sha256': r['config_sha256'],
                      'artifact_sha256': r['observation']['artifacts'], 'router_revision': r['model_revision'],
                      'suite_sha256': r['observation']['suites'], 'observed_prompt_tokens': r['observation']['prompt_range'],
                      'observed_output_tokens': r['observation']['output_range'], 'cohort_digests': r['cohorts'],
                      'candidate_comparison_sha256': r['comparison']} for r in records]}


def write_evidence(root, records, index):
    directory = index / 'recommended'
    directory.mkdir(exist_ok=True)
    chart_dir = root / CHARTS
    if chart_dir.exists():
        shutil.rmtree(chart_dir)
    lines = ['# Setup evidence by hardware and experiment', '', '[Results index](../README.md)', '',
             '| Experiment | Hardware | Published jobs | Matched groups | Evidence |', '|---|---|---:|---:|---|']
    for (experiment, hardware), group in pairs(records).items():
        path = directory / slug(hardware) / (slug(experiment) + '.md')
        path.parent.mkdir(parents=True, exist_ok=True)
        chart = None
        if experiment == FIT:
            image = chart_dir / f'{slug(experiment)}-{slug(hardware)}.png'
            if fit_chart(group, image):
                chart = Path(os.path.relpath(image, path.parent)).as_posix()
        speech = speech_evidence(group, chart_dir, path.parent) if experiment == 'transcription' else []
        path.write_text(page(group, chart, speech), encoding='utf-8', newline='\n')
        path.with_suffix('.json').write_text(json.dumps(manifest(group), indent=2, sort_keys=True) + '\n', encoding='utf-8', newline='\n')
        lines.append(f"| {_link('experiment', experiment, '../')} | {_link('hardware', hardware, '../')} | {len(group)} | "
                     f"{len(matched(group))} | [Results and reproduction]({path.relative_to(directory).as_posix()}) |")
    (directory / 'README.md').write_text('\n'.join(lines) + '\n', encoding='utf-8', newline='\n')
    origin = index / 'origin'
    origin.mkdir()
    (origin / 'us.md').write_text('# US model results\n\n[Results index](../README.md)\n\n'
        'Includes models with a recorded US developer and US developers for all base models. Runs are ordered by date.\n\n'
        + table([r for r in records if us_model(r)], '../', '../../') + '\n', encoding='utf-8', newline='\n')
