"""Proxy calibration: how far a blind human review supports an automated quality score, declared in catalog/proxy-calibration.json.

An entry names an experiment, its automated score (the proxy) and the quality column of the top five that rests on it.
Its status is `pending` until a blind review of a sample of outputs has been compared with the proxy. Then the owner of
the repository records `keep`, `re-weight` or `demote` with the figures of the published report. The statistics of that
comparison, the stratified draw of the sample and the report are here, so that every experiment computes them alike. A
report is two flat files, docs/results/proxy-calibration/<experiment>.md and its .json twin, and holds counts only. The
catalog file holds no figure that the published report does not hold: `check` compares them.
"""
from __future__ import annotations

import datetime
from fractions import Fraction
import hashlib
import json
from pathlib import Path, PurePosixPath
import re

from llm_eval.common import finite_number, read_json
from llm_eval.core.contracts import fields, identifier, integer

FILE = 'catalog/proxy-calibration.json'
REPORTS = 'docs/results/proxy-calibration'
# pending: no blind review has been compared with the proxy. keep: the review supports the proxy as it is. re-weight: the
# proxy stays with a change that the note states. demote: the review does not support it; the column stays as a diagnostic.
STATUSES = ('pending', 'keep', 're-weight', 'demote')
REQUIRED = ('experiment', 'proxy', 'metric', 'status')
# The fields of a decision: required for every status but `pending`, and refused there.
DECISION = ('decided_on', 'report', 'reviewed_items', 'sampled_from', 'reviewers', 'raw_agreement', 'kappa')
OPTIONAL = ('note',)
# The figures of a decided entry that `check` compares with the JSON twin of its report.
FIGURES = ('reviewed_items', 'sampled_from', 'reviewers', 'raw_agreement', 'kappa')
OUTCOMES = ('pass', 'fail')      # the two verdicts of a proxy and of a reviewer, in the order of every table
DECISION_SENTENCE = ('This report does not decide. The owner of the repository records keep, re-weight or demote for this proxy in '
                     'catalog/proxy-calibration.json.')


def _line(value, name):
    if not isinstance(value, str) or not value.strip() or '\n' in value or '\r' in value:
        raise ValueError(name + ' must be one line of text')
    return value


def _date(value):
    """True for a calendar date written as YYYY-MM-DD."""
    if not isinstance(value, str) or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', value):
        return False
    try:
        datetime.date.fromisoformat(value)
    except ValueError:
        return False
    return True


def report_path(experiment):
    """The repository path of the report of an experiment; its JSON twin has the suffix .json."""
    return f'{REPORTS}/{experiment}.md'


def _entry(entry):
    """The rules of one entry. `validate` adds the rule that holds between entries."""
    fields(entry, {*REQUIRED, *DECISION, *OPTIONAL}, REQUIRED)
    identifier(entry['experiment'])
    _line(entry['proxy'], 'proxy')
    _line(entry['metric'], 'metric')
    if entry['status'] not in STATUSES:
        raise ValueError('status must be one of: ' + ', '.join(STATUSES))
    present = [key for key in DECISION if key in entry]
    if entry['status'] == 'pending':
        if present:
            raise ValueError('A pending entry has no decision field: ' + ', '.join(present))
    else:
        if len(present) < len(DECISION):
            raise ValueError('A decided entry needs: ' + ', '.join(key for key in DECISION if key not in entry))
        if not _date(entry['decided_on']):
            raise ValueError('decided_on must be a date as YYYY-MM-DD')
        if entry['report'] != report_path(entry['experiment']):
            raise ValueError(f'report must be {REPORTS}/<experiment>.md')
        integer(entry['reviewed_items'], 'reviewed_items', 1, 10 ** 9)
        integer(entry['sampled_from'], 'sampled_from', 1, 10 ** 9)
        if entry['sampled_from'] < entry['reviewed_items']:      # the reviewed outputs are part of those the sample was drawn from
            raise ValueError('sampled_from cannot be below reviewed_items')
        if type(entry['reviewers']) is not int or entry['reviewers'] not in (1, 2):
            raise ValueError('reviewers must be 1 or 2')
        finite_number(entry['raw_agreement'], 'raw_agreement', 0, 1)
        if entry['kappa'] is not None:      # null: kappa is undefined for the reviewed sample
            finite_number(entry['kappa'], 'kappa', -1, 1)
    if 'note' in entry:
        _line(entry['note'], 'note')
    elif entry['status'] == 're-weight':      # or the page could not tell a re-weighting from keep
        raise ValueError('A re-weight entry needs a note that says what changes')


