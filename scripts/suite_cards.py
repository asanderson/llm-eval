#!/usr/bin/env python3
"""Write the suite cards of catalog/suites.json into docs/TEST_DATA.md, check them, or size a suite.

Without an option the script rewrites the table between the suite-cards markers of docs/TEST_DATA.md: one row per card,
in the order of the catalog. With --check it writes nothing and exits 1 when that table is stale or a card disagrees
with its suite file. With --size it reads no file and prints the number of independent paired items that a suite needs
to detect a difference in pass rate (`suites.items_needed`).
"""
import argparse
from pathlib import Path
import sys
from urllib.parse import quote

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'src'))      # a checkout runs it without an installed package

from llm_eval import suites

PAGE = 'docs/TEST_DATA.md'
START, END = '<!-- suite-cards:start -->', '<!-- suite-cards:end -->'
HEADER = ('Suite', 'Experiment', 'Role', 'Items', 'Independent sources', 'Split rule', 'Frozen', 'Licence', 'Where')


def _cell(value):
    """A table cell on one line; a `|` in the value cannot end the cell."""
    return ' '.join(str(value).split()).replace('|', '\\|')


def block(cards):
    """The table between the markers: one row per card. A suite in the repository links to its file from docs/."""
    lines = ['| ' + ' | '.join(HEADER) + ' |', '|' + '---|' * len(HEADER)]
    for card in cards:
        where = 'outside the repository'
        if card['location'] == 'repository':
            where = f"[{_cell(card['path'].rsplit('/', 1)[-1])}](../{quote(card['path'], safe='/')})"
        cells = [f"`{card['id']}`", f"[{card['experiment']}](../experiments/{card['experiment']}/README.md)", card['role'],
                 f"{card['items']} {_cell(card['item_unit'])}", f"{card['independent_sources']} {_cell(card['source_unit'])}",
                 _cell(card['split_rule']), card['frozen_on'] or '–', _cell(card['license']), where]
        lines.append('| ' + ' | '.join(cells) + ' |')
    return '\n'.join(lines)


def fill(page, body):
    """The text of the page with `body` between the two markers."""
    if page.count(START) != 1 or page.count(END) != 1 or page.index(START) > page.index(END):
        raise ValueError(f'{PAGE} needs the marker {START} once and the marker {END} once after it')
    head, rest = page.split(START)
    return f'{head}{START}\n\n{body}\n\n{END}{rest.split(END)[1]}'


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1], help='The checkout that holds the catalog')
    parser.add_argument('--check', action='store_true',
                        help='Write nothing; exit 1 when the table is stale or a card disagrees with its suite file')
    parser.add_argument('--size', action='store_true', help='Print the items needed for --discordant and --difference; read no file')
    parser.add_argument('--discordant', type=float, help='With --size: the share of items that two setups answer differently')
    parser.add_argument('--difference', type=float, help='With --size: the difference in pass rate to detect')
    args = parser.parse_args(argv)
    try:
        if args.size:
            if args.discordant is None or args.difference is None:
                raise ValueError('--size needs --discordant and --difference')
            print(suites.items_needed(args.discordant, args.difference))
            return 0
        cards = suites.load(args.root)
        target = Path(args.root) / PAGE
        page = target.read_text(encoding='utf-8')
        updated = fill(page, block(cards))
        problems = suites.check(args.root, cards)
    except (OSError, ValueError) as exc:
        print(f'suite_cards: {exc}', file=sys.stderr)
        return 2
    for problem in problems:
        print(problem, file=sys.stderr)
    if args.check:
        if updated != page:
            print(f'{PAGE} needs an update: run python scripts/suite_cards.py', file=sys.stderr)
        elif not problems:
            print(f'{PAGE} is up to date.')
        return 1 if problems or updated != page else 0
    if updated != page:
        target.write_text(updated, encoding='utf-8', newline='\n')
        print(f'Updated {PAGE}.')
    else:
        print(f'{PAGE} is up to date.')
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
