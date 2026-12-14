"""Render the visual reader guide from the dated public archive and original frames."""
import gzip
import hashlib
import json
import sys
from statistics import mean
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from llm_eval.reporting.index import PLATFORMS, collect
from llm_eval.reporting.rankings import cohorts, top_five

OUT = ROOT / 'diagrams/reader-guide'
CUTOFF = '2026-12-03'
NAVY = '#193847'
TEAL = '#006865'
MUTED = '#415E6A'
CREAM = '#F8F4EC'
COLUMNS = {'counting': 'Count', 'spatial': 'Position', 'chart': 'Chart', 'ocr': 'Read text', 'sequence': 'Sequence'}


def replace_section(text, name, lines):
    begin, end = f'<!-- {name}:start -->', f'<!-- {name}:end -->'
    if text.count(begin) != 1 or text.count(end) != 1:
        raise ValueError(f'Expected one marker pair for {name}')
    before, rest = text.split(begin)
    _, after = rest.split(end)
    return before + begin + '\n\n' + '\n'.join(lines) + '\n\n' + end + after


def deadline_example(records):
    """Count timely passes, retaining late and incorrect replies in the denominator."""
    source = 'hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/README.md'
    raw = Path(source).parent / 'raw/measurements.jsonl.gz'
    jobs = {r['job_id']: r['harness'] for r in records if r['report'] == source
            and r['model'] == 'gpt-oss-20b-mxfp4'}
    observed = {name: [] for name in ('ollama', 'lmstudio', 'koboldcpp')}
    with gzip.open(ROOT / 'docs/results' / raw, 'rt', encoding='utf-8') as f:
        for line in f:
            row = json.loads(line)
            if row['record_type'] != 'request' or not row['latest_attempt'] or row['job_id'] not in jobs:
                continue
            data = row['data']
            if not data['warmup']:
                observed[jobs[row['job_id']]].append(data)
    counts = {}
    for server, replies in observed.items():
        if len(replies) != 27 or len({r['task_id'] for r in replies}) != 9:
            raise ValueError(f'Unexpected hardware-fit workload for {server}')
        counts[server] = [sum(r['quality_pass'] and r['client_request_wall_s'] <= limit for r in replies)
                          for limit in (1, 2, float('inf'))]

    fig, ax = plt.subplots(figsize=(10, 5.25))
    fig.subplots_adjust(.075, .18, .97, .71)
    fig.text(.04, .90, 'A second of waiting changes the leader', size=20, weight='bold', color=NAVY)
    fig.text(.04, .82, 'Correct responses out of 27   /   GPT-OSS-20B MXFP4   /   Raider, native Windows',
             size=11.5, color=MUTED)
    table = ['| Server | Within 1 s | Within 2 s | Any time |', '|---|---:|---:|---:|']
    for offset, ((server, values), color) in enumerate(zip(counts.items(), (TEAL, '#3F5E9E', '#94501D'))):
        bars = ax.bar([i + (offset-1)*.24 for i in range(3)], values, .215, color=color, label=PLATFORMS[server])
        ax.bar_label(bars, padding=3, weight='bold', color=NAVY, size=12)
        table.append('| ' + PLATFORMS[server] + ' | ' + ' | '.join(f'{n}/27' for n in values) + ' |')
    ax.set(ylim=(0, 27), yticks=[0, 9, 18, 27])
    ax.set_xticks([0, 1, 2], ['Within 1 second', 'Within 2 seconds', 'No deadline'], weight='bold')
    ax.set_axisbelow(True)
    ax.grid(axis='y', color='#D8E3E7')
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, pad=7, colors=NAVY, labelsize=11)
    ax.legend(loc='lower left', bbox_to_anchor=(0, 1.005), ncol=3, frameon=False, fontsize=11, borderaxespad=0)
    fig.text(.04, .035, '9 short prompts × 3 repetitions per server. Warmups excluded. December 4, 2026.',
             color=MUTED, size=10.5)
    fig.savefig(OUT / 'correct-by-deadline.png', dpi=145, metadata={'Software': 'llm-eval'})
    plt.close(fig)
    return table + ['', f'[Report](results/{source}) · [Raw requests](results/{raw.as_posix()})']


