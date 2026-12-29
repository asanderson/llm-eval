"""Proxy calibration of the legal models experiment: plan a blind sample over review packets and compare the deterministic
verdict with the reviews of that sample.

    python -m llm_eval.experiments.legal_models.proxy_calibration plan --manifest NAME=review-key.json [...] \
        --score-detail NAME=score-detail.jsonl [...] --output DIR --seed N [--size 30] [--arm ARM ...]
    python -m llm_eval.experiments.legal_models.proxy_calibration report --plan DIR/plan.json --manifest NAME=review-key.json [...] \
        --score-detail NAME=score-detail.jsonl [...] --review NAME=review.json [...] --output DIR

This module stands beside the review path of `grading` and changes no gate, projection or scorer. It reads three kinds
of operator file. A review key is the private key table that `grading packet` writes for one output manifest; NAME is
the operator's name of the model of that manifest. A score detail is `local/score-detail.jsonl` of a `score` attempt of
the same manifest: its metadata must name the manifest digest of the key, a suite of the reviewed list of
`contracts.approved_suites`, whose grader outcomes may leave the plugin, and the rubric version of that suite. A review
is an ordinary review file of the packet, read by `grading.load_review`; its rubric version must be that of the suite.

The proxy is the deterministic verdict of an output: `grading.all_pass` of its score-detail record without a review, which
is what `grading.aggregate` counts as `all_pass_deterministic`: every criterion passes and the record has no critical
code. The reviewer verdict of an output exists when its review is complete, which is `grading.review_status` giving
`reviewed`: a verdict on all four pending dimensions and an adjudication of every critical code. It is a pass when every
dimension passes and no critical code is upheld. That is the pass rule of `all_pass_reviewed` without its deterministic
criteria, which are the proxy's own part. The reviewer of a legal packet sees the critical codes of an item, because the
review adjudicates them: the review is blind to the model and the arm, not to the proxy's flags.

`plan` writes `plan.json`, which is private, and `worklist.json` for the reviewers: per packet digest the item ids to
review, without a name. The reviewer fills the ordinary review file of each packet for those items, and the `score` path
with `review_file` and `review_key` takes it as before. `report` writes `legal-models.md` and `legal-models.json`, counts
only, to the folder that the operator names, never inside a repository. A legal report is published only with the
written consent of the repository owner.
"""
from __future__ import annotations

import argparse
from pathlib import Path
import sys

from llm_eval import proxy_calibration
from llm_eval.core.contracts import atomic_json, fields

from . import contracts, grading

EXPERIMENT = 'legal-models'
PROXY = 'all_pass_deterministic'
PLAN_KEYS = ('schema_version', 'kind', 'seed', 'size', 'arms', 'sampled_from', 'unscored', 'sampling', 'packets')
PACKET_KEYS = ('name', 'packet_sha256', 'output_manifest_sha256', 'item_ids')
# The counts of one review of one output whose means the report gives by proxy outcome.
MEASURES = (('failed_dimensions', 'Failed dimensions'), ('upheld_critical_codes', 'Upheld critical codes'))
CONSENT = 'A legal report is published only with the written consent of the repository owner.'
VERDICT_RULE = ('The proxy verdict of an output is pass when every deterministic criterion passes and the output has no critical code '
                '(`all_pass_deterministic` on a record without a review). The reviewer verdict exists when the review of the output is '
                'complete: a verdict on all four pending dimensions and an adjudication of every critical code. It is pass when every '
                'dimension passes and no critical code is upheld. This is the pass rule of `all_pass_reviewed` without the deterministic '
                'criteria, which are the part of the proxy.')
BLIND = ('The review was blind to the model, the arm and the deployment. It was not blind to the flags of the proxy: the packet shows the '
         'critical codes of each output, because the review adjudicates them.')


