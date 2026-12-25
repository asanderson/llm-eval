"""Precision ladders: one model at several precisions, declared in catalog/precision-ladders.json.

A ladder names the files of one quantizer at one commit of its repository, the rung that the others are compared with, and
the quality loss that was accepted before any rung ran. A job belongs to a rung when it loaded one of the rung's files, by
SHA-256. Nothing in the file is a measurement.
"""
from pathlib import Path
import re

from llm_eval.common import finite_number, read_json
from llm_eval.core.contracts import fields, identifier, integer

FILE = 'catalog/precision-ladders.json'
LADDER = {'id', 'model_id', 'base_model', 'source_repo', 'source_revision', 'reference', 'max_quality_loss',
          'minimum_sources', 'rungs'}


def _text(value, name):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(name + ' must be a nonempty string')
    return value


def validate(data):
    fields(data, {'schema_version', 'checked_on', 'scope', 'ladders'}, {'schema_version', 'ladders'})
    if data['schema_version'] != 1 or not isinstance(data['ladders'], list):
        raise ValueError('Precision ladders need schema_version 1 and a list of ladders')
    ids, hashes = set(), set()
    for ladder in data['ladders']:
        fields(ladder, LADDER, LADDER)
        if identifier(ladder['id']) in ids:
            raise ValueError('Duplicate ladder: ' + ladder['id'])
        ids.add(ladder['id'])
        identifier(ladder['model_id'])
        for key in ('base_model', 'source_repo', 'reference'):
            _text(ladder[key], key)
        if not re.fullmatch('[0-9a-f]{40}', str(ladder['source_revision'])):
            raise ValueError('source_revision must be a full commit of the artifact repository')
        finite_number(ladder['max_quality_loss'], 'max_quality_loss', 0, 1)
        integer(ladder['minimum_sources'], 'minimum_sources', 2)
        if not isinstance(ladder['rungs'], list) or len(ladder['rungs']) < 2:
            raise ValueError('A ladder needs at least two rungs')
        precisions = []
        for rung in ladder['rungs']:
            fields(rung, {'precision', 'files'}, {'precision', 'files'})
            precisions.append(_text(rung['precision'], 'precision'))
            if not isinstance(rung['files'], list) or not rung['files']:
                raise ValueError('A rung needs at least one file')
            for item in rung['files']:
                fields(item, {'path', 'bytes', 'sha256'}, {'path', 'bytes', 'sha256'})
                _text(item['path'], 'path')
                integer(item['bytes'], 'bytes', 1, 2 ** 50)
                if not re.fullmatch('[0-9a-f]{64}', str(item['sha256'])) or item['sha256'] in hashes:
                    raise ValueError('Each rung file needs a SHA-256 of its own: ' + item['path'])
                hashes.add(item['sha256'])
        if len(set(precisions)) != len(precisions) or ladder['reference'] not in precisions:
            raise ValueError('Rungs need distinct precisions, and the reference must be one of them')
    return data


def load(root):
    """The declared ladders of a checkout; none when the file is absent."""
    path = Path(root) / FILE
    return validate(read_json(path))['ladders'] if path.is_file() else []


def rungs(ladders):
    """File SHA-256 to its ladder, its precision and whether it is the reference rung."""
    return {item['sha256']: {'id': ladder['id'], 'precision': rung['precision'],
                             'reference': rung['precision'] == ladder['reference']}
            for ladder in ladders for rung in ladder['rungs'] for item in rung['files']}