def validate(data):
    fields(data, {'schema_version', 'proxies'}, {'schema_version', 'proxies'})
    if type(data['schema_version']) is not int or data['schema_version'] != 1 or not isinstance(data['proxies'], list):
        raise ValueError('Proxy calibration needs schema_version 1 and a list of proxies')
    seen = set()
    for entry in data['proxies']:
        try:
            _entry(entry)
        except ValueError as exc:
            named = f" {entry['experiment']}" if isinstance(entry, dict) and isinstance(entry.get('experiment'), str) else ''
            raise ValueError(f'Proxy calibration entry{named}: {exc}') from exc
        if entry['experiment'] in seen:      # one decision per experiment, or a table could not name its state
            raise ValueError('Two proxy calibration entries for one experiment: ' + entry['experiment'])
        seen.add(entry['experiment'])
    return data


def load(root):
    """The proxy calibration entries of a checkout, in the order of the file; none when the file is absent."""
    path = Path(root) / FILE
    if not path.is_file():
        return []
    try:
        return validate(read_json(path))['proxies']
    except ValueError as exc:      # the page build prints this one line: it must say which file is wrong
        raise ValueError(f'{FILE}: {exc}') from exc


def by_experiment(entries):
    """Experiment ID to its entry."""
    return {entry['experiment']: entry for entry in entries}


def _same(recorded, published):
    """True when a figure of the catalog is the figure of the report: both null, or two equal numbers."""
    if recorded is None or published is None:
        return recorded is None and published is None
    return all(isinstance(value, (int, float)) and not isinstance(value, bool) for value in (recorded, published)) and recorded == published


def check(root, entries):
    """The problems of the entries against a checkout, one sentence each; none when the entries hold. For every entry: its
    experiment has a folder. For a decided entry: its report and the JSON twin of the report exist, the twin is the
    report of this experiment, and each figure of FIGURES is the same in the entry and in the twin. So the top five never
    show a figure that the published report does not hold."""
    root, problems = Path(root), []
    for entry in entries:
        name = entry['experiment']
        if not (root / 'experiments' / name).is_dir():
            problems.append(f'{name}: no experiment {name} in the repository')
        if entry['status'] == 'pending':
            continue
        relative = PurePosixPath(entry['report'])
        twin = relative.with_suffix('.json')
        if not root.joinpath(*relative.parts).is_file():
            problems.append(f'{name}: {relative.as_posix()} is missing')
        if not root.joinpath(*twin.parts).is_file():
            problems.append(f'{name}: {twin.as_posix()} is missing')
            continue
        try:
            data = read_json(root.joinpath(*twin.parts))
        except ValueError:
            data = None
        if not isinstance(data, dict):
            problems.append(f'{name}: {twin.as_posix()} is not a JSON object')
            continue
        if data.get('experiment') != name:
            problems.append(f'{name}: {twin.as_posix()} is the report of another experiment')
        for key in FIGURES:
            if key not in data or not _same(entry[key], data[key]):
                found = json.dumps(data[key]) if key in data else 'absent'
                problems.append(f'{name}: {key} is {json.dumps(entry[key])} in the catalog and {found} in {twin.as_posix()}')
    return problems


# Statistics ----------------------------------------------------------------------------------------------------------

