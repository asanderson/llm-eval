#!/usr/bin/env python3
"""Look up the published benchmark scores and the model files behind experiments/code-generation/matrix.json.

  fetch --out DIR     download the public leaderboard files into DIR and print the SHA-256 of each
  rank --dir DIR      print the fetched leaderboards by their coding scores, to read the candidates from
  check --dir DIR     recompute every score of model-evidence.json from the fetched files; --write updates the file
  files               read from Hugging Face, for every file of the matrix: the newest commit, the file names, their
                      bytes and SHA-256, and the tier of the weights on each OS profile; --out FILE keeps the answer

LiveBench 2.0 has no public repository: `python scripts/model_discovery.py --json DIR/livebench-2.0.json` reads the
newest release from livebench.ai, and this script reads that report. A page without a data file (SWE-rebench,
Artificial Analysis) is read by a person, who records the figure under `pages` of its model in model-evidence.json
with the address, the date and the SHA-256 of the saved page; `check` does not recompute such a figure.

Nothing here chooses a model. docs/candidates/code-generation.md states the rules of the choice, and the plan's task
"Look up the benchmarks and settle the model list" says when to run which command."""
import argparse
import csv
import datetime
import hashlib
import importlib.util
import json
from pathlib import Path
import re
import sys
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
EXPERIMENT = ROOT / 'experiments/code-generation'
EVIDENCE = EXPERIMENT / 'model-evidence.json'
RAW = 'https://raw.githubusercontent.com/'
LIVEBENCH = RAW + 'LiveBench/livebench.github.io/main/public/'
LIVEBENCH_RELEASES = ('2024-06-24', '2024-07-26', '2024-08-31', '2024-11-25', '2025-04-02', '2025-04-25', '2025-05-30',
                      '2025-11-25', '2025-12-23', '2026-01-08', '2026-06-25')
LIVEBENCH2 = 'livebench-2.0'      # DIR/livebench-2.0.json, the report of scripts/model_discovery.py --json
# Every leaderboard with a data file in a public repository: key -> kind, address, and the suffix of its file in DIR.
SOURCES = {f'livebench-{release}': {'kind': 'livebench', 'suffix': '.csv', 'url': f'{LIVEBENCH}table_{release.replace("-", "_")}.csv',
                                    'categories': f'{LIVEBENCH}categories_{release.replace("-", "_")}.json'}
           for release in LIVEBENCH_RELEASES}
SOURCES.update({
    'bigcodebench': {'kind': 'bigcodebench', 'suffix': '.json', 'url': RAW + 'bigcode-bench/bigcode-bench.github.io/main/results.json'},
    'aider-edit': {'kind': 'aider', 'suffix': '.yml', 'url': RAW + 'Aider-AI/aider/main/aider/website/_data/edit_leaderboard.yml'},
    'aider-polyglot': {'kind': 'aider', 'suffix': '.yml', 'url': RAW + 'Aider-AI/aider/main/aider/website/_data/polyglot_leaderboard.yml'},
    'aider-quantization': {'kind': 'aider', 'suffix': '.yml', 'url': RAW + 'Aider-AI/aider/main/aider/website/_data/quant.yml'},
    'livecodebench': {'kind': 'livecodebench', 'suffix': '.json',
                      'url': RAW + 'LiveCodeBench/livecodebench.github.io/main/build/performances_generation.json'}})
SYSTEMS = ('windows-11-native', 'windows-11-wsl2-ubuntu-26.04', 'ubuntu-26.04-native')
PROFILE = 'msi-raider-18-hx-ai'
GIB = 2 ** 30
PART = re.compile(r'-(\d{5})-of-(\d{5})\.gguf$', re.IGNORECASE)