def read_key(path):
    """The private key table of `grading packet`, after the checks on the shape that this module reads."""
    key, _ = contracts.read_json_strict(path)
    fields(key, grading.KEY_KEYS, grading.KEY_KEYS)
    if type(key['schema_version']) is not int or key['schema_version'] != 1 or key['kind'] != 'legal-review-key':
        raise ValueError('Not a review key v1')
    if not isinstance(key['items'], list) or not isinstance(key['packet_sha256'], str) or not isinstance(key['output_manifest_sha256'], str):
        raise ValueError('Malformed review key')
    ids, positions = set(), set()
    for item in key['items']:
        fields(item, grading.KEY_ITEM_KEYS, grading.KEY_ITEM_KEYS)
        position = (item['matter_id'], item['arm'], item['repetition'])
        if not all(isinstance(item[name], str) and item[name] for name in ('item_id', 'matter_id', 'arm')) or type(item['repetition']) is not int:
            raise ValueError('Malformed review key item')
        if item['item_id'] in ids or position in positions:
            raise ValueError('Review key repeats an item')
        ids.add(item['item_id'])
        positions.add(position)
    return key


class Details(dict):
    """The score-detail records of one score attempt, by (matter_id, arm, repetition). `rubric_version` is that of the suite
    which the attempt scored; None for records that were not read from an attempt."""
    rubric_version = None


def read_details(path, key):
    """{(matter_id, arm, repetition): score-detail record} of `local/score-detail.jsonl` of a score attempt, as Details.
    The metadata of that attempt must name the output manifest of the key: the detail of another manifest is refused. It
    must name an approved suite: the counts of this module are grader outcomes, which may leave the plugin only for the
    suites of the reviewed list. And it must name the rubric version of the suite, which the reviews are held to."""
    path = Path(path)
    try:
        metadata, _ = contracts.read_json_strict(path.parent.parent / 'metadata.json')
        lines = contracts.read_jsonl(path)
    except OSError:
        raise ValueError('Score detail is not in a score attempt: name the local/score-detail.jsonl of the attempt') from None
    inference = metadata.get('inference') if isinstance(metadata, dict) else None
    if not isinstance(inference, dict) or inference.get('output_manifest_sha256') != key['output_manifest_sha256']:
        raise ValueError('Score detail belongs to another output manifest')
    if metadata.get('suite_lock_sha256') not in contracts.approved_suites():
        raise ValueError('Proxy calibration reads approved suites only: the grader outcomes of another suite may not leave the plugin')
    if not isinstance(metadata.get('rubric_version'), str) or not metadata['rubric_version']:
        raise ValueError('Score attempt names no rubric version')
    records = Details()
    records.rubric_version = metadata['rubric_version']
    for record in lines:
        if not isinstance(record, dict) or any(name not in record for name in ('matter_id', 'arm', 'repetition', 'grading_status')):
            raise ValueError('Malformed score-detail record')
        position = _position(record)
        if position in records:
            raise ValueError('Score detail repeats a record')
        records[position] = record
    return records


def _plain(record):
    """A score-detail record as the scorer gives it without a review: no reviewed dimension and no dismissed code."""
    return {**record, 'reviewed_dimensions': {}, 'dismissed': []}


def proxy_pass(record):
    """The deterministic verdict of a scored record: every criterion passes and it has no critical code."""
    return grading.all_pass(_plain(record))


def critical(record):
    """The critical codes of a record, the grader's and the verifier's together: those that a review adjudicates."""
    return grading.standing_critical(_plain(record))


def reviewer_verdict(record, judged):
    """None while the review of an output is not complete, else True for a pass. `judged` is the item that
    `grading.load_review` holds for the output. Complete: `grading.review_status` gives `reviewed`. A pass: every pending
    dimension passes and no critical code of the record is upheld."""
    codes = critical(record)
    if not judged or grading.review_status(None, codes, judged) != 'reviewed':
        return None
    return set(judged['verdicts'].values()) == {'pass'} and not any(judged['adjudications'][code] for code in codes)


def _position(item):
    return item['matter_id'], item['arm'], item['repetition']


def _drawn_only(review, item_ids):
    """A review cut to the items of the plan: what a reviewer judged elsewhere in the packet is no part of the sample."""
    return {**review, 'verdicts': [entry for entry in review['verdicts'] if entry['item_id'] in item_ids],
            'adjudications': [entry for entry in review['adjudications'] if entry['item_id'] in item_ids]}