def confusion(pairs):
    """The four counts of pairs (proxy passed, reviewer passed), the proxy first: `pass_pass`, `pass_fail`, `fail_pass` and
    `fail_fail`. `pass_fail` counts the outputs that the proxy passed and the reviewer failed."""
    counts = {first + '_' + second: 0 for first in OUTCOMES for second in OUTCOMES}
    for pair in pairs:
        proxy, reviewer = pair
        if type(proxy) is not bool or type(reviewer) is not bool:
            raise ValueError('A pair holds two booleans: proxy passed, reviewer passed')
        counts[OUTCOMES[not proxy] + '_' + OUTCOMES[not reviewer]] += 1
    return counts


def raw_agreement(pairs):
    """The exact share of the pairs whose two verdicts are equal, as a Fraction; None without a pair."""
    counts = confusion(pairs)
    total = sum(counts.values())
    return Fraction(counts['pass_pass'] + counts['fail_fail'], total) if total else None


def cohen_kappa(pairs):
    """Cohen's kappa of the pairs, exact, as a Fraction. None when it is undefined: there is no pair, or the expected
    agreement is 1, which is when both sides gave one and the same verdict to every item. The formula is that of
    `grading.agreement` of the legal experiment: observed agreement minus expected, over one minus expected."""
    counts = confusion(pairs)
    total = sum(counts.values())
    if not total:
        return None
    observed = Fraction(counts['pass_pass'] + counts['fail_fail'], total)
    first, second = counts['pass_pass'] + counts['pass_fail'], counts['pass_pass'] + counts['fail_pass']
    expected = Fraction(first, total) * Fraction(second, total) + Fraction(total - first, total) * Fraction(total - second, total)
    return None if expected == 1 else (observed - expected) / (1 - expected)


def rounded(value):
    """A statistic as a report and the catalog hold it: six decimals; None stays None. Rounding is for output only."""
    return None if value is None else round(float(value), 6)


def _rank(seed, text):
    """The place of a name in a draw: the SHA-256 of the seed and the name, then the name itself."""
    return hashlib.sha256(f'{seed}:{text}'.encode('utf-8')).hexdigest(), text


def allocate(strata, total, seed):
    """A deterministic stratified draw of `total` items. `strata` maps (proxy outcome, model) to the keys of its candidate
    items; outcome, model and keys are nonempty strings, and a key occurs once.
    The total is split as evenly as possible over the proxy outcomes that have candidates: one item at a time goes to each
    outcome in turn, in the order of the SHA-256 of seed and outcome, and an outcome whose candidates are used up leaves
    the turn, so the others get the rest. Within an outcome the draw goes round the models in the order of the SHA-256 of
    seed and model name, one item per model per round, each model's items in the order of the SHA-256 of seed and item
    key, until the share of the outcome is reached. No random generator is used: the same seed gives the same sample on
    every system and Python version, whatever the order of `strata`. A total above the number of candidates draws them all.
    Returns (keys, table): the chosen keys, and one row per stratum with `outcome`, `model`, `candidates` and `drawn`,
    sorted by outcome and model."""
    if type(total) is not int or total < 1:
        raise ValueError('A sample needs a size of at least 1')
    if type(seed) is not int:
        raise ValueError('A sample needs an integer seed')
    pools, sizes, seen = {}, {}, set()
    for stratum, keys in strata.items():
        if not isinstance(stratum, tuple) or len(stratum) != 2 or any(not isinstance(part, str) or not part for part in stratum):
            raise ValueError('A stratum is named by a proxy outcome and a model')
        keys = list(keys)
        if any(not isinstance(key, str) or not key for key in keys) or len(set(keys)) != len(keys) or seen.intersection(keys):
            raise ValueError('Item keys are distinct nonempty strings')
        seen.update(keys)
        sizes[stratum] = len(keys)
        if keys:
            pools.setdefault(stratum[0], {})[stratum[1]] = sorted(keys, key=lambda key: _rank(seed, key))
    outcomes = sorted(pools, key=lambda outcome: _rank(seed, outcome))
    capacity = {outcome: sum(len(keys) for keys in pools[outcome].values()) for outcome in outcomes}
    share = dict.fromkeys(outcomes, 0)
    left = min(total, sum(capacity.values()))
    while left:      # every turn gives at least one item: `left` never exceeds the candidates that remain
        for outcome in outcomes:
            if left and share[outcome] < capacity[outcome]:
                share[outcome] += 1
                left -= 1
    chosen, drawn = [], {}
    for outcome in outcomes:
        models = sorted(pools[outcome], key=lambda model: _rank(seed, model))
        taken = depth = 0
        while taken < share[outcome]:      # round `depth` takes item `depth` of every model that has one
            for model in models:
                if taken < share[outcome] and depth < len(pools[outcome][model]):
                    chosen.append(pools[outcome][model][depth])
                    drawn[outcome, model] = drawn.get((outcome, model), 0) + 1
                    taken += 1
            depth += 1
    table = [{'outcome': outcome, 'model': model, 'candidates': sizes[outcome, model], 'drawn': drawn.get((outcome, model), 0)}
             for outcome, model in sorted(sizes)]
    return chosen, table


