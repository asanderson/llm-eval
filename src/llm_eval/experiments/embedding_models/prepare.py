"""Freeze a BEIR-format retrieval dataset, supplied by the operator, into a local embedding suite.

The dataset stays outside the repository. This helper downloads nothing and grants no rights: the operator
states the licence and the origin as the publisher gives them and decides whether the data may be used.
"""
import argparse
import csv
import json
from pathlib import Path
import shutil

from llm_eval.common import sha256_file
from llm_eval.core.contracts import identifier
from .workload import load_suite


def _rows(path):
    with Path(path).open(encoding='utf-8', newline='') as handle:
        return [json.loads(line) for line in handle if line.strip()]


def _judgments(source, split):
    """Rows with query-id, corpus-id and score from qrels/SPLIT.tsv (BEIR) or qrels/SPLIT.jsonl (Hugging Face)."""
    table, lines = source / 'qrels' / (split + '.tsv'), source / 'qrels' / (split + '.jsonl')
    if table.is_file():
        with table.open(encoding='utf-8', newline='') as handle:
            return list(csv.DictReader(handle, delimiter='\t'))
    if lines.is_file():
        return _rows(lines)
    raise ValueError(f'The dataset has no qrels/{split}.tsv or qrels/{split}.jsonl')


def _grade(value):
    grade = float(value)      # "1" in a table, 1 or 1.0 in JSON lines
    if not grade.is_integer():
        raise ValueError('Relevance scores must be whole numbers')
    return int(grade)


def convert(source, split, suite_id, license_text, origin, output, ignore_identical_ids=False):
    """Write suite.json, corpus.jsonl and queries.jsonl into the new directory `output` and return what was kept:
    {'suite': path, 'passages', 'queries', 'unjudged_queries'}. Every passage is kept. A query is kept when the split
    judges at least one passage relevant (grade above 0); the others are counted as unjudged and left out."""
    source, output = Path(source), Path(output)
    identifier(suite_id)
    judged = {}
    for row in _judgments(source, split):
        grade = _grade(row['score'])
        if grade > 0:
            judged.setdefault(str(row['query-id']), {})[str(row['corpus-id'])] = grade
    corpus = [{'id': str(doc['_id']), **({'title': doc['title']} if doc.get('title') else {}), 'text': doc['text']}
              for doc in _rows(source / 'corpus.jsonl')]
    asked = _rows(source / 'queries.jsonl')
    queries = [{'id': str(query['_id']), 'category': suite_id, 'text': query['text'], 'relevant': judged[str(query['_id'])]}
               for query in asked if str(query['_id']) in judged]
    output.mkdir(parents=True, exist_ok=False)
    try:
        for name, rows in (('corpus.jsonl', corpus), ('queries.jsonl', queries)):
            (output / name).write_bytes(''.join(json.dumps(row, ensure_ascii=False) + '\n' for row in rows).encode('utf-8'))
        suite = {'schema_version': 1, 'id': suite_id, 'origin': origin, 'license': license_text,
                 **({'ignore_identical_ids': True} if ignore_identical_ids else {}),
                 'corpus': {'file': 'corpus.jsonl', 'sha256': sha256_file(output / 'corpus.jsonl')},
                 'queries': {'file': 'queries.jsonl', 'sha256': sha256_file(output / 'queries.jsonl')}}
        # Written as bytes, so that the file, and with it the suite's SHA-256, is the same on Windows and Linux.
        (output / 'suite.json').write_bytes((json.dumps(suite, indent=2, ensure_ascii=False) + '\n').encode('utf-8'))
        load_suite(output / 'suite.json')
    except Exception:
        shutil.rmtree(output)      # this call created the directory: a refused dataset leaves no output directory
        raise
    return {'suite': output / 'suite.json', 'passages': len(corpus), 'queries': len(queries),
            'unjudged_queries': len(asked) - len(queries)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--beir', type=Path, required=True, help='Directory holding corpus.jsonl, queries.jsonl and qrels/SPLIT.tsv or qrels/SPLIT.jsonl')
    parser.add_argument('--split', default='test', help='Name of the qrels file without its extension (default: test)')
    parser.add_argument('--id', required=True, help='Suite id, for example scifact-test')
    parser.add_argument('--license', required=True, help='Licence of the dataset, as its publisher states it')
    parser.add_argument('--origin', required=True, help='Publisher, version or address of the dataset and the date it was fetched')
    parser.add_argument('--output', type=Path, required=True, help='A new directory; an existing one is refused')
    parser.add_argument('--ignore-identical-ids', action='store_true',
                        help='Never rank the passage whose id equals the query id (BEIR default; MTEB for ArguAna and FiQA2018)')
    args = parser.parse_args(argv)
    kept = convert(args.beir, args.split, args.id, args.license, args.origin, args.output, args.ignore_identical_ids)
    print(f"{kept['suite']}: {kept['passages']} passages, {kept['queries']} queries, "
          f"{kept['unjudged_queries']} queries without a relevant passage left out")


if __name__ == '__main__':
    main()