def plan(sources, size, seed, arms=None):
    """The private plan of a blind sample over the packets of `sources`, {name: (review key, score-detail records)}; the
    name is the operator's name of the model of that output manifest. A candidate is a packet item whose record is scored
    and, with `arms`, whose arm is one of them. The strata are the deterministic verdict by name, and
    `proxy_calibration.allocate` draws. The plan lists, per packet, the item ids to review in the order of the packet."""
    if len({key['packet_sha256'] for key, _ in sources.values()}) != len(sources):
        raise ValueError('Two manifests name one packet')
    strata, labels, unscored = {}, {}, 0
    for name, (key, details) in sources.items():
        for item in key['items']:
            if arms and item['arm'] not in arms:
                continue
            record = details.get(_position(item))
            if record is None:
                raise ValueError('Score detail has no record of a packet item')
            if record['grading_status'] != 'scored':      # no grader entry: the proxy has no verdict on this output
                unscored += 1
                continue
            label = name + '/' + item['item_id']
            labels[label] = (name, item['item_id'])
            strata.setdefault(('pass' if proxy_pass(record) else 'fail', name), []).append(label)
    if not labels:
        raise ValueError('No candidate: no packet item has a scored record')
    chosen, table = proxy_calibration.allocate(strata, size, seed)
    drawn = {labels[label] for label in chosen}
    return {'schema_version': 1, 'kind': 'legal-proxy-calibration-plan', 'seed': seed, 'size': size, 'arms': sorted(arms) if arms else None,
            'sampled_from': len(labels), 'unscored': unscored, 'sampling': table,
            'packets': [{'name': name, 'packet_sha256': key['packet_sha256'], 'output_manifest_sha256': key['output_manifest_sha256'],
                         'item_ids': [item['item_id'] for item in key['items'] if (name, item['item_id']) in drawn]}
                        for name, (key, _) in sources.items()]}


def worklist(drawn):
    """What a reviewer gets of a plan: per packet digest the item ids to review, in the order of the digests. No name, no
    outcome and no count of candidates."""
    packets = sorted(drawn['packets'], key=lambda packet: packet['packet_sha256'])
    return {'schema_version': 1, 'kind': 'legal-proxy-calibration-worklist',
            'packets': [{'packet_sha256': packet['packet_sha256'], 'item_ids': packet['item_ids']} for packet in packets if packet['item_ids']]}


def read_plan(path):
    drawn, _ = contracts.read_json_strict(path)
    fields(drawn, PLAN_KEYS, PLAN_KEYS)
    if type(drawn['schema_version']) is not int or drawn['schema_version'] != 1 or drawn['kind'] != 'legal-proxy-calibration-plan':
        raise ValueError('Not a proxy calibration plan v1')
    if not isinstance(drawn['packets'], list) or not isinstance(drawn['sampling'], list) or type(drawn['sampled_from']) is not int:
        raise ValueError('Malformed proxy calibration plan')
    for packet in drawn['packets']:
        fields(packet, PACKET_KEYS, PACKET_KEYS)
        if not isinstance(packet['item_ids'], list):
            raise ValueError('Malformed proxy calibration plan')
    return drawn