class Lookup(Exception):
    """A source or a row that cannot be read as the evidence file names it."""


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def local(directory, key, suffix=None):
    """The file of a source in the evidence directory."""
    if key == LIVEBENCH2:
        return Path(directory) / 'livebench-2.0.json'
    if key not in SOURCES:
        raise Lookup(f'{key}: not a leaderboard this script reads; its sources are {", ".join([*SOURCES, LIVEBENCH2])}')
    return Path(directory) / (key + (suffix or SOURCES[key]['suffix']))


def _get(url):
    request = urllib.request.Request(url, headers={'User-Agent': 'llm-eval code_generation_evidence'})
    with urllib.request.urlopen(request, timeout=120) as response:
        return response.read()


def fetch(directory, get=_get):
    """Download every public leaderboard file. The LiveBench 2.0 report is written by model_discovery.py, not here."""
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    count = 0
    for key, source in SOURCES.items():
        for path, url in ((local(directory, key), source['url']),
                          *(((local(directory, key, '.categories.json'), source['categories']),) if 'categories' in source else ())):
            path.write_bytes(get(url))
            count += 1
            print(f'{sha256(path)}  {path.name}  {path.stat().st_size:,} bytes')
    print(f'Fetched {count} files into {directory}')
    if not local(directory, LIVEBENCH2).is_file():
        print(f'{local(directory, LIVEBENCH2).name} is not there: write it with scripts/model_discovery.py --json')
    return 0


def _ranked(scores):
    """{name: place} by descending score; equal scores share the better place."""
    ordered = sorted(scores.values(), reverse=True)
    return {name: 1 + ordered.index(score) for name, score in scores.items()}


def livebench(directory, key):
    """{model: values} of one LiveBench release table: the Coding category as the mean of its tasks, its place, and
    Agentic Coding where the release has it. A model without a score in every task of a category has no value for it."""
    categories = json.loads(local(directory, key, '.categories.json').read_text(encoding='utf-8'))
    with open(local(directory, key), newline='', encoding='utf-8') as handle:
        table = list(csv.DictReader(handle))
    if 'Coding' not in categories or not table or 'model' not in table[0]:
        raise Lookup(f'{key}: expected a table with a model column and a Coding category')

    def mean(row, tasks):
        cells = [row.get(task) for task in tasks]
        return None if any(cell in (None, '') for cell in cells) else sum(float(cell) for cell in cells) / len(cells)
    coding = {row['model']: mean(row, categories['Coding']) for row in table}
    coding = {name: score for name, score in coding.items() if score is not None}
    places = _ranked(coding)
    found = {}
    for row in table:
        name = row['model']
        if name not in coding:
            continue
        found[name] = {'coding': round(coding[name], 2), 'coding_rank': places[name]}
        agentic = mean(row, categories['Agentic Coding']) if 'Agentic Coding' in categories else None
        if agentic is not None:
            found[name]['agentic_coding'] = round(agentic, 2)
    return found


def livebench2(directory):
    """(report, {model: values}) of the LiveBench 2.0 release that model_discovery.py read: the Coding suite score,
    its place among all rows, and the overall score."""
    path = local(directory, LIVEBENCH2)
    report = json.loads(path.read_text(encoding='utf-8'))
    rows = report.get('rows') if isinstance(report, dict) else None
    if not report.get('complete') or not rows or any('Coding' not in (row.get('categories') or {}) for row in rows):
        raise Lookup(f'{path.name}: expected a complete report of model_discovery.py whose rows have a Coding score')
    coding = {row['id']: row['categories']['Coding'] for row in rows}
    places = _ranked(coding)
    return report, {row['id']: {'coding': coding[row['id']], 'coding_rank': places[row['id']], 'overall': row['overall']} for row in rows}


def bigcodebench(directory, key='bigcodebench'):
    data = json.loads(local(directory, key).read_text(encoding='utf-8'))
    return {name: {split: row['pass@1'].get(split) for split in ('complete', 'instruct')}
            for name, row in data.items() if isinstance(row.get('pass@1'), dict)}


