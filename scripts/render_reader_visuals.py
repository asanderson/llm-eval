"""Render the visual reader guide from the dated public archive and original frames."""
import hashlib
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src'))
from llm_eval.reporting.index import collect

OUT = ROOT / 'diagrams/reader-guide'
CUTOFF = '2026-12-03'
HOSTS = {'raider-windows': 'Native Windows', 'raider-wsl': 'WSL2', 'raider-ubuntu': 'Native Ubuntu'}
EXPERIMENTS = {
    'hardware-fit': 'Hardware fit', 'model-offloading': 'Model offloading', 'decision-models': 'Decision models',
    'legal-models': 'Legal models', 'summarization': 'Summarization', 'categorization': 'Categorization',
    'visual-analysis': 'Visual analysis', 'transcription': 'Transcription',
}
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


def coverage(records):
    counts = defaultdict(Counter)
    for row in records:
        key = row['experiment'], row['hardware']
        kind = row['class']
        if not kind:
            kind = 'fixture' if row['synthetic'] else row['mode']
        if kind in ('decision', 'category-smoke', 'single-label', 'multi-label', 'evaluate', 'transcribe', 'measured'):
            kind = 'model run'
        counts[key][kind] += 1
        if row['status'] == 'failed':
            counts[key]['failed'] += 1
    lines = ['| Experiment | ' + ' | '.join(HOSTS.values()) + ' |', '|---|---|---|---|']
    for exp, label in EXPERIMENTS.items():
        cells = [f'[{label}](results/index/experiment/{exp}.md)']
        for host in HOSTS:
            group = counts[exp, host]
            parts = [f"{n} {k}{'s' if n != 1 else ''}" for k, n in group.items() if k != 'failed']
            if group['failed']:
                parts.append(f"{group['failed']} failed")
            cells.append(' · '.join(parts) if parts else '—')
        lines.append('| ' + ' | '.join(cells) + ' |')
    return lines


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
    records = [r for r in collect(ROOT) if r['hardware'] in HOSTS and r['date'] <= CUTOFF]
    rows = visual_results(records)
    path_diagram()
    fixture_sequence()
    draw_results(rows)
    guide = ROOT / 'docs/VISUAL_GUIDE.md'
    text = replace_section(guide.read_text(encoding='utf-8'), 'coverage', coverage(records))
    table = ['| Model / mode | ' + ' | '.join(COLUMNS.values()) + ' | Source job |', '|---|---|---|---|---|---|---|']
    for name, mode, report, job, cells in rows:
        table.append(f"| {name} / {mode} | " + ' | '.join(cells) + f" | [`{job.rsplit('-', 1)[-1]}`](results/{report}) |")
    guide.write_text(replace_section(text, 'visual-results', table), encoding='utf-8', newline='\n')


if __name__ == '__main__':
    main()