# The report ----------------------------------------------------------------------------------------------------------

def sampling_summary(table):
    """The sampling table of `allocate` without the model names: per proxy outcome its candidates, the items drawn, the
    models that have candidates and the models that an item was drawn from. Every outcome of OUTCOMES has a row."""
    names = [*OUTCOMES, *sorted({row['outcome'] for row in table} - set(OUTCOMES))]
    rows = []
    for outcome in names:
        part = [row for row in table if row['outcome'] == outcome]
        rows.append({'outcome': outcome, 'candidates': sum(row['candidates'] for row in part), 'drawn': sum(row['drawn'] for row in part),
                     'models': sum(1 for row in part if row['candidates']), 'models_drawn': sum(1 for row in part if row['drawn'])})
    return rows


def _percent(value):
    return 'undefined' if value is None else f'{float(value):.1%}'


def _kappa(value):
    return 'undefined' if value is None else f'{float(value):.3f}'


def _compared(pairs):
    """The figures of one comparison of pass and fail verdicts: the confusion counts, raw agreement and kappa."""
    pairs = list(pairs)
    return {'confusion': confusion(pairs), 'raw_agreement': rounded(raw_agreement(pairs)), 'kappa': rounded(cohen_kappa(pairs))}


def report(experiment, proxy, items, sampling, *, seed, size, sampled_from, unit, rubric_version, generator, verdict_rule, blind,
           measures=(), notes=(), extra=None):
    """(Markdown text, data of the JSON twin) of the proxy calibration report of one experiment. Counts only.
    `items` holds one entry per drawn output: `outcome` (the proxy verdict, `pass` or `fail`), `verdicts` (reviewer label
    to True for a pass, for each reviewer who judged the output; labels are A and B, never a reviewer token) and `measures`
    (reviewer label to the counts of the rubric, by name). `sampling` is the table of `allocate`; its model names are
    counted and never printed. `unit` names the outputs that the sample was drawn from, `sampled_from` counts them.
    `measures` lists (name, column heading) of the rubric counts whose means the report gives by proxy outcome.
    An output is reviewed when at least one reviewer judged it. The reviewer verdict of an output is the verdict of its
    reviewers when they agree, or of its one reviewer. An output on which two reviewers differ counts as not agreed and
    is left out of the comparison with the proxy; the report gives the count. `extra` adds keys to the twin."""
    labels = sorted({label for item in items for label in item['verdicts']})
    if not labels:
        raise ValueError('No drawn output has a complete review')
    if len(labels) > 2:
        raise ValueError('A proxy calibration compares at most two reviewers')
    reviewed = [item for item in items if item['verdicts']]
    split = [item for item in reviewed if len(set(item['verdicts'].values())) > 1]
    agreed = [item for item in reviewed if len(set(item['verdicts'].values())) == 1]
    combined = _compared((item['outcome'] == 'pass', next(iter(item['verdicts'].values()))) for item in agreed)
    by_reviewer = []
    for label in labels:
        judged = [item for item in items if label in item['verdicts']]
        by_reviewer.append({'reviewer': label, 'reviewed_items': len(judged),
                            **_compared((item['outcome'] == 'pass', item['verdicts'][label]) for item in judged)})
    between = None
    if len(labels) == 2:
        both = [item for item in items if len(item['verdicts']) == 2]
        pairs = [(item['verdicts'][labels[0]], item['verdicts'][labels[1]]) for item in both]
        between = {'items': len(both), 'agreed': len(both) - len(split), 'raw_agreement': rounded(raw_agreement(pairs)),
                   'kappa': rounded(cohen_kappa(pairs))}
    means = []
    for outcome in OUTCOMES:
        judgments = [counts for item in items if item['outcome'] == outcome for counts in item.get('measures', {}).values()]
        means.append({'outcome': outcome, 'judgments': len(judgments),
                      'means': {name: rounded(Fraction(sum(counts[name] for counts in judgments), len(judgments))) if judgments else None
                                for name, _ in measures}})
    summary = sampling_summary(sampling)
    models = len({row['model'] for row in sampling if row['candidates']})
    models_sampled = len({row['model'] for row in sampling if row['drawn']})
    data = {'schema_version': 1, 'kind': 'proxy-calibration-report', 'experiment': experiment, 'proxy': proxy, 'rubric_version': rubric_version,
            'seed': seed, 'size': size, 'sampled_from': sampled_from, 'sampled_items': len(items), 'reviewed_items': len(reviewed),
            'reviewers': len(labels), 'not_agreed_items': len(split), 'compared_items': len(agreed), 'models': models,
            'models_sampled': models_sampled, 'sampling': summary, **combined, 'by_reviewer': by_reviewer, 'between_reviewers': between,
            'measures': means}
    for key, value in (extra or {}).items():
        if key in data:
            raise ValueError('A report key is given twice: ' + key)
        data[key] = value

    counts = combined['confusion']
    same = counts['pass_pass'] + counts['fail_fail']
    lines = [f'# Proxy calibration: {experiment}', '', f'<!-- Generated by {generator} -->', '',
             f'This report compares the automated score `{proxy}` of the {experiment} experiment with a blind review of a sample of its '
             'outputs. It holds counts only: no output text, no model name and no reviewer identity.', '',
             '## Sample', '',
             f'{len(items):,} of {sampled_from:,} {unit} were drawn, with seed {seed} and a requested size of {size}. Models with such '
             f'outputs: {models:,}. Models in the sample: {models_sampled:,}. The size is split as evenly as possible over the two proxy '
             'outcomes. Within an outcome the draw goes round the models, one output per model per round. A sample of this size says '
             'nothing about one model, so no model is named.', '',
             '| Proxy outcome | Candidates | Drawn | Models with candidates | Models drawn from |', '|---|---:|---:|---:|---:|']
    lines += [f"| {row['outcome']} | {row['candidates']:,} | {row['drawn']:,} | {row['models']:,} | {row['models_drawn']:,} |" for row in summary]
    lines += ['', '## Reviewed denominator', '',
              f'**{len(reviewed):,} of {sampled_from:,} {unit} were reviewed; every other output is still awaiting human review.** '
              f'{len(items) - len(reviewed):,} of the {len(items):,} drawn outputs have no complete review. Rubric version: `{rubric_version}`.',
              '', '## Proxy against reviewer', '', verdict_rule, '', blind, '']
    if len(labels) == 2:
        lines += [f'Two reviewers, A and B, judged the outputs. An output that both judged counts with their common verdict, and an output '
                  f'that one of them judged counts with that verdict. An output on which the two verdicts differ counts as not agreed and '
                  f'is left out of the comparison with the proxy: {len(split):,} of the {len(reviewed):,} reviewed outputs. The comparison '
                  f'covers the other {len(agreed):,}.', '']
    else:
        lines += [f'One reviewer judged the outputs. The comparison with the proxy covers the {len(agreed):,} reviewed outputs.', '']
    lines += ['| | Reviewer: pass | Reviewer: fail |', '|---|---:|---:|',
              f"| Proxy: pass | {counts['pass_pass']:,} | {counts['pass_fail']:,} |",
              f"| Proxy: fail | {counts['fail_pass']:,} | {counts['fail_fail']:,} |", '',
              f"Raw agreement: {_percent(combined['raw_agreement'])} ({same:,} of {len(agreed):,}). Cohen's kappa: {_kappa(combined['kappa'])}. "
              'Kappa is undefined when no output is compared, or when proxy and reviewer gave one and the same verdict to every output.', '']
    if len(labels) == 2:
        lines += ['Each reviewer alone, over the outputs that this reviewer judged:', '',
                  '| Reviewer | Outputs | Proxy pass, reviewer pass | Proxy pass, reviewer fail | Proxy fail, reviewer pass | '
                  "Proxy fail, reviewer fail | Raw agreement | Cohen's kappa |", '|---|---:|---:|---:|---:|---:|---:|---:|']
        for row in by_reviewer:
            cells = row['confusion']
            lines.append(f"| {row['reviewer']} | {row['reviewed_items']:,} | {cells['pass_pass']:,} | {cells['pass_fail']:,} | {cells['fail_pass']:,} | "
                         f"{cells['fail_fail']:,} | {_percent(row['raw_agreement'])} | {_kappa(row['kappa'])} |")
        lines += ['', '## Reviewer against reviewer', '',
                  f"Both reviewers judged {between['items']:,} outputs and gave the same verdict on {between['agreed']:,} of them. Raw agreement: "
                  f"{_percent(between['raw_agreement'])}. Cohen's kappa: {_kappa(between['kappa'])}.", '']
    else:
        lines += ['## Reviewer against reviewer', '', 'One reviewer judged the outputs: no agreement between reviewers can be given.', '']
    if measures:
        lines += ['## Rubric means by proxy outcome', '',
                  'A judgment is one output as one reviewer judged it. Each mean is over the judgments of the outputs with that proxy outcome.', '',
                  '| Proxy outcome | Judgments | ' + ' | '.join(heading for _, heading in measures) + ' |', '|---|---:|' + '---:|' * len(measures)]
        for row in means:
            cells = ['–' if row['means'][name] is None else f"{row['means'][name]:.2f}" for name, _ in measures]
            lines.append(f"| {row['outcome']} | {row['judgments']:,} | " + ' | '.join(cells) + ' |')
        lines.append('')
    if notes:
        lines += ['## Notes', '']
        for note in notes:
            lines += [note, '']
    lines += ['## Decision', '', DECISION_SENTENCE]
    return '\n'.join(lines) + '\n', data


def write_report(folder, experiment, markdown, data):
    """Write `<experiment>.md` and its `.json` twin into `folder`, as UTF-8 with LF on every system. Returns the two paths.
    Both files are written beside their places first and then moved, so a failure while writing leaves an existing
    report as it was. No temporary file stays behind. Should the second move fail after the first, the error says that
    the page and the twin no longer belong together."""
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    page, twin = folder / f'{experiment}.md', folder / f'{experiment}.json'
    contents = ((page, markdown.replace('\r\n', '\n').encode('utf-8')),
                (twin, (json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False, allow_nan=False) + '\n').encode('utf-8')))
    temporaries = [target.with_name(target.name + '.tmp') for target, _ in contents]
    moved = 0
    try:
        for temporary, (_, content) in zip(temporaries, contents):
            temporary.write_bytes(content)
        for temporary, (target, _) in zip(temporaries, contents):
            temporary.replace(target)
            moved += 1
    except OSError as exc:
        for temporary in temporaries:
            temporary.unlink(missing_ok=True)
        if moved == 1:      # the page is new and the twin is not
            raise OSError(f'{page.name} was replaced and {twin.name} was not ({exc}): write the report again') from exc
        raise
    return page, twin