def aider(directory, key):
    """The entries of one Aider leaderboard file as dicts of strings. The files are flat YAML lists; this reads the
    `key: value` lines of each entry and needs no YAML library."""
    entries = []
    for block in re.split(r'^- ', local(directory, key).read_text(encoding='utf-8'), flags=re.MULTILINE)[1:]:
        entry = {}
        for line in block.splitlines():
            field = re.fullmatch(r'\s*([A-Za-z_0-9]+):\s*(.*?)\s*', line)
            if field:
                entry.setdefault(field.group(1), field.group(2).strip('"\''))
        if 'model' in entry:
            entries.append(entry)
    return entries


def livecodebench(directory, key='livecodebench'):
    """{model: values}: pass@1 in percent over every problem of the file."""
    data = json.loads(local(directory, key).read_text(encoding='utf-8'))
    totals = {}
    for row in data['performances']:
        totals.setdefault(row['model'], []).append(row['pass@1'])
    return {name: {'pass_at_1': round(sum(scores) / len(scores), 2), 'problems': len(scores)} for name, scores in totals.items()}


def values_of(directory, score):
    """The values of one score entry of the evidence file, recomputed from the fetched file of its source."""
    key, row = score['source'], score['row']
    if key == LIVEBENCH2:
        rows = livebench2(directory)[1]
    elif key not in SOURCES:
        raise Lookup(f'{key}: not a leaderboard this script reads')
    elif SOURCES[key]['kind'] == 'aider':
        matches = [entry for entry in aider(directory, key)
                   if entry['model'] == row and score.get('edit_format') in (None, entry.get('edit_format'))]
        if len(matches) != 1:
            raise Lookup(f'{key}: {len(matches)} entries are named {row!r}' + ('; name the edit_format' if matches else ''))
        return {field: float(matches[0][field]) for field in ('pass_rate_2', 'percent_cases_well_formed')}
    else:
        rows = {'livebench': livebench, 'bigcodebench': bigcodebench, 'livecodebench': livecodebench}[SOURCES[key]['kind']](directory, key)
    if row not in rows:
        raise Lookup(f'{key}: no row {row!r}')
    return rows[row]


def identity(directory, key):
    """What identifies the bytes of a source that was read: its SHA-256 and its number of rows, and for LiveBench 2.0
    the release, with the address and the SHA-256 of its table as model_discovery.py recorded them."""
    if key == LIVEBENCH2:
        report, rows = livebench2(directory)
        release = report['release']
        return {'release': release['id'], 'url': release['table'], 'sha256': release['table_sha256'], 'rows': len(rows),
                'name': f'LiveBench 2.0, release {release["date"]}'}
    kind = SOURCES[key]['kind']
    rows = len(aider(directory, key)) if kind == 'aider' else len({'livebench': livebench, 'bigcodebench': bigcodebench,
                                                                  'livecodebench': livecodebench}[kind](directory, key))
    found = {'url': SOURCES[key]['url'], 'sha256': sha256(local(directory, key)), 'rows': rows}
    if kind == 'livebench':
        found['categories_sha256'] = sha256(local(directory, key, '.categories.json'))
    return found


def check(directory, write=False, evidence_path=EVIDENCE):
    """Compare the evidence file with the fetched sources: 0 when every source has the recorded bytes and every score
    the recorded values. With `write`, the file takes the fetched identities and the recomputed values, and the result
    is 0 unless a source or a row could not be read."""
    evidence = json.loads(Path(evidence_path).read_text(encoding='utf-8'))
    changed, unread, scores = [], [], 0
    for key, source in evidence['sources'].items():
        try:
            found = identity(directory, key)
        except (Lookup, OSError, ValueError, KeyError) as exc:
            unread.append(f'{key}: not read from {directory}: {exc}')
            continue
        for field, value in found.items():
            if source.get(field) != value:
                changed.append(f'{key}: {field} was {source.get(field)!r} and is {value!r}')
                source[field] = value
    for model, entry in evidence['models'].items():
        for score in entry['scores']:
            scores += 1
            try:
                values = values_of(directory, score)
            except (Lookup, OSError, ValueError, KeyError) as exc:
                unread.append(f'{model}: {score["source"]} {score["row"]!r}: {exc}')
                continue
            if values != score['values']:
                changed.append(f'{model}: {score["source"]} {score["row"]!r} was {score["values"]} and is {values}')
                score['values'] = values
    for line in (*unread, *changed):
        print('differs:', line)
    print(f'{scores} scores of {len(evidence["models"])} models checked against {len(evidence["sources"])} sources: '
          + (f'{len(changed)} changed, {len(unread)} not read' if changed or unread else 'all agree'))
    if changed and write:
        Path(evidence_path).write_text(json.dumps(evidence, indent=2, ensure_ascii=False) + '\n', encoding='utf-8', newline='\n')
        print(f'Wrote {Path(evidence_path).name}: update the `read` note of every source that changed')
        return 1 if unread else 0
    return 1 if changed or unread else 0