def report(drawn, sources, reviews):
    """(Markdown text, data of the JSON twin) of the proxy calibration report. `drawn` is the plan, `sources` as for `plan`,
    and `reviews` maps a name to the reviews of its packet, each as `grading.load_review` gives it. A reviewer is known by
    the reviewer token: the first token in the order of the plan is reviewer A, the second reviewer B, and no token is
    printed. Human reviews only. A review must have the rubric version of the suite that its packet was scored on, where
    the score detail names it (`read_details`); otherwise its rubric version must at least be a version string, so that
    no free text of a hand-filled file reaches the report. Agreement between the reviewers on single verdicts comes from
    `grading.agreement` per packet over the drawn outputs, added up over the packets as exact counts."""
    tokens, version = [], set()
    for packet in drawn['packets']:
        seen = set()
        for review in reviews.get(packet['name'], []):
            if review['reviewer']['kind'] != 'human':
                raise ValueError('A proxy calibration report takes blind human reviews')
            if review['packet_sha256'] != packet['packet_sha256']:
                raise ValueError('Review belongs to another packet than the plan names: ' + packet['name'])
            token = review['reviewer']['reviewer_token']
            if token in seen:
                raise ValueError('Two reviews of one packet by one reviewer: ' + packet['name'])
            seen.add(token)
            scored = getattr(sources[packet['name']][1], 'rubric_version', None) if packet['name'] in sources else None
            if scored is not None and review['rubric_version'] != scored:
                raise ValueError('Review belongs to another rubric version')
            if scored is None and not contracts.REVISION.fullmatch(review['rubric_version']):
                raise ValueError('rubric_version must be a version string')
            version.add(review['rubric_version'])
            if token not in tokens:
                tokens.append(token)
    if set(reviews) - {packet['name'] for packet in drawn['packets']}:
        raise ValueError('A review names a manifest that the plan does not hold')
    if len(tokens) > 2:
        raise ValueError('A proxy calibration compares at most two reviewers')
    if len(version) > 1:
        raise ValueError('The reviews belong to different rubric versions')
    items, verdicts, agreed, critical_splits, adjudication_splits, pairs = [], 0, 0, 0, 0, []
    for packet in drawn['packets']:
        name = packet['name']
        if name not in sources or sources[name][0]['packet_sha256'] != packet['packet_sha256']:
            raise ValueError('The plan names another packet for ' + name)
        key, details = sources[name]
        by_label = {'AB'[tokens.index(review['reviewer']['reviewer_token'])]: review for review in reviews.get(name, [])}
        positions = {item['item_id']: _position(item) for item in key['items']}
        for item_id in packet['item_ids']:
            if item_id not in positions or positions[item_id] not in details:
                raise ValueError('The plan names an item that the key or the score detail does not hold')
            record = details[positions[item_id]]
            codes, entry = critical(record), {'outcome': 'pass' if proxy_pass(record) else 'fail', 'verdicts': {}, 'measures': {}}
            for label, review in by_label.items():
                judged = review['items'].get(positions[item_id])
                verdict = reviewer_verdict(record, judged)
                if verdict is not None:
                    entry['verdicts'][label] = verdict
                    entry['measures'][label] = {'failed_dimensions': sum(value == 'fail' for value in judged['verdicts'].values()),
                                                'upheld_critical_codes': sum(bool(judged['adjudications'][code]) for code in codes)}
            items.append(entry)
        if len(by_label) == 2:
            cut = {label: _drawn_only(review, set(packet['item_ids'])) for label, review in by_label.items()}
            compared = grading.agreement(cut['A'], cut['B'])
            verdicts += compared['n']
            agreed += compared['n'] - len(compared['disagreements'])
            critical_splits += len(compared['critical_disagreements'])
            adjudication_splits += len(compared['adjudication_disagreements'])
            first, second = ({(v['item_id'], v['dimension']): v['verdict'] == 'pass' for v in cut[label]['verdicts']} for label in 'AB')
            pairs += [(first[where], second[where]) for where in sorted(first.keys() & second.keys())]
    notes, extra = [], {'arms': drawn['arms'], 'unscored_items': drawn['unscored']}
    notes.append('Arms of the sample: ' + (', '.join(drawn['arms']) if drawn['arms'] else 'every arm of the packets') + '. '
                 f"{drawn['unscored']:,} packet items have no scored record and are no candidates.")
    if len(tokens) == 2:
        extra['dimension_agreement'] = {'verdicts': verdicts, 'agreed': agreed, 'raw_agreement': proxy_calibration.rounded(proxy_calibration.raw_agreement(pairs)),
                                        'kappa': proxy_calibration.rounded(proxy_calibration.cohen_kappa(pairs)),
                                        'critical_disagreements': critical_splits, 'adjudication_disagreements': adjudication_splits}
        share = extra['dimension_agreement']
        notes.append(f'On single dimension verdicts of the drawn outputs the two reviewers gave {verdicts:,} verdicts on the same output and '
                     f'dimension, and agree on {agreed:,} of them (`grading.agreement` per packet over the drawn outputs, added up): raw agreement '
                     f"{'undefined' if share['raw_agreement'] is None else format(share['raw_agreement'], '.1%')}, Cohen's kappa "
                     f"{'undefined' if share['kappa'] is None else format(share['kappa'], '.3f')}. They differ on the critical flag of "
                     f'{critical_splits:,} verdicts and on {adjudication_splits:,} adjudications of a critical code.')
    notes.append(CONSENT)
    return proxy_calibration.report(
        EXPERIMENT, PROXY, items, drawn['sampling'], seed=drawn['seed'], size=drawn['size'], sampled_from=drawn['sampled_from'],
        unit='valid outputs with a scored record', rubric_version=next(iter(version), None),
        generator='python -m llm_eval.experiments.legal_models.proxy_calibration report', verdict_rule=VERDICT_RULE, blind=BLIND,
        measures=MEASURES, notes=notes, extra=extra)