def retrieval_example(records):
    """Use the published ranking policy on a dated collection of complete comparisons."""
    runs = [r for r in records if r['date'] <= '2026-12-10' and r['hardware'] == 'raider-windows'
            and r['os'] == 'windows-11-native' and r['experiment'] == 'embedding-models' and r['context'] == 8192]
    groups = {next(iter(g.values())).workload: g for g in cohorts(runs)}
    ordered = [groups[key] for key in ('embedding-original-v1', 'legal-summarization-test', 'scifact-test')]
    common = set.intersection(*(set(group) for group in ordered))
    common = {key for key in common if len({g[key].job['model_key'] for g in ordered}) == 1}
    if len(common) != 21:
        raise ValueError('The dated embedding comparison has changed. Review the worked example.')
    complete = [{key: group[key] for key in common} for group in ordered]
    examples = []
    for subset in [[group] for group in complete] + [complete]:
        winner = top_five('embedding-models', subset)[0][1][0].job
        pair = winner['model'], winner['harness']
        examples.append([group[pair] for group in complete])
    fig, ax = plt.subplots(figsize=(10, 5.45))
    fig.subplots_adjust(0, 0, 1, 1)
    ax.set(xlim=(0, 10), ylim=(0, 5.45))
    ax.axis('off')
    ax.text(.29, 4.94, 'Which collection looks like your search traffic?', size=19, weight='bold', color=NAVY)
    ax.text(.3, 4.57, 'nDCG@10   /   Higher is better   /   Raider, native Windows   /   8,192 tokens',
            size=11, color=MUTED)
    ax.text(.29, 3.91, 'Model and server', color=MUTED, size=11, weight='bold')
    for i, label in enumerate(['Original\n24 queries', 'Legal\n284 queries', 'SciFact\n300 queries', 'Equal mean\n3 suites']):
        ax.text(4.47 + 1.50*i, 4.02, label, ha='center', va='center', size=10.5, color=MUTED, weight='bold')
    table = ['| Model and server | Original | Legal | SciFact | Equal mean |', '|---|---:|---:|---:|---:|']
    for i, group in enumerate(examples):
        job = group[0].job
        y = 3.32 - i*.75
        name = job['model']
        server = PLATFORMS[job['harness']]
        ax.text(.3, y+.055, name, fontsize=11.2, weight='bold', color=NAVY)
        ax.text(.3, y-.19, server, fontsize=10.5, color=MUTED)
        values = [r.quality for r in group]
        values.append(mean(values))
        cells = [f"[{r.quality:.2%}](results/{r.job['report']} \"Job {r.job['job_id']}\")" for r in group]
        cells.append(f'{values[-1]:.2%}')
        cells[i] = '**' + cells[i] + '**'
        table.append(f'| {name} · {server} | ' + ' | '.join(cells) + ' |')
        for j, score in enumerate(values):
            x = 4.47 + j*1.50
            ax.add_patch(Rectangle((x-.73, y-.30), 1.45, .66, facecolor=TEAL if i == j else '#E8F1F4'))
            ax.text(x, y+.02, f'{score:.2%}', ha='center', va='center', fontsize=12,
                    color='white' if i == j else NAVY, weight='bold' if i == j else 'normal')
    ax.text(.3, .33, 'Highlighted cells mark the first pair in each column among 21 complete pairs. December 10, 2026.',
            size=10.4, color=MUTED)
    fig.savefig(OUT / 'retrieval-by-collection.png', dpi=145, metadata={'Software': 'llm-eval'})
    plt.close(fig)
    return table


