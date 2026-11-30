"""Frozen source segments and editorial references for local summary evaluation."""
from pathlib import Path, PurePosixPath, PureWindowsPath
import json
import re

from llm_eval.common import sha256_file
from llm_eval.core.contracts import fields, identifier, integer


def strict_json(text):
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError('Duplicate JSON key')
            result[key] = value
        return result

    def invalid_constant(value):
        raise ValueError('Nonfinite JSON value')
    return json.loads(text, object_pairs_hook=pairs, parse_constant=invalid_constant)


def _text(value, name, limit=4096):
    if not isinstance(value, str) or not value.strip() or len(value) > limit:
        raise ValueError(name + ' must be nonempty bounded text')


def _sha(value):
    if not isinstance(value, str) or not re.fullmatch('[0-9a-f]{64}', value):
        raise ValueError('Expected a lowercase SHA256')


def _read(path):
    if path.stat().st_size > 2 * 1024 * 1024:
        raise ValueError('Summary input exceeds 2 MiB')
    return strict_json(path.read_text(encoding='utf-8'))


def _source_path(root, name):
    if (not isinstance(name, str) or not name or '\\' in name or ':' in name or
            any(ord(c) < 32 for c in name) or PureWindowsPath(name).is_absolute() or
            PurePosixPath(name).is_absolute() or '..' in PurePosixPath(name).parts):
        raise ValueError('source.path must be a safe relative path within the suite directory')
    path = root / name
    if not path.resolve().is_relative_to(root) or any(p.is_symlink() for p in (path, *path.parents) if p != root):
        raise ValueError('source.path must be a relative regular file, without symlinks')
    if not path.is_file():
        raise ValueError('source.path must identify a file')
    return path.resolve()


def load_suite(path):
    """Return validated tasks with source segments, retaining exact original file hashes."""
    path = Path(path).resolve()
    suite = fields(_read(path), {'schema_version', 'id', 'license', 'provenance', 'tasks'},
                   {'schema_version', 'id', 'license', 'provenance', 'tasks'})
    if type(suite['schema_version']) is not int or suite['schema_version'] != 1:
        raise ValueError('Summary suite schema_version must be 1')
    identifier(suite['id'])
    _text(suite['license'], 'license', 256)
    _text(suite['provenance'], 'provenance')
    if not isinstance(suite['tasks'], list) or not 1 <= len(suite['tasks']) <= 128:
        raise ValueError('A suite needs 1 to 128 tasks')
    seen = set()
    for task in suite['tasks']:
        fields(task, {'id', 'category', 'source', 'reference_summary', 'key_facts', 'word_budget', 'fixture_response'},
               {'id', 'category', 'source', 'reference_summary', 'key_facts', 'word_budget'})
        identifier(task['id']); identifier(task['category'])
        if task['id'] in seen:
            raise ValueError('Duplicate task ID')
        seen.add(task['id'])
        _text(task['reference_summary'], 'reference_summary')
        integer(task['word_budget'], 'word_budget', 1, 2048)
        facts = task['key_facts']
        if not isinstance(facts, list) or not 1 <= len(facts) <= 64:
            raise ValueError('key_facts must have 1 to 64 entries')
        fact_ids = set()
        for fact in facts:
            fields(fact, {'id', 'alternatives'}, {'id', 'alternatives'})
            identifier(fact['id'])
            if fact['id'] in fact_ids:
                raise ValueError('Duplicate key fact ID')
            fact_ids.add(fact['id'])
            if not isinstance(fact['alternatives'], list) or not 1 <= len(fact['alternatives']) <= 16:
                raise ValueError('Each key fact needs 1 to 16 alternative phrases')
            for phrase in fact['alternatives']:
                _text(phrase, 'key fact phrase', 512)
                if not re.search(r'\w', phrase):
                    raise ValueError('Key fact phrases must contain words')
        source = fields(task['source'], {'path', 'sha256'}, {'path', 'sha256'})
        _sha(source['sha256'])
        source_path = _source_path(path.parent, source['path'])
        if sha256_file(source_path) != source['sha256']:
            raise ValueError('Source SHA256 does not match the frozen suite')
        data = fields(_read(source_path), {'segments', 'media_sha256', 'upstream_output_sha256', 'language'}, {'segments'})
        for key in ('media_sha256', 'upstream_output_sha256'):
            if key in data:
                _sha(data[key])
        if 'language' in data:
            _text(data['language'], 'language', 100)
        segments = data['segments']
        if not isinstance(segments, list) or not 1 <= len(segments) <= 4096:
            raise ValueError('Source needs 1 to 4096 segments')
        ids, previous_time = set(), -1
        for segment in segments:
            fields(segment, {'id', 'text', 'start_ms', 'end_ms'}, {'id', 'text'})
            identifier(segment['id'])
            if segment['id'] in ids:
                raise ValueError('Duplicate segment ID')
            ids.add(segment['id'])
            _text(segment['text'], 'segment.text', 16384)
            if ('start_ms' in segment) != ('end_ms' in segment):
                raise ValueError('Both start_ms and end_ms are required for timed segments')
            if 'start_ms' in segment:
                start = integer(segment['start_ms'], 'start_ms', 0, 2 ** 53)
                end = integer(segment['end_ms'], 'end_ms', 1, 2 ** 53)
                if end <= start or start < previous_time:
                    raise ValueError('Source time intervals must be positive and ordered')
                previous_time = start
        task['_source_path'] = str(source_path)
        task['_segments'] = segments
        task['_lineage'] = {k: data[k] for k in ('media_sha256', 'upstream_output_sha256') if k in data}
    return suite
