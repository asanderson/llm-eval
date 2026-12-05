"""Frozen passages, queries and relevance judgments for local embedding retrieval."""
from __future__ import annotations

import json
from pathlib import Path, PurePosixPath
import re

from llm_eval.common import read_json, sha256_file
from llm_eval.core.contracts import fields, identifier

MAX_PASSAGES = 20000
MAX_QUERIES = 5000
MAX_FILE_BYTES = 64 * 1024 * 1024
MAX_TEXT_CHARS = 100000
MAX_GRADE = 3
ITEM_ID = re.compile(r'[A-Za-z0-9][A-Za-z0-9._:-]{0,127}')
SUITE_REQUIRED = {'schema_version', 'id', 'origin', 'license', 'corpus', 'queries'}
SUITE_FIELDS = SUITE_REQUIRED | {'ignore_identical_ids'}


def _text(value, name, limit=MAX_TEXT_CHARS):
    if not isinstance(value, str) or not value.strip() or len(value) > limit:
        raise ValueError(name + ' must be nonempty bounded text')
    return value


def _item_id(value, name):
    if not isinstance(value, str) or not ITEM_ID.fullmatch(value):
        raise ValueError(name + ' must be 1 to 128 characters of A-Z a-z 0-9 . _ : - and start with a letter or digit')
    return value


def suite_file(base, name):
    """A portable, regular file below the suite directory, with no symlink indirection."""
    _text(name, 'file', 1000)
    relative = PurePosixPath(name)
    if relative.is_absolute() or '..' in relative.parts or '\\' in name or ':' in name:
        raise ValueError('Suite files must stay below the suite directory using relative POSIX paths')
    path = Path(base)
    for part in relative.parts:
        path = path / part
        if path.is_symlink():
            raise ValueError('Symlinked suite files are not supported')
    if not path.is_file() or not path.resolve().is_relative_to(Path(base).resolve()):
        raise ValueError('Suite file is missing or outside the suite directory')
    return path.resolve()


def _pairs(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError('Duplicate JSON key')
        result[key] = value
    return result


def _constant(value):
    raise ValueError('Non-finite JSON constant')


def _records(base, entry, name):
    fields(entry, {'file', 'sha256'}, {'file', 'sha256'})
    if not isinstance(entry['sha256'], str) or not re.fullmatch('[0-9a-f]{64}', entry['sha256']):
        raise ValueError(name + '.sha256 must be a lowercase SHA256')
    path = suite_file(base, entry['file'])
    if path.stat().st_size > MAX_FILE_BYTES:
        raise ValueError(name + ' file exceeds 64 MiB')
    if sha256_file(path) != entry['sha256']:
        raise ValueError(name + ' SHA256 does not match the frozen file')
    rows = []
    with path.open(encoding='utf-8', newline='') as handle:
        for line in handle:
            if line.strip():
                rows.append(json.loads(line, object_pairs_hook=_pairs, parse_constant=_constant))
    return path, rows


def load_suite(path):
    """Validate a whole frozen suite and return it with the embedding input of every passage."""
    path = Path(path).resolve()
    suite = read_json(path)
    fields(suite, SUITE_FIELDS, SUITE_REQUIRED)
    if type(suite['schema_version']) is not int or suite['schema_version'] != 1:
        raise ValueError('Embedding suite schema_version must be 1')
    if type(suite.get('ignore_identical_ids', False)) is not bool:
        raise ValueError('ignore_identical_ids must be a boolean')
    identifier(suite['id'])
    for key in ('origin', 'license'):
        _text(suite[key], key, 4000)
    corpus_path, corpus = _records(path.parent, suite['corpus'], 'corpus')
    queries_path, queries = _records(path.parent, suite['queries'], 'queries')
    if not 2 <= len(corpus) <= MAX_PASSAGES:
        raise ValueError(f'A suite needs between 2 and {MAX_PASSAGES} passages')
    if not 1 <= len(queries) <= MAX_QUERIES:
        raise ValueError(f'A suite needs between 1 and {MAX_QUERIES} queries')
    passages, known = [], set()
    for row in corpus:
        fields(row, {'id', 'title', 'text'}, {'id', 'text'})
        _item_id(row['id'], 'passage id')
        if row['id'] in known:
            raise ValueError('Duplicate passage id')
        known.add(row['id'])
        text, title = row['text'], row.get('title', '')
        if not isinstance(text, str) or len(text) > MAX_TEXT_CHARS:
            raise ValueError('passage text must be bounded text')
        if not isinstance(title, str) or len(title) > 1000:
            raise ValueError('passage title must be bounded text')
        # The BEIR convention: title, one space, text. A passage with only a title is embedded as its title.
        joined = (title + ' ' + text).strip()
        if not joined:
            raise ValueError('A passage needs nonempty text or a title')
        passages.append({'id': row['id'], 'input': joined})
    tasks, seen = [], set()
    for row in queries:
        fields(row, {'id', 'category', 'text', 'relevant'}, {'id', 'category', 'text', 'relevant'})
        _item_id(row['id'], 'query id')
        if row['id'] in seen:
            raise ValueError('Duplicate query id')
        seen.add(row['id'])
        identifier(row['category'])
        _text(row['text'], 'query text')
        relevant = row['relevant']
        if not isinstance(relevant, dict) or not relevant:
            raise ValueError('Every query needs at least one relevant passage')
        for passage, grade in relevant.items():
            if passage not in known:
                raise ValueError('A relevant passage is not in the corpus')
            if type(grade) is not int or not 1 <= grade <= MAX_GRADE:
                raise ValueError(f'Relevance grades are integers from 1 to {MAX_GRADE}')
        tasks.append({'id': row['id'], 'category': row['category'], 'input': row['text'], 'relevant': dict(relevant)})
    return {'id': suite['id'], 'origin': suite['origin'], 'license': suite['license'], 'passages': passages, 'queries': tasks,
            'ignore_identical_ids': suite.get('ignore_identical_ids', False),
            'files': [str(corpus_path), str(queries_path)],
            'sha256': {'suite': sha256_file(path), 'corpus': suite['corpus']['sha256'], 'queries': suite['queries']['sha256']}}