def rank(directory, only=None, match=None, top=0, since='2025-01-01', max_size=None):
    """Print each fetched leaderboard by its coding score. `match` keeps the rows whose name matches a pattern."""
    pattern = re.compile(match, re.IGNORECASE) if match else None

    def keep(rows):
        rows = [row for row in rows if not pattern or pattern.search(row[0])]
        return rows[:top] if top else rows
    for key in ([only] if only else [LIVEBENCH2, *reversed(SOURCES)]):
        try:
            if key == LIVEBENCH2:
                report, rows = livebench2(directory)
                print(f'\n== {key}: release {report["release"]["id"]}, {len(rows)} rows; open-weight rows only')
                print('place | model | Coding | overall | decision | catalog id | repository | Q4_K_M GiB by parameter count')
                listed = [(row['id'], row) for row in sorted(report['rows'], key=lambda row: -row['categories']['Coding'])
                          if row.get('reason') not in ('not_open_weight', 'livebench_closed')]
                for name, row in keep(listed):
                    planned = ((row.get('fit') or {}).get('gib') or {}).get('Q4_K_M')
                    print(f'{rows[name]["coding_rank"]:>3} | {name} | {rows[name]["coding"]} | {row["overall"]} | {row.get("reason")} | '
                          f'{row.get("catalog_id") or "-"} | {row.get("repo") or "-"} | {f"{planned:.1f}" if planned else "-"}')
                continue
            kind = SOURCES[key]['kind']
            if kind == 'livebench':
                rows = livebench(directory, key)
                print(f'\n== {key}: {len(rows)} rows\nplace | model | Coding | Agentic Coding')
                for name, values in keep(sorted(rows.items(), key=lambda item: item[1]['coding_rank'])):
                    print(f'{values["coding_rank"]:>3} | {name} | {values["coding"]} | {values.get("agentic_coding", "-")}')
            elif kind == 'bigcodebench':
                data = json.loads(local(directory, key).read_text(encoding='utf-8'))
                rows = bigcodebench(directory, key)
                print(f'\n== {key}: {len(rows)} rows' + (f'; models up to {max_size:g}B' if max_size else '')
                      + '\nmodel | parameters in billions | complete | instruct | date')
                listed = sorted(rows.items(), key=lambda item: -(item[1]['complete'] or item[1]['instruct'] or 0))
                listed = [item for item in listed if not max_size or (data[item[0]].get('size') or 0) and data[item[0]]['size'] <= max_size]
                for name, values in keep(listed):
                    print(f'{name} | {data[name].get("size") or "-"} | {values["complete"]} | {values["instruct"]} | {data[name].get("date") or "-"}')
            elif kind == 'aider':
                entries = sorted(aider(directory, key), key=lambda entry: -float(entry.get('pass_rate_2') or 0))
                print(f'\n== {key}: {len(entries)} rows\nmodel | pass_rate_2 | well formed | edit format | date')
                for name, entry in keep([(entry['model'], entry) for entry in entries]):
                    print(f'{name} | {entry.get("pass_rate_2")} | {entry.get("percent_cases_well_formed")} | {entry.get("edit_format")} | {entry.get("date")}')
            else:
                data = json.loads(local(directory, key).read_text(encoding='utf-8'))
                rows = livecodebench(directory, key)
                recent = {}
                for row in data['performances']:
                    if row['date'] >= _milliseconds(since):
                        recent.setdefault(row['model'], []).append(row['pass@1'])
                print(f'\n== {key}: {len(rows)} rows\nmodel | pass@1 over all problems | problems | pass@1 since {since} | problems')
                for name, values in keep(sorted(rows.items(), key=lambda item: -item[1]['pass_at_1'])):
                    late = recent.get(name, [])
                    print(f'{name} | {values["pass_at_1"]} | {values["problems"]} | '
                          f'{round(sum(late) / len(late), 2) if late else "-"} | {len(late)}')
        except (Lookup, OSError, ValueError, KeyError) as exc:
            print(f'\n== {key}: not read: {exc}')
    return 0