def path_diagram():
    fig, ax = plt.subplots(figsize=(10, 5.3))
    fig.subplots_adjust(0, 0, 1, 1)
    ax.set(xlim=(0, 10), ylim=(0, 5.3))
    ax.axis('off')

    def node(x, y, w, title, description, fill):
        ax.add_patch(FancyBboxPatch((x, y), w, .73, boxstyle='round,pad=.03,rounding_size=.09',
                                    facecolor=fill, edgecolor='#9DB4B7', linewidth=1))
        ax.text(x + .14, y + .46, title, color=NAVY, fontsize=12.2, weight='bold', va='center')
        ax.text(x + .14, y + .19, description, color=MUTED, fontsize=9.6, va='center')

    def arrow(start, end):
        ax.annotate('', xy=end, xytext=start, arrowprops={'arrowstyle': '-|>', 'color': TEAL, 'lw': 1.6})

    ax.text(.22, 4.92, 'Choose a path through the evaluation', fontsize=20, weight='bold', color=NAVY)
    ax.text(.22, 4.60, 'A software check and a hardware decision need different evidence.', fontsize=11, color=MUTED)
    node(.25, 3.45, 3.75, 'Try the workflow', 'Use a fixture or capacity projection.', CREAM)
    node(.25, 2.19, 3.75, 'Inspect the report', 'Check expected outputs and file integrity.', CREAM)
    arrow((2.12, 3.4), (2.12, 2.97))
    node(4.7, 3.45, 4.95, 'Choose a setup for my machine', 'Fix the hardware, workload and quality target.', '#ECF5F2')
    node(4.7, 2.19, 4.95, 'Compare answers on the same items', 'Count failures and independent sources.', '#ECF5F2')
    arrow((7.14, 3.4), (7.14, 2.97))
    arrow((5.45, 2.14), (1.92, 1.04))
    arrow((6.9, 2.14), (5.05, 1.04))
    arrow((8.24, 2.14), (8.36, 1.04))
    node(.25, .26, 2.99, 'Misses the target', 'Record the failed criterion.', '#F8E7CA')
    node(3.5, .26, 2.99, 'Evidence is inconclusive', 'Test new independent items.', CREAM)
    node(6.75, .26, 2.89, 'Meets the target', 'Compare speed on this host.', '#D6ECE6')
    fig.savefig(OUT / 'choose-a-path.png', dpi=145, metadata={'Software': 'llm-eval'})
    plt.close(fig)


def fixture_sequence():
    directory = ROOT / 'experiments/visual-analysis/workloads'
    suite = json.loads((directory / 'original-v1.json').read_text(encoding='utf-8'))
    task = next(t for t in suite['tasks'] if t['id'] == 'sequence-a')
    frames = []
    times = []
    for entry in task['frames']:
        path = directory / entry['file']
        if hashlib.sha256(path.read_bytes()).hexdigest() != entry['sha256']:
            raise ValueError(f'Fixture checksum mismatch for {path.name}')
        with Image.open(path) as source:
            frames.append(source.convert('RGB'))
        times.append(entry['timestamp_ms'])
    if len(times) < 2 or any(a >= b for a, b in zip(times, times[1:])):
        raise ValueError('Expected at least two increasing timestamps')
    intervals = [b - a for a, b in zip(times, times[1:])]
    # Single play. Hold the last sample for one interval to make its end position legible.
    frames[0].save(OUT / 'sequence-a.gif', save_all=True, append_images=frames[1:],
                   duration=intervals + [intervals[-1]], disposal=2)
    fig, axes = plt.subplots(1, len(frames), figsize=(9.6, 2.65))
    fig.subplots_adjust(left=.02, right=.98, bottom=.04, top=.85, wspace=.07)
    for i, (ax, frame, timestamp) in enumerate(zip(axes, frames, times), 1):
        ax.imshow(frame, interpolation='nearest')
        ax.set_title(f'Frame {i}   ·   {timestamp:,} ms', fontsize=11, color=NAVY)
        ax.set_axis_off()
    fig.savefig(OUT / 'sequence-a.png', dpi=145, metadata={'Software': 'llm-eval'})
    plt.close(fig)


