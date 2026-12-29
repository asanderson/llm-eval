"""Suite cards: what each test suite is made of, declared in catalog/suites.json.

A card states how many items a suite has, how many independent sources the items come from, the rule that split them,
when the suite was frozen and where it lies. It lists the suite hashes that request rows record for the suite: a
comparison version of the top five is matched to its card by them. The card of a suite outside the repository
publishes these counts and the split rule, and no item. Nothing in the file is a measurement.
"""
from __future__ import annotations

import datetime
from math import ceil, sqrt
from pathlib import Path, PurePosixPath
import re

from llm_eval.common import digest, read_json, sha256_file
from llm_eval.core.contracts import fields, identifier, integer

FILE = 'catalog/suites.json'
# pilot: a small authored set whose items are public in the repository. public: a frozen public set with published
# scores. held-out: a set frozen outside the repository whose items are not published.
ROLES = ('pilot', 'public', 'held-out')
LOCATIONS = ('repository', 'outside')
TEXTS = ('item_unit', 'source_unit', 'split_rule', 'license', 'origin')
REQUIRED = {'id', 'experiment', 'role', 'location', 'suite_sha256', 'items', 'independent_sources', 'frozen_on', *TEXTS}
OPTIONAL = {'path', 'file_sha256', 'published_scores', 'notes'}
SHA256 = re.compile('[0-9a-f]{64}')


def _text(value, name):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(name + ' must be a nonempty string')
    return value


def _sha(value):
    return isinstance(value, str) and SHA256.fullmatch(value) is not None


def _date(value):
    """True for a calendar date written as YYYY-MM-DD."""
    if not isinstance(value, str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', value):
        return False
    try:
        datetime.date.fromisoformat(value)
    except ValueError:
        return False
    return True


def _card(card):
    """The rules of one card. `validate` adds the rules that hold between cards."""
    fields(card, REQUIRED | OPTIONAL, REQUIRED)
    identifier(card['id'])
    identifier(card['experiment'])
    if card['role'] not in ROLES:
        raise ValueError('role must be one of: ' + ', '.join(ROLES))
    if card['location'] not in LOCATIONS:
        raise ValueError('location must be one of: ' + ', '.join(LOCATIONS))
    if card['role'] == 'held-out' and card['location'] != 'outside':
        raise ValueError('A held-out suite lies outside the repository')
    if card['role'] == 'pilot' and card['location'] != 'repository':
        raise ValueError('A pilot suite lies in the repository')
    if card['role'] == 'public' and 'published_scores' not in card:      # the role gives precedence in the top five
        raise ValueError('A public suite names its published scores')
    here = card['location'] == 'repository'
    if ('path' in card) != here or ('file_sha256' in card) != here:
        raise ValueError('A suite in the repository needs path and file_sha256; a suite outside it has neither')
    if here:
        path = _text(card['path'], 'path')
        relative = PurePosixPath(path)
        if relative.is_absolute() or '\\' in path or ':' in path or '..' in relative.parts or relative.as_posix() != path:
            raise ValueError('path must be relative to the repository root, with forward slashes')
        if not _sha(card['file_sha256']):
            raise ValueError('file_sha256 must be a lowercase SHA-256')
    hashes = card['suite_sha256']
    if not isinstance(hashes, list) or not all(map(_sha, hashes)) or len(set(hashes)) != len(hashes):
        raise ValueError('suite_sha256 must be a list of distinct lowercase SHA-256 values')
    integer(card['items'], 'items', 1, 10 ** 9)
    integer(card['independent_sources'], 'independent_sources', 1, 10 ** 9)
    if card['independent_sources'] > card['items']:      # a source holds one item or more
        raise ValueError('independent_sources cannot exceed items')
    for key in TEXTS:
        _text(card[key], key)
    if card['frozen_on'] is not None and not _date(card['frozen_on']):
        raise ValueError('frozen_on must be a date as YYYY-MM-DD or null')
    scores = card.get('published_scores')
    if 'published_scores' in card and (not isinstance(scores, str) or not re.fullmatch(r'https://\S+', scores)):
        raise ValueError('published_scores must be an https URL')
    if 'notes' in card:
        _text(card['notes'], 'notes')


def validate(data):
    fields(data, {'schema_version', 'suites'}, {'schema_version', 'suites'})
    if data['schema_version'] != 1 or not isinstance(data['suites'], list):
        raise ValueError('Suite cards need schema_version 1 and a list of suites')
    ids, owners = set(), {}
    for card in data['suites']:
        try:
            _card(card)
        except ValueError as exc:
            named = f" {card['id']}" if isinstance(card, dict) and isinstance(card.get('id'), str) else ''
            raise ValueError(f'Suite card{named}: {exc}') from exc
        if card['id'] in ids:
            raise ValueError('Duplicate suite card: ' + card['id'])
        ids.add(card['id'])
        for value in card['suite_sha256']:      # one hash names one suite, or a table could not name its card
            if value in owners:
                raise ValueError(f"Suite hash {value} is listed by two cards: {owners[value]} and {card['id']}")
            owners[value] = card['id']
    return data


def load(root):
    """The suite cards of a checkout, in the order of the file; none when the file is absent."""
    path = Path(root) / FILE
    return validate(read_json(path))['suites'] if path.is_file() else []


def by_hash(cards):
    """Suite hash, as request rows record it, to its card."""
    return {value: card for card in cards for value in card['suite_sha256']}


def check(root, cards):
    """The problems of the cards against a checkout, one sentence each; none when the cards hold. For every card: its
    experiment has a folder. For a card of a suite in the repository: the file exists, its SHA-256 is `file_sha256`, and
    every listed suite hash is one that a run of this file records. Depending on the experiment that is the SHA-256 of
    the file or of its parsed JSON in canonical form (`common.digest`)."""
    root, problems = Path(root), []
    for card in cards:
        if not (root / 'experiments' / card['experiment']).is_dir():
            problems.append(f"{card['id']}: no experiment {card['experiment']} in the repository")
        if card['location'] != 'repository':
            continue
        path = root.joinpath(*PurePosixPath(card['path']).parts)
        if not path.is_file():
            problems.append(f"{card['id']}: {card['path']} is missing")
            continue
        found = sha256_file(path)
        if card['file_sha256'] != found:
            problems.append(f"{card['id']}: file_sha256 differs from {card['path']}, which has {found}")
        recorded = {found}
        if set(card['suite_sha256']) - recorded:      # parse the file only when a hash is not that of its bytes
            try:
                recorded.add(digest(read_json(path)))
            except ValueError:
                pass
        for value in card['suite_sha256']:
            if value not in recorded:
                problems.append(f"{card['id']}: suite hash {value} is neither the SHA-256 of {card['path']} nor of its parsed JSON")
    return problems


def items_needed(discordant, difference, z_alpha=1.959964, z_power=0.841621):
    """The number of independent paired items needed to detect a difference in pass rate `difference` between two setups
    that answer a share `discordant` of the items differently: one passes where the other fails. The usual formula for
    paired proportions, rounded up. The defaults are a two-sided test at 5% with a power of 80%. The items must be
    independent: items that share a source count as fewer."""
    for value in (discordant, difference, z_alpha, z_power):
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError('items_needed takes numbers')
    if not 0 < difference <= discordant <= 1:
        raise ValueError('items_needed needs 0 < difference <= discordant <= 1')
    return ceil((z_alpha * sqrt(discordant) + z_power * sqrt(discordant - difference ** 2)) ** 2 / difference ** 2)