def _milliseconds(date):
    return datetime.datetime.strptime(date, '%Y-%m-%d').replace(tzinfo=datetime.timezone.utc).timestamp() * 1000


def weight_files(listing, quantization):
    """The weight files of one quantization in a file listing {path: (bytes, sha256)}: one .gguf file, or every part
    of a split one. The quantization must stand as a word of its own: Q4_K_M selects neither UD-Q4_K_M nor IQ4_XS,
    and a projector file is no weight file."""
    word = re.compile(r'(?<![A-Za-z0-9])(?<!UD-)' + re.escape(quantization) + r'(?![A-Za-z0-9_])', re.IGNORECASE)
    return {path: found for path, found in listing.items()
            if path.lower().endswith('.gguf') and 'mmproj' not in path.lower() and word.search(path)}


def describe(label, model, revision, listing, bounds_by_system, tier_of):
    """One file of the matrix as the listing of its repository shows it, with what keeps it from being measured."""
    selected = weight_files(listing, model['quantization'])
    problems = []
    parts = [PART.search(path) for path in selected]
    if not selected:
        problems.append(f'no .gguf file of {model["quantization"]} in the listing')
    elif any(parts):
        if not all(parts) or len({part.group(2) for part in parts}) != 1 or len(selected) != int(parts[0].group(2)):
            problems.append('the parts of the split file are not one complete set')
    elif len(selected) > 1:
        problems.append('several files match: ' + ', '.join(sorted(selected)))
    if any(digest is None for _, digest in selected.values()):
        problems.append('a file has no Git LFS SHA-256')
    weight = sum(size for size, _ in selected.values())
    tiers = {system: tier_of(weight, bounds) for system, bounds in bounds_by_system.items()} if selected else {}
    if selected and set(tiers.values()) != {model['tier']}:
        problems.append(f'the matrix says {model["tier"]}, the weights are ' + ', '.join(f'{tier} on {system}' for system, tier in tiers.items()))
    return {'label': label, 'repository': model['source'], 'revision': revision, 'quantization': model['quantization'],
            'files': [{'path': path, 'bytes': size, 'sha256': digest} for path, (size, digest) in sorted(selected.items())],
            'weight_bytes': weight, 'weight_gib': round(weight / GIB, 2), 'split': len(selected) > 1, 'tiers': tiers,
            'planned_tier': model['tier'], 'problems': problems}