def _named(values, option, several=False):
    """{NAME: FILE} of the values NAME=FILE of an option; with `several`, {NAME: [FILE, ...]} in the order given."""
    found = {}
    for value in values or []:
        name, _, file = value.partition('=')
        if not name or not file:
            raise ValueError(option + ' takes NAME=FILE')
        if several:
            found.setdefault(name, []).append(file)
        elif name in found:
            raise ValueError(f'{option} names {name} twice')
        else:
            found[name] = file
    return found


def _sources(args):
    keys, details = _named(args.manifest, '--manifest'), _named(args.score_detail, '--score-detail')
    if set(keys) != set(details):
        raise ValueError('Every --manifest needs the --score-detail of the same name, and the reverse')
    sources = {}
    for name, path in keys.items():
        key = read_key(path)
        sources[name] = (key, read_details(details[name], key))
    return sources


def main(argv=None):
    """Plan a blind sample over review packets, or write the proxy calibration report of a reviewed sample. Every file is
    written outside any attempt directory, any directory the report builder scans and any repository."""
    parser = argparse.ArgumentParser(prog='python -m llm_eval.experiments.legal_models.proxy_calibration')
    commands = parser.add_subparsers(dest='command', required=True)
    draw = commands.add_parser('plan', help='draw a blind sample over review packets and write plan.json and worklist.json')
    compare = commands.add_parser('report', help='compare the reviews of a planned sample with the deterministic verdict')
    for command in (draw, compare):
        command.add_argument('--manifest', action='append', required=True, metavar='NAME=FILE',
                             help='the review key of one output manifest, under the name of its model')
        command.add_argument('--score-detail', action='append', required=True, metavar='NAME=FILE',
                             help='local/score-detail.jsonl of a score attempt of the manifest of that name')
        command.add_argument('--output', required=True, help='local directory outside the checkout and campaign attempts')
    draw.add_argument('--size', type=int, default=30, help='the number of outputs to draw; default 30')
    draw.add_argument('--seed', type=int, required=True, help='the seed of the draw; it is recorded in the plan and in the report')
    draw.add_argument('--arm', action='append', help='draw from this arm only; repeat for several arms; by default every arm')
    compare.add_argument('--plan', required=True, help='plan.json of the sample')
    compare.add_argument('--review', action='append', required=True, metavar='NAME=FILE',
                         help='a review file of the packet of that name; give a name twice for two reviewers')
    args = parser.parse_args(argv)
    out = Path(args.output).resolve()
    if args.command == 'plan':
        targets = [contracts.check_output(out / name, 'The proxy calibration plan') for name in ('plan.json', 'worklist.json')]
        if any(target.exists() for target in targets):
            raise ValueError('The output directory holds a plan: a drawn sample is not overwritten')
        drawn = plan(_sources(args), args.size, args.seed, arms=set(args.arm) if args.arm else None)
        atomic_json(targets[0], drawn)
        atomic_json(targets[1], worklist(drawn))
        print(f"Drew {sum(len(packet['item_ids']) for packet in drawn['packets'])} of {drawn['sampled_from']} outputs. "
              'Give the reviewers worklist.json and keep plan.json private.')
        return 0
    for name in (EXPERIMENT + '.md', EXPERIMENT + '.json'):
        contracts.check_output(out / name, 'The proxy calibration report')
    sources, keys = _sources(args), _named(args.manifest, '--manifest')
    named = _named(args.review, '--review', several=True)
    if set(named) - set(sources):
        raise ValueError('Every --review needs the --manifest of the same name')
    reviews = {name: [grading.load_review(path, keys[name]) for path in paths] for name, paths in named.items()}
    markdown, data = report(read_plan(args.plan), sources, reviews)
    page, twin = proxy_calibration.write_report(out, EXPERIMENT, markdown, data)
    print(f'Wrote {page.name} and {twin.name}. {CONSENT}')
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, ValueError) as exc:
        print('Error: ' + str(exc), file=sys.stderr)
        raise SystemExit(2) from None