def visual_results(records):
    rows = []
    for r in records:
        if r['experiment'] != 'visual-analysis' or r['hardware'] != 'raider-windows' or r['harness'] != 'ollama' or r['synthetic']:
            continue
        folder = ROOT / 'docs/results' / Path(r['report']).parent
        scores = json.loads((folder / 'visual-analysis-summary.json').read_text(encoding='utf-8'))
        result = next(s for s in scores if s['job_id'] == r['job_id'] and s['benchmark'] == 'original-visual-smoke-v1')
        job = next(j for j in json.loads((folder / 'resolved-config.json').read_text(encoding='utf-8'))['jobs']
                   if j['job_id'] == r['job_id'])
        cfg = job['parameters']['config']
        mode = 'JSON' if (cfg.get('request_options') or {}).get('format') == 'json' else 'Default'
        cells = {}
        for item in result['per_category']:
            if item['unique_tasks'] != 1:
                raise ValueError('This example displays one discrete outcome per task')
            if item['first_request_status'] != {'ok': 1}:
                status = 'No score'
            elif item['task_accuracy'] == 1:
                status = 'Exact'
            elif item['format_valid_rate'] == 1:
                status = 'Wrong value'
            else:
                status = 'Invalid format'
            cells[item['category']] = status
        if cells.keys() != COLUMNS.keys():
            raise ValueError('Unrecognized visual fixture composition')
        rows.append((cfg['served_model'], mode, r['report'], r['job_id'], [cells[k] for k in COLUMNS]))
    return sorted(rows)


def draw_results(rows):
    fig, ax = plt.subplots(figsize=(11.6, 1.65 + .46 * len(rows)))
    fig.subplots_adjust(0, 0, 1, 1)
    ax.set_xlim(0, 11.6)
    ax.set_ylim(len(rows) + 2.65, 0)
    ax.axis('off')
    ax.text(.18, .64, 'What each visual model got right', weight='bold', fontsize=19, color=NAVY)
    ax.text(.18, 1.22, 'Raider · native Windows · Ollama · five authored tasks per run · first measured repetition',
            fontsize=10.6, color=MUTED)
    ax.text(.19, 1.95, 'Model / response mode', fontsize=10, weight='bold', color=MUTED)
    start, cell_w = 3.1, 1.66
    for j, label in enumerate(COLUMNS.values()):
        ax.text(start + cell_w * (j + .5), 1.95, label, ha='center', fontsize=10, weight='bold', color=MUTED)
    fills = {'Exact': '#D6ECE6', 'Wrong value': '#F9E1B8', 'Invalid format': '#E4E7EF', 'No score': '#F1F1F1'}
    for i, (name, mode, _, _, cells) in enumerate(rows):
        cy = 2.60 + i
        ax.text(.19, cy, name, va='center', fontsize=11, color=NAVY, weight='bold')
        ax.text(.19, cy+.33, mode, va='center', fontsize=8.8, color=MUTED)
        for j, state in enumerate(cells):
            x = start + cell_w * j
            ax.add_patch(Rectangle((x, cy-.34), cell_w-.06, .83, facecolor=fills[state], edgecolor='white'))
            ax.text(x + (cell_w-.06)/2, cy+.08, state, va='center', ha='center', color=NAVY, fontsize=9.9)
    fig.savefig(OUT / 'visual-task-results.png', dpi=145, metadata={'Software': 'llm-eval'})
    plt.close(fig)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    records = collect(ROOT)
    rows = visual_results([r for r in records if r['date'] <= CUTOFF])
    path_diagram()
    fixture_sequence()
    draw_results(rows)
    guide = ROOT / 'docs/VISUAL_GUIDE.md'
    text = replace_section(guide.read_text(encoding='utf-8'), 'deadline', deadline_example(records))
    text = replace_section(text, 'retrieval', retrieval_example(records))
    table = ['| Model / mode | ' + ' | '.join(COLUMNS.values()) + ' | Source job |', '|---|---|---|---|---|---|---|']
    for name, mode, report, job, cells in rows:
        table.append(f"| {name} / {mode} | " + ' | '.join(cells) + f" | [`{job.rsplit('-', 1)[-1]}`](results/{report}) |")
    guide.write_text(replace_section(text, 'visual-results', table), encoding='utf-8', newline='\n')


if __name__ == '__main__':
    main()