def files(out=None, net=None, matrix=None):
    """Read the listing of every model file of the matrix from Hugging Face. 0 when every file is there as one file or
    one complete split set, with a SHA-256, in the tier the matrix names on every OS profile."""
    sys.path.insert(0, str(ROOT / 'src'))
    from llm_eval.core.hardware import limits
    from llm_eval.experiments.code_generation.placement import tier_of
    spec = importlib.util.spec_from_file_location('model_pins', ROOT / 'scripts/model_pins.py')
    pins = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(pins)
    net = net or pins.Net()
    matrix = matrix or json.loads((EXPERIMENT / 'matrix.json').read_text(encoding='utf-8'))
    bounds = {system: limits({'hardware_profile': PROFILE, 'os_id': system}) for system in SYSTEMS}
    found, listings = [], {}
    for model in matrix['models']:
        label = (model['id'] + '-' + model['quantization']).lower()
        try:
            if model['source'] not in listings:
                document = net.revision(model['source'])
                revision = pins.head_sha(document)
                listing = {path: pins.file_identity(entry) for path, entry in pins.tree_files(net.tree(model['source'], revision)).items()}
                card = document.get('cardData') if isinstance(document.get('cardData'), dict) else {}
                listings[model['source']] = (revision, listing, {'license': card.get('license'), 'gated': document.get('gated')})
            revision, listing, card = listings[model['source']]
            entry = {**describe(label, model, revision, listing, bounds, tier_of), **card}
        except (pins.UpstreamError, ValueError, OSError) as exc:
            entry = {'label': label, 'repository': model['source'], 'planned_tier': model['tier'], 'files': [],
                     'problems': [f'the lookup failed: {exc}']}
        found.append(entry)
        first = entry['files'][0]['path'] if entry['files'] else '-'
        size = f'{entry["weight_bytes"]:,} bytes ({entry["weight_gib"]:.2f} GiB)' if entry['files'] else '-'
        parts = f' and {len(entry["files"]) - 1} more parts' if len(entry['files']) > 1 else ''
        print(f'{entry["planned_tier"]} | {label} | {entry["repository"]}@{(entry.get("revision") or "?")[:12]} | {first}{parts} | {size} | '
              + ('ok' if not entry['problems'] else 'CHECK: ' + '; '.join(entry['problems'])))
    if out:
        Path(out).parent.mkdir(parents=True, exist_ok=True)
        Path(out).write_text(json.dumps({'profile': PROFILE, 'files': found}, indent=2, ensure_ascii=False) + '\n', encoding='utf-8', newline='\n')
    failing = sum(bool(entry['problems']) for entry in found)
    print(f'{len(found) - failing} of {len(found)} files are as the matrix plans them' + (f'; {failing} to check' if failing else ''))
    return 1 if failing else 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0], formatter_class=argparse.RawDescriptionHelpFormatter,
                                     epilog='\n'.join(__doc__.splitlines()[1:]))
    commands = parser.add_subparsers(dest='command', required=True)
    commands.add_parser('fetch', help='download the public leaderboard files').add_argument('--out', type=Path, required=True)
    ranking = commands.add_parser('rank', help='print the fetched leaderboards by coding score')
    ranking.add_argument('--dir', type=Path, required=True)
    ranking.add_argument('--source', choices=[LIVEBENCH2, *SOURCES], help='one leaderboard instead of all')
    ranking.add_argument('--match', help='keep the rows whose model name matches this pattern, whatever the case')
    ranking.add_argument('--top', type=int, default=0, help='the first N rows of each leaderboard; 0 for all')
    ranking.add_argument('--since', default='2025-01-01', help='LiveCodeBench: also score the problems from this date')
    ranking.add_argument('--max-size', type=float, help='BigCodeBench: models up to this many billion parameters')
    checking = commands.add_parser('check', help='recompute the scores of model-evidence.json')
    checking.add_argument('--dir', type=Path, required=True)
    checking.add_argument('--write', action='store_true', help='update model-evidence.json where a source or a score differs')
    listing = commands.add_parser('files', help='read the file listings of the matrix from Hugging Face')
    listing.add_argument('--out', type=Path, help='keep the answer as JSON')
    args = parser.parse_args(argv)
    if args.command == 'fetch':
        return fetch(args.out)
    if args.command == 'rank':
        return rank(args.dir, args.source, args.match, args.top, args.since, args.max_size)
    if args.command == 'check':
        return check(args.dir, args.write)
    return files(args.out)


if __name__ == '__main__':
    sys.exit(main())
