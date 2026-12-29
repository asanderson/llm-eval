"""Freeze a local file of labelled rows into a held-out categorization suite outside the repository. Downloads nothing.

    python -m llm_eval.experiments.categorization.prepare --input rows.jsonl --taxonomy taxonomy.json --output DIR \
        --id NAME --frozen-on YYYY-MM-DD --license "..." --origin "..." [--sample N --seed S] [--source-field source]

The input is JSON Lines, one object per item: `id`, `mode` (single-label or multi-label), `kind` (text, transcript or
visual-evidence), `text`, `labels` and the source field, which names the original source of the item; `category` is
optional and defaults to the kind. The taxonomy file holds the `taxonomy` object of a suite. The helper writes
`DIR/NAME/suite.json` and one input file per item under `DIR/NAME/inputs/`, loads the result with the loader of the
experiment, and prints a suite card for catalog/suites.json. Beside the suite it writes `DIR/NAME/sources.json`, the
source of every item in the order of the tasks: a paired analysis resamples whole sources and needs it. The suite file
does not name that file, so no run reads or publishes it. The helper refuses an output folder inside a checkout of this repository. With
--sample it draws whole sources, so the rows of one source stay together. The same input and arguments give the same
bytes. The card holds counts, the split rule and the suite hash: no text and no label.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import shutil
import sys

from llm_eval import suites
from llm_eval.common import digest, read_json
from llm_eval.core.contracts import fields, identifier

from .workload import load_suite

ROW = {'id', 'mode', 'kind', 'text', 'labels'}
MAX_TASKS = 10000      # the limit of the loader, checked before anything is written
SOURCES = 'sources.json'      # beside the suite file: the source of every item, for an analysis by source


def repository_root(path):
    """The root of the checkout of this repository that holds `path`, or None. A checkout is a folder with a `.git` entry,
    which is a file in a worktree, and the package source `src/llm_eval`. Every folder above the path is tried, so a
    private repository nested in a checkout does not hide it. The path need not exist."""
    path = Path(path).resolve()
    for folder in (path, *path.parents):
        if (folder / '.git').exists() and (folder / 'src' / 'llm_eval').is_dir():
            return folder
    return None


def read_rows(lines, field='source'):
    """The rows of a JSON Lines file, in its order, each with `source` taken from `field`. An error names the line and
    never quotes it."""
    rows, seen = [], set()
    for number, line in enumerate(lines, 1):
        if not line.strip():
            continue
        try:
            row = json.loads(line)
            fields(row, ROW | {'category', field}, ROW | {field})
            identifier(row['id'])
            if row['id'] in seen:
                raise ValueError('Duplicate id ' + row['id'])
            if not isinstance(row['text'], str):
                raise ValueError('text must be a string')
            if not isinstance(row[field], str) or not row[field].strip():
                raise ValueError(field + ' must be a nonempty string')
            if row[field] != row[field].strip():      # or one source would count as two
                raise ValueError(field + ' must not begin or end with whitespace')
        except ValueError as exc:
            raise ValueError(f'Line {number}: {exc}') from exc
        seen.add(row['id'])
        rows.append({'id': row['id'], 'mode': row['mode'], 'kind': row['kind'], 'category': row.get('category', row['kind']),
                     'text': row['text'], 'labels': row['labels'], 'source': row[field]})
    if not rows:
        raise ValueError('The input holds no row')
    return rows


def sample_sources(rows, count, seed):
    """Rows of whole sources, in their order. Sources are taken in the order of the hash of `seed` and the source, the
    order that `content_common.sample_rows` gives ids, until at least `count` rows are reached. Every row of a taken
    source is kept, so the result can hold more than `count` rows. The choice does not depend on the order of the rows."""
    if type(count) is not int or not 1 <= count <= len(rows):
        raise ValueError(f'A sample needs 1 to {len(rows)} rows, not {count}')
    sizes = Counter(row['source'] for row in rows)
    taken, reached = set(), 0
    for source in sorted(sizes, key=lambda source: digest(f'{seed}:{source}'.encode('utf-8'))):
        if reached >= count:
            break
        taken.add(source)
        reached += sizes[source]
    return [row for row in rows if row['source'] in taken]


def write_suite(output, suite_id, origin, license_text, taxonomy, rows):
    """Write `<id>/inputs/<item id>.txt`, `<id>/sources.json` and last `<id>/suite.json` below `output`, then load the
    suite in every mode it holds to prove that the experiment accepts it. `sources.json` holds the SHA-256 of the suite
    file and the id and source of every item, in the order of the tasks. A folder that already holds files is refused.
    A suite that does not load, or a write that is interrupted, leaves no folder. Returns the path of the suite file."""
    identifier(suite_id)
    if len(rows) > MAX_TASKS:
        raise ValueError(f'A suite holds at most {MAX_TASKS} tasks; split the source first')
    folder = Path(output) / suite_id
    if folder.exists() and (not folder.is_dir() or any(folder.iterdir())):
        raise ValueError(f'{suite_id} exists in the output folder: a frozen suite is not overwritten')
    (folder / 'inputs').mkdir(parents=True, exist_ok=True)
    try:
        tasks = []
        for row in rows:
            data = row['text'].encode('utf-8')
            name = f"inputs/{row['id']}.txt"
            (folder / 'inputs' / f"{row['id']}.txt").write_bytes(data)
            tasks.append({'id': row['id'], 'mode': row['mode'], 'category': row['category'],
                          'input': {'kind': row['kind'], 'file': name, 'sha256': hashlib.sha256(data).hexdigest()},
                          'expected_labels': row['labels']})
        suite = {'schema_version': 1, 'id': suite_id, 'origin': origin, 'license': license_text, 'taxonomy': taxonomy, 'tasks': tasks}
        data = (json.dumps(suite, indent=2, ensure_ascii=False) + '\n').encode('utf-8')
        record = {'schema_version': 1, 'suite_sha256': hashlib.sha256(data).hexdigest(),
                  'items': [{'id': row['id'], 'source': row['source']} for row in rows]}
        (folder / SOURCES).write_bytes((json.dumps(record, indent=2, ensure_ascii=False) + '\n').encode('utf-8'))
        path = folder / 'suite.json'      # last: a suite file never stands without the record of its sources
        path.write_bytes(data)
        for mode in sorted({str(row['mode']) for row in rows}):
            load_suite(path, mode)
    except BaseException:      # an interrupt too: a half-written folder would refuse the next run
        shutil.rmtree(folder, ignore_errors=True)
        raise
    return path


def freeze(rows_path, taxonomy_path, output, suite_id, frozen_on, license_text, origin, *, sample=None, seed=1,
           field='source', source_unit='original sources'):
    """Freeze the rows into a suite below `output`; returns its card and the path of the suite file. Nothing is written
    when an argument is refused. The freeze date is an argument and is never taken from the clock."""
    identifier(suite_id)
    if not isinstance(frozen_on, str):
        raise ValueError('A held-out suite needs its freeze date as YYYY-MM-DD')
    inside = repository_root(output)
    if inside is not None:
        raise ValueError(f'The output folder lies in a checkout of this repository ({inside.name}): '
                         'a held-out suite is frozen outside the repository')
    card = {'id': 'categorization-' + suite_id, 'experiment': 'categorization', 'role': 'held-out', 'location': 'outside',
            'suite_sha256': [], 'items': 1, 'item_unit': 'items', 'independent_sources': 1, 'source_unit': source_unit,
            'split_rule': 'Not drawn yet.', 'frozen_on': frozen_on, 'license': license_text, 'origin': origin}
    suites.validate({'schema_version': 1, 'suites': [card]})      # the date, the licence and the origin, before any file
    taxonomy = read_json(taxonomy_path)
    with Path(rows_path).open(encoding='utf-8') as handle:
        rows = read_rows(handle, field)
    total, sources = len(rows), len({row['source'] for row in rows})
    if sample is None:
        rule = (f'No sample: all {total} rows of the input are in the suite, and none was held back. '
                f'The field {field} names the source of a row.')
    else:
        rows = sample_sources(rows, sample, seed)
        rule = (f'Whole sources were drawn in the order of the SHA-256 of seed {seed} and the value of the field {field} until at least '
                f"{sample} rows were reached: {len(rows)} of {total} rows from {len({row['source'] for row in rows})} of {sources} "
                'sources. All rows of a drawn source are in the suite.')
        origin = f'{origin} {rule}'
    path = write_suite(output, suite_id, origin, license_text, taxonomy, rows)
    card.update(suite_sha256=[hashlib.sha256(path.read_bytes()).hexdigest()], items=len(rows),
                independent_sources=len({row['source'] for row in rows}), split_rule=rule)
    suites.validate({'schema_version': 1, 'suites': [card]})
    return card, path


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--input', type=Path, required=True, help='JSON Lines: id, mode, kind, text, labels and the source field of each item')
    parser.add_argument('--taxonomy', type=Path, required=True, help='JSON object with id, unknown_label and classes, as in a suite file')
    parser.add_argument('--output', type=Path, required=True, help='A folder outside every checkout of this repository')
    parser.add_argument('--id', required=True, help='Suite id; the suite is written to OUTPUT/ID/suite.json')
    parser.add_argument('--frozen-on', required=True, help='The date of the freeze as YYYY-MM-DD; it is never taken from the clock')
    parser.add_argument('--origin', required=True, help='Where the rows came from. Published in the card: no local path, no private name')
    parser.add_argument('--license', required=True, help="The licence of the rows, as their owners state it; published too")
    parser.add_argument('--source-field', default='source', help='The field that names the original source of a row; default source')
    parser.add_argument('--source-unit', default='original sources', help='What one source is, for the card; default: original sources')
    parser.add_argument('--sample', type=int, help='Draw whole sources until at least this many rows are reached')
    parser.add_argument('--seed', type=int, default=1, help='Seed of --sample; default 1')
    args = parser.parse_args(argv)
    try:
        card, path = freeze(args.input, args.taxonomy, args.output, args.id, args.frozen_on, args.license, args.origin,
                            sample=args.sample, seed=args.seed, field=args.source_field, source_unit=args.source_unit)
    except (OSError, ValueError) as exc:
        print(f'Cannot freeze the suite: {exc}', file=sys.stderr)
        return 2
    print(f'Wrote {path}', file=sys.stderr)
    print(json.dumps(card, indent=2, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
