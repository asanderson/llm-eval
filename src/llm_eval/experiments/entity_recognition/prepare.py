"""Freeze a local copy of a BIO-tagged NER test set into an entity-recognition suite. Downloads nothing.

    python -m llm_eval.experiments.entity_recognition.prepare --bio test.txt --output DIR --id crossner-ai-test \
        --origin "..." --license "..." [--tag-first] [--types types.json] [--category ai]
    python -m llm_eval.experiments.entity_recognition.prepare --finer-ord test.csv --output DIR --id finer-ord-test \
        --origin "..." --license "..."

A BIO file has one token and its tag on each line, separated by a tab or spaces, and a blank line after each
sentence; `--tag-first` reads the tag before the token. A FiNER-ORD file is a CSV with the columns gold_label,
gold_token, doc_idx and sent_idx. Tokens are joined with single spaces. A tag other than O, B-NAME and I-NAME stops
the helper with an error; a sentence that breaks a rule of suite texts is skipped and counted by reason. The output
directory gets `<id>.json` and `<id>/texts.jsonl`. The summary line gives counts and type names, never a text or a mention.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from pathlib import Path
import re
import sys

from llm_eval.core.contracts import identifier
from llm_eval.experiments.content_common import sample_rows

from .workload import MAX_TEXT_CHARS, MAX_TEXTS, _item_id, check_entities, check_types, load_suite

UNSAFE = re.compile(r'[^a-z0-9._-]')
# FiNER-ORD's integer labels, as the dataset card of revision ffde482 lists them.
FINER_ORD_LABELS = {'0': 'O', '1': 'B-PER', '2': 'I-PER', '3': 'B-LOC', '4': 'I-LOC', '5': 'B-ORG', '6': 'I-ORG'}


def type_id(tag):
    """A suite type id from a dataset tag: lowercase, unsafe characters become '-'."""
    value = UNSAFE.sub('-', tag.lower()).strip('-._')[:100]
    return identifier(value)


def spans(tags):
    """(start, end, tag) of each entity in a BIO tag sequence. An I- tag that does not continue an entity of the same
    tag starts a new one, so IOB1 files read correctly too."""
    result, start, current = [], None, None
    for index, tag in enumerate(list(tags) + ['O']):
        prefix, _, name = tag.partition('-')
        if tag == 'O' or prefix not in ('B', 'I') or not name:
            if tag != 'O' and (prefix not in ('B', 'I') or not name):
                raise ValueError('Unknown tag ' + repr(tag))
            if current is not None:
                result.append((start, index, current))
            start, current = None, None
        elif prefix == 'B' or name != current:
            if current is not None:
                result.append((start, index, current))
            start, current = index, name
    return result


def sentence(tokens, tags):
    """The text of a tagged sentence and its gold mentions as (text, tag) pairs."""
    if not tokens or len(tokens) != len(tags):
        raise ValueError('A sentence needs one tag for each token')
    return ' '.join(tokens), [(' '.join(tokens[start:end]), tag) for start, end, tag in spans(tags)]


def read_bio(lines, tag_first=False):
    """Sentences of a BIO file as (tokens, tags) lists."""
    sentences, tokens, tags = [], [], []
    for number, line in enumerate(lines, 1):
        line = line.strip(' \t\r\n')
        parts = [part.strip(' ') for part in line.split('\t')] if '\t' in line else line.split(' ') if line else []
        parts = [part for part in parts if part]      # with tabs, a space belongs to its token; a no-break space always does
        if not parts or '-DOCSTART-' in parts:
            if tokens:
                sentences.append((tokens, tags))
            tokens, tags = [], []
            continue
        if len(parts) < 2:
            raise ValueError(f'Line {number} has no tag')
        token, tag = (parts[-1], parts[0]) if tag_first else (parts[0], parts[-1])
        tokens.append(token)
        tags.append(tag)
    if tokens:
        sentences.append((tokens, tags))
    return sentences


def read_finer_ord(rows, labels=FINER_ORD_LABELS):
    """Sentences of a FiNER-ORD CSV, grouped by document and sentence in file order, as (key, tokens, tags)."""
    order, grouped = [], {}
    for row in rows:
        key = (str(row['doc_idx']), str(row['sent_idx']))
        if key not in grouped:
            order.append(key)
            grouped[key] = ([], [])
        label = str(row['gold_label']).strip()
        if label not in labels:
            raise ValueError('Unknown FiNER-ORD label ' + repr(label))
        grouped[key][0].append(str(row['gold_token']))
        grouped[key][1].append(labels[label])
    return [(f'{doc}-{sent}', *grouped[(doc, sent)]) for doc, sent in order]


def skip_reason(key, text, entities, declared):
    """Why a converted sentence cannot become a suite text, or None when it can."""
    try:
        _item_id(key, 'text id')
    except ValueError:
        return 'invalid_text_id'
    if not text.strip():
        return 'empty_text'
    if len(text) > MAX_TEXT_CHARS:
        return 'text_too_long'
    try:
        check_entities(entities, text, declared)
    except ValueError:
        return 'invalid_mentions'
    return None


def build(sentences, category, names):
    """Suite rows and entity types. `names` maps a dataset tag to {"id", "description"}; several tags may share a
    type. A tag without an entry becomes a type whose id is the tag and whose description names the tag. An unknown
    tag stops the helper with a ValueError. A sentence that cannot become a valid suite text is skipped and counted by
    reason: `invalid_text_id`, `empty_text`, `text_too_long` or `invalid_mentions`."""
    identifier(category)
    converted, skipped = [(key, *sentence(tokens, tag_list)) for key, tokens, tag_list in sentences], {}
    mapping, types = {}, []
    for tag in sorted({tag for _, _, mentions in converted for _, tag in mentions}):
        entry = names.get(tag) or {'id': type_id(tag), 'description': f'An entity tagged {tag} in the source data.'}
        mapping[tag] = entry['id']
        if entry['id'] not in [item['id'] for item in types]:
            types.append({'id': entry['id'], 'description': entry['description']})
    if not types:
        types = [{'id': 'entity', 'description': 'A named entity.'}]
    declared = check_types(types)
    rows = []
    for key, text, mentions in converted:
        entities = [{'text': value, 'type': mapping[tag]} for value, tag in mentions]
        reason = skip_reason(key, text, entities, declared)
        if reason:
            skipped[reason] = skipped.get(reason, 0) + 1
        else:
            rows.append({'id': key, 'category': category, 'text': text, 'entities': entities})
    return rows, types, skipped


def write_suite(output, suite_id, origin, license_text, rows, types):
    """Write `<id>.json` and `<id>/texts.jsonl`, then load the result to prove it is a valid suite."""
    identifier(suite_id)
    if not rows:
        raise ValueError('No sentence could be converted')
    if len(rows) > MAX_TEXTS:
        raise ValueError(f'A suite holds at most {MAX_TEXTS} texts; split the source first')
    folder = Path(output) / suite_id
    folder.mkdir(parents=True, exist_ok=True)
    data = ''.join(json.dumps(row, ensure_ascii=False, separators=(', ', ': ')) + '\n' for row in rows).encode('utf-8')
    (folder / 'texts.jsonl').write_bytes(data)
    suite = {'schema_version': 1, 'id': suite_id, 'origin': origin, 'license': license_text, 'entity_types': types,
             'texts': {'file': f'{suite_id}/texts.jsonl', 'sha256': hashlib.sha256(data).hexdigest()}}
    path = Path(output) / f'{suite_id}.json'
    path.write_bytes((json.dumps(suite, indent=2, ensure_ascii=False) + '\n').encode('utf-8'))
    return path, load_suite(path)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument('--bio', type=Path, help='A BIO file: token and tag on each line, sentences split by blanks')
    source.add_argument('--finer-ord', type=Path, help='A FiNER-ORD CSV file')
    parser.add_argument('--tag-first', action='store_true', help='The tag comes before the token, as in MIT Movie')
    parser.add_argument('--types', type=Path, help='JSON object: dataset tag -> {"id", "description"}')
    parser.add_argument('--category', default=None, help='Category of every text; default: the suite id')
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--id', required=True)
    parser.add_argument('--origin', required=True, help='Where the copy came from: URL, commit or release, date. '
                                                                     'Published in the report: no local path, no private name')
    parser.add_argument('--license', required=True, help="The source's licence, as its owners state it; published too")
    parser.add_argument('--sample', type=int, help='Keep only this many texts, chosen by a hash of the seed and the id')
    parser.add_argument('--seed', type=int, default=1, help='Seed of --sample; default 1')
    args = parser.parse_args(argv)
    names = json.loads(args.types.read_text(encoding='utf-8')) if args.types else {}
    if not isinstance(names, dict):
        parser.error('--types must hold a JSON object')
    if args.bio:
        with args.bio.open(encoding='utf-8') as handle:
            sentences = [(f'{args.id}-{number}', tokens, tags)
                         for number, (tokens, tags) in enumerate(read_bio(handle, args.tag_first), 1)]
    else:
        with args.finer_ord.open(encoding='utf-8', newline='') as handle:
            sentences = read_finer_ord(csv.DictReader(handle))
    rows, types, skipped = build(sentences, args.category or args.id, names)
    origin = args.origin
    if args.sample is not None:      # the entity types stay those of the whole source
        origin += f' A sample of {args.sample} of {len(rows)} texts, seed {args.seed}.'
        rows = sample_rows(rows, args.sample, args.seed)
    path, suite = write_suite(args.output, args.id, origin, args.license, rows, types)
    mentions = sum(len(task['gold']) for task in suite['tasks'])
    unused = sorted(set(names) - {tag.partition('-')[2] for _, _, tags in sentences for tag in tags})
    print(json.dumps({'suite': str(path), 'texts': len(suite['tasks']), 'mentions': mentions, 'types': suite['types'],
                      'skipped': dict(sorted(skipped.items())), 'types_not_in_the_source': unused}))
    return 0


if __name__ == '__main__':
    sys.exit(main())
