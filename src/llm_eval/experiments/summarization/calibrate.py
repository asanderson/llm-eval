"""Calibrate the summary proxy against a blind review: draw the sample, then compare the reviewers with the proxy.

    python -m llm_eval.experiments.summarization.calibrate sample --requests FILE [FILE ...] --suite PATH --output DIR \
        --seed N [--size 30] [--model NAME=FILE ...]
    python -m llm_eval.experiments.summarization.calibrate report --key DIR/key.json --review A.json [--review B.json] \
        --output-root CHECKOUT [--replace]

`sample` reads request rows that hold the output text: the `requests.jsonl` of a local attempt, or the raw records of a
report that was built with outputs, plain or as `.gz`. A candidate is a measured request that succeeded with a valid
summary; equal outputs of one model on one task count once. The model of a row is the `identity.model` of the
`metadata.json` beside a local requests file, the metadata record of the same job and attempt in an export, or the name
that `--model NAME=FILE` gives the file. The draw is stratified by proxy outcome and by model
(`proxy_calibration.allocate`). Three files are written into a new folder outside every checkout of this repository:
`packet.json` for the reviewer, with nothing that names a model, a server, a job, the word budget or the proxy outcome; `key.json`, which
is private and joins the items back; and `review-template.json`, an empty review file.

`report` joins one or two human reviews to the key and writes the proxy calibration report of the experiment, counts
only, below a checkout: docs/results/proxy-calibration/summarization.md and its .json twin. An existing report is replaced
only with --replace. It decides nothing.

The blindness has limits that the packet cannot remove. The citations and the length of a summary are visible, and they
are two of the three conditions of the proxy; the word budget itself stays in the key. And the pilot suite, the scorer
and the published request records are public: with them a reviewer could recompute the proxy outcome of an output, or
match it to a model by its counts. The review is blind for a reviewer who does not use them, and the report says so.
"""
from __future__ import annotations

import argparse
from collections import Counter
import gzip
import hashlib
import json
from pathlib import Path
import re
import secrets
import sys

from llm_eval import proxy_calibration
from llm_eval.common import digest, read_json, repository_root, sha256_file
from llm_eval.core.contracts import fields

from .metrics import score
from .workload import load_suite, strict_json

EXPERIMENT = 'summarization'
PROXY = 'proxy_pass_rate'      # the task score that the top five rank; a request passes it by `quality_pass`
# The rubric of the section "Calibrate the proxy against a blind review" of the experiment README.
RUBRIC_VERSION = 'summarization-review-1'
PACKET, KEY, TEMPLATE = 'packet.json', 'key.json', 'review-template.json'
# What the proxy found in an output, kept in the private key and never in the packet.
PROXY_FIELDS = ('quality_pass', 'within_word_budget', 'summary_words', 'claims', 'cited_claims', 'unknown_citations',
                'key_fact_total', 'key_facts_covered')
REVIEW_KEYS = ('schema_version', 'kind', 'reviewer', 'rubric_version', 'packet_sha256', 'items')
COUNTS = ('supported_claims', 'unsupported_claims', 'omissions', 'critical_errors')
ITEM_KEYS = ('item_id', *COUNTS, 'corrections_needed', 'verdict')
KEY_KEYS = ('schema_version', 'kind', 'packet_sha256', 'rubric_version', 'suite_sha256', 'seed', 'size', 'order_seed', 'sampled_from',
            'skipped', 'sampling', 'items')
KEY_ITEM_KEYS = ('item_id', 'model', 'job_id', 'attempt_id', 'task_id', 'repetition', 'output_sha256', 'proxy')
# The rubric counts whose means the report gives by proxy outcome.
MEASURES = (('critical_errors', 'Critical errors'), ('omissions', 'Omissions'), ('unsupported_claims', 'Unsupported claims'))
TOKEN = re.compile(r'[0-9a-f]{32}')
ITEM_ID = re.compile(r'[0-9a-f]{16}')
VERSION = re.compile(r'[A-Za-z0-9][A-Za-z0-9._-]{0,63}')
VERDICT_RULE = ('The reviewer verdict of an output is pass when the summary needs no correction and has no critical error, by the rubric of '
                'the experiment README. The proxy verdict is pass when the summary is within the word budget, every bullet is cited with '
                'known source IDs and every key fact is matched by a phrase.')
BLIND = ('The review was blind as far as the packet goes: it held the source segments and the bullets of each summary with their citations, '
         'in a shuffled order, and nothing that names a model, a server, a job or the proxy outcome. Two limits remain. The citations and '
         'the length of a summary are visible to the reviewer, and they are two of the three conditions of the proxy. And where the suite, '
         'the scorer or the request records of the sampled runs are public, a reviewer who used them could recompute the proxy outcome of an '
         'output or match it to a model; the blindness then rests on the reviewers not having used them.')


def _records(path):
    """The JSON objects of a JSON Lines file, plain or gzip. Only a newline ends a record: a saved reply may hold U+2028,
    U+2029 or U+0085, where `str.splitlines` would cut."""
    path = Path(path)
    data = path.read_bytes()
    if path.suffix == '.gz':
        data = gzip.decompress(data)
    found = []
    for number, line in enumerate(data.decode('utf-8').split('\n'), 1):
        if not line.strip():
            continue
        try:
            value = json.loads(line)
        except ValueError:
            raise ValueError(f'{path.name}, line {number}: not JSON') from None
        if not isinstance(value, dict):
            raise ValueError(f'{path.name}, line {number}: expected an object')
        found.append(value)
    return found


def _model(data):
    """The model label that a metadata object names: `identity.model` of an attempt's metadata, or of the parameters of a job."""
    if not isinstance(data, dict):
        return None
    parameters = data.get('parameters') if isinstance(data.get('parameters'), dict) else {}
    for holder in (data, parameters):
        identity = holder.get('identity')
        if isinstance(identity, dict) and isinstance(identity.get('model'), str) and identity['model']:
            return identity['model']
    return None


def read_requests(path, model=None):
    """The request rows of one file, each as {'row', 'model', 'job_id', 'attempt_id'}; what is not known is None.
    A file of raw report records (objects with `record_type` and `data`) gives the request records of the latest attempt
    of each job, with the model of the metadata record of the same job and attempt. Any other file is a local
    `requests.jsonl`: its rows get the model of the `metadata.json` beside it, and the job of the `job.json` beside it with
    the name of the folder as the attempt. `model` names the model of every row of the file and takes precedence."""
    path = Path(path)
    records = _records(path)
    found = []
    if any('record_type' in record and 'data' in record for record in records):
        names = {}
        for record in records:
            if record.get('record_type') == 'metadata' and _model(record.get('data')):
                names.setdefault((record.get('job_id'), record.get('attempt_id')), _model(record['data']))
        for record in records:
            if record.get('record_type') != 'request' or not isinstance(record.get('data'), dict) or record.get('latest_attempt') is False:
                continue
            job = (record.get('job_id'), record.get('attempt_id'))
            found.append({'row': record['data'], 'model': model or names.get(job), 'job_id': job[0], 'attempt_id': job[1]})
        return found
    known = job_id = attempt_id = None
    folder = path.resolve().parent
    if (folder / 'metadata.json').is_file():
        known = _model(read_json(folder / 'metadata.json'))
    if (folder / 'job.json').is_file():
        job = read_json(folder / 'job.json')
        if isinstance(job, dict) and isinstance(job.get('job_id'), str):
            job_id, attempt_id = job['job_id'], folder.name
        known = known or _model(job)
    return [{'row': row, 'model': model or known, 'job_id': job_id, 'attempt_id': attempt_id} for row in records]


def candidates(files, suite_path, models=None):
    """(candidates, skipped, suite) over the request files. A candidate is a measured request, no warmup and no fixture
    row, with status `ok`, its output text and a summary that is valid by the scorer of this checkout; one per distinct model, task and
    output, the first in the order of the files. `skipped` counts the rows that are no candidate, by reason. `models`
    maps a resolved file path to the model of its rows. A file that gives no measured, successful row with output text
    is refused: the text is saved only by a case with `save_outputs: true`. Every candidate holds the proxy fields that
    the scorer gives its output now, and its proxy outcome is `pass` or `fail` by `quality_pass`."""
    suite = load_suite(suite_path)
    suite_hash = sha256_file(suite_path)
    tasks = {task['id']: task for task in suite['tasks']}
    found, skipped = {}, Counter()
    for path in files:
        name, with_text, fixture_rows = Path(path).name, 0, 0
        for record in read_requests(path, (models or {}).get(Path(path).resolve())):
            row = record['row']
            if row.get('warmup'):
                skipped['warmup'] += 1
                continue
            if row.get('synthetic'):      # a fixture reply is no output of the model that the fixture names
                skipped['synthetic'] += 1
                fixture_rows += 1
                continue
            if row.get('status') != 'ok':
                skipped['not_ok'] += 1
                continue
            if not isinstance(row.get('output'), str):
                skipped['no_output_text'] += 1
                continue
            with_text += 1
            task = tasks.get(row['task_id']) if isinstance(row.get('task_id'), str) else None
            if task is None:
                raise ValueError(f'{name}: a row names a task that the suite does not hold')
            if row.get('suite_sha256') not in (None, suite_hash):
                raise ValueError(f'{name}: its rows were measured on another suite file')
            scored = score(row['output'], task)
            if not scored['summary_format_valid']:
                skipped['invalid_summary'] += 1
                continue
            output_sha = digest(row['output'].encode('utf-8'))
            if row.get('output_sha256') not in (None, output_sha):
                raise ValueError(f'{name}: an output text does not match its output_sha256')
            if not record['model']:
                raise ValueError(f'{name}: the model of its rows is not known; name it with --model NAME=FILE')
            key = '\t'.join((record['model'], row['task_id'], output_sha))
            if key in found:
                skipped['duplicate_output'] += 1
                continue
            found[key] = {'model': record['model'], 'job_id': record['job_id'], 'attempt_id': record['attempt_id'], 'task_id': row['task_id'],
                          'repetition': row.get('repetition'), 'output_sha256': output_sha,
                          'proxy': {field: scored[field] for field in PROXY_FIELDS}, 'outcome': 'pass' if scored['quality_pass'] else 'fail',
                          'bullets': strict_json(row['output'])['bullets']}
        if not with_text and fixture_rows:
            raise ValueError(f'{name} holds fixture rows only: a fixture reply is no output of a model')
        if not with_text:
            raise ValueError(f'{name} holds no output text of a measured request that succeeded: rerun the case with save_outputs: true '
                             '(published bundles hold no text)')
    return found, skipped, suite


def _folder(output):
    """The resolved folder of a new private sample: outside every checkout of this repository, and without a file in it."""
    folder = Path(output).resolve()
    inside = repository_root(folder)
    if inside is not None:
        raise ValueError(f'The output folder lies in a checkout of this repository ({inside.name}): '
                         'a review packet and its key stay outside the repository')
    if folder.exists() and (not folder.is_dir() or any(folder.iterdir())):
        raise ValueError('The output folder exists and is not empty: a drawn sample is not overwritten')
    return folder


def _write(path, value):
    path.write_bytes((json.dumps(value, indent=2, ensure_ascii=False, allow_nan=False) + '\n').encode('utf-8'))


def sample(files, suite_path, output, *, seed, size=30, models=None, generator=secrets):
    """Draw the blind sample and write `packet.json`, `key.json` and `review-template.json` into `output`; returns the key.
    `generator` gives the item ids (`token_hex`) and the seed of the packet order (`randbits`); by default it is `secrets`,
    so a real packet cannot be guessed from its inputs, and a test passes its own. The items of the packet are in the
    order of the SHA-256 of that order seed and their item id, which says nothing about the draw. Nothing is written
    when an argument is refused."""
    folder = _folder(output)
    found, skipped, suite = candidates(files, suite_path, models)
    if not found:
        raise ValueError('No candidate: no measured request succeeded with a valid summary and its output text')
    strata = {}
    for key, candidate in found.items():
        strata.setdefault((candidate['outcome'], candidate['model']), []).append(key)
    chosen, table = proxy_calibration.allocate(strata, size, seed)
    ids = []
    while len(ids) < len(chosen):
        token = generator.token_hex(8)
        if token not in ids:
            ids.append(token)
    order_seed = generator.randbits(63)
    drawn = sorted(zip(ids, chosen), key=lambda pair: hashlib.sha256(f'{order_seed}:{pair[0]}'.encode('utf-8')).hexdigest())
    tasks = {task['id']: task for task in suite['tasks']}
    packet = {'schema_version': 1, 'kind': 'summarization-review-packet', 'rubric_version': RUBRIC_VERSION,
              'items': [{'item_id': item_id, 'segments': tasks[found[key]['task_id']]['_segments'], 'bullets': found[key]['bullets']}
                        for item_id, key in drawn]}      # no word budget: it is a condition of the proxy, and the rubric does not use it
    packet_sha = digest(packet)
    record = {'schema_version': 1, 'kind': 'summarization-review-key', 'packet_sha256': packet_sha, 'rubric_version': RUBRIC_VERSION,
              'suite_sha256': sha256_file(suite_path), 'seed': seed, 'size': size, 'order_seed': order_seed, 'sampled_from': len(found),
              'skipped': dict(sorted(skipped.items())), 'sampling': table,
              'items': [{'item_id': item_id, **{name: found[key][name] for name in KEY_ITEM_KEYS[1:]}} for item_id, key in drawn]}
    template = {'schema_version': 1, 'kind': 'summarization-review', 'reviewer': {'kind': 'human', 'reviewer_token': '', 'blind': True},
                'rubric_version': RUBRIC_VERSION, 'packet_sha256': packet_sha,
                'items': [{'item_id': item_id, **dict.fromkeys(ITEM_KEYS[1:])} for item_id, _ in drawn]}
    folder.mkdir(parents=True, exist_ok=True)
    for name, value in ((PACKET, packet), (KEY, record), (TEMPLATE, template)):
        _write(folder / name, value)
    return record


def _read(path):
    """A JSON file read strictly: a duplicate key or a nonfinite number is refused."""
    try:
        return strict_json(Path(path).read_text(encoding='utf-8'))
    except ValueError:
        raise ValueError('Invalid JSON: ' + Path(path).name) from None


def load_key(path):
    """The private key of a sample, after the checks on its shape."""
    key = _read(path)
    fields(key, KEY_KEYS, KEY_KEYS)
    if type(key['schema_version']) is not int or key['schema_version'] != 1 or key['kind'] != 'summarization-review-key':
        raise ValueError('Not a summarization review key v1')
    if not isinstance(key['items'], list) or not isinstance(key['sampling'], list) or type(key['sampled_from']) is not int \
            or type(key['seed']) is not int or type(key['size']) is not int \
            or not isinstance(key['suite_sha256'], str) or not re.fullmatch('[0-9a-f]{64}', key['suite_sha256']):
        raise ValueError('Malformed review key')
    seen = set()
    for item in key['items']:
        fields(item, KEY_ITEM_KEYS, KEY_ITEM_KEYS)
        proxy = item['proxy']
        if not isinstance(item['item_id'], str) or not ITEM_ID.fullmatch(item['item_id']) or item['item_id'] in seen \
                or not isinstance(proxy, dict) or type(proxy.get('quality_pass')) is not bool or type(proxy.get('claims')) is not int:
            raise ValueError('Malformed review key item')
        seen.add(item['item_id'])
    for row in key['sampling']:      # the report prints the outcome and adds up the counts
        fields(row, ('outcome', 'model', 'candidates', 'drawn'), ('outcome', 'model', 'candidates', 'drawn'))
        if row['outcome'] not in proxy_calibration.OUTCOMES or not isinstance(row['model'], str) \
                or any(type(row[name]) is not int or row[name] < 0 for name in ('candidates', 'drawn')):
            raise ValueError('Malformed review key sampling row')
    return key


def load_review(path, key):
    """Review file v1 joined to the key of its packet: {'reviewer', 'rubric_version', 'packet_sha256', 'items': {item id:
    judgment}}. Closed key sets and no free text. A review may cover a part of the packet. The rules of the rubric hold
    in every item: the supported and the unsupported claims add up to the bullets of the summary; a critical error is an
    unsupported claim, so there are no more of them; an unsupported claim or an omitted key point needs a correction; and
    the verdict is `pass` exactly when no correction is needed and there is no critical error."""
    review = _read(path)
    fields(review, REVIEW_KEYS, REVIEW_KEYS)
    if type(review['schema_version']) is not int or review['schema_version'] != 1 or review['kind'] != 'summarization-review':
        raise ValueError('Not a summarization review file v1')
    reviewer = review['reviewer']
    fields(reviewer, ['kind', 'reviewer_token', 'blind', 'prompt_version'], ['kind', 'reviewer_token', 'blind'])
    if reviewer['kind'] not in ('human', 'judge') or reviewer['blind'] is not True:
        raise ValueError('A review is blind and by a human or a judge')
    if not isinstance(reviewer['reviewer_token'], str) or not TOKEN.fullmatch(reviewer['reviewer_token']):
        raise ValueError('reviewer_token must be 32 random hex characters from the operator registry')
    prompt = reviewer.get('prompt_version')
    if prompt is not None and not (isinstance(prompt, str) and VERSION.fullmatch(prompt)):
        raise ValueError('prompt_version must be a version string')
    if reviewer['kind'] == 'judge' and prompt is None:
        raise ValueError('A judge review needs its prompt_version')
    if review['rubric_version'] != RUBRIC_VERSION or key['rubric_version'] != RUBRIC_VERSION:
        raise ValueError('Review belongs to another rubric version')
    if review['packet_sha256'] != key['packet_sha256']:
        raise ValueError('Review belongs to another packet')
    if not isinstance(review['items'], list):
        raise ValueError('Review items must be a list')
    bullets = {item['item_id']: item['proxy']['claims'] for item in key['items']}
    items = {}
    for entry in review['items']:
        fields(entry, ITEM_KEYS, ITEM_KEYS)
        item_id = entry['item_id']
        if not isinstance(item_id, str) or item_id not in bullets:
            raise ValueError('Review names an item that is not in its packet')
        if item_id in items:
            raise ValueError('Review repeats an item: ' + item_id)
        for name in COUNTS:
            if type(entry[name]) is not int or entry[name] < 0:
                raise ValueError(name + ' must be a count')
        if type(entry['corrections_needed']) is not bool:
            raise ValueError('corrections_needed must be true or false')
        if entry['verdict'] not in ('pass', 'fail'):
            raise ValueError('verdict must be pass or fail')
        if entry['supported_claims'] + entry['unsupported_claims'] != bullets[item_id]:
            raise ValueError('supported_claims and unsupported_claims must add up to the bullets of the summary')
        if entry['critical_errors'] > entry['unsupported_claims']:
            raise ValueError('critical_errors cannot exceed unsupported_claims')
        if (entry['unsupported_claims'] or entry['omissions']) and not entry['corrections_needed']:
            raise ValueError('corrections_needed must be true when a claim is unsupported or a key point is omitted')
        if (entry['verdict'] == 'pass') != (not entry['corrections_needed'] and not entry['critical_errors']):
            raise ValueError('verdict must be pass exactly when no correction is needed and there is no critical error')
        items[item_id] = {name: entry[name] for name in ITEM_KEYS[1:]}
    return {'reviewer': dict(reviewer), 'rubric_version': review['rubric_version'], 'packet_sha256': review['packet_sha256'], 'items': items}


def report(key, reviews):
    """(Markdown text, data of the JSON twin) of the proxy calibration report, from a key and one or two reviews of its
    packet as `load_review` gives them. The first review is reviewer A, the second reviewer B; no token is printed. The
    report takes blind human reviews: a judge review is refused. Models are counted, never named."""
    if not 1 <= len(reviews) <= 2:
        raise ValueError('A report takes one or two reviews')
    if any(review['reviewer']['kind'] != 'human' for review in reviews):
        raise ValueError('A proxy calibration report takes blind human reviews')
    if len({review['reviewer']['reviewer_token'] for review in reviews}) != len(reviews):
        raise ValueError('Independent reviews require distinct reviewer tokens')
    items = []
    for entry in key['items']:
        verdicts, measures = {}, {}
        for label, review in zip('AB', reviews):
            judged = review['items'].get(entry['item_id'])
            if judged is not None:
                verdicts[label] = judged['verdict'] == 'pass'
                measures[label] = {name: judged[name] for name, _ in MEASURES}
        items.append({'outcome': 'pass' if entry['proxy']['quality_pass'] else 'fail', 'verdicts': verdicts, 'measures': measures})
    return proxy_calibration.report(
        EXPERIMENT, PROXY, items, key['sampling'], seed=key['seed'], size=key['size'], sampled_from=key['sampled_from'],
        unit='distinct valid outputs', rubric_version=RUBRIC_VERSION,
        generator='python -m llm_eval.experiments.summarization.calibrate report', verdict_rule=VERDICT_RULE, blind=BLIND, measures=MEASURES,
        extra={'suite_sha256': key['suite_sha256']})


def main(argv=None):
    parser = argparse.ArgumentParser(prog='python -m llm_eval.experiments.summarization.calibrate', description=__doc__.splitlines()[0])
    commands = parser.add_subparsers(dest='command', required=True)
    draw = commands.add_parser('sample', help='draw a blind sample and write packet.json, key.json and review-template.json')
    draw.add_argument('--requests', nargs='+', required=True, metavar='FILE',
                      help='JSON Lines of request rows with output text: a local requests.jsonl or raw report records, plain or .gz')
    draw.add_argument('--model', action='append', default=[], metavar='NAME=FILE',
                      help='The model of the rows of one of the request files, where the file does not say')
    draw.add_argument('--suite', required=True, help='The suite file that the requests ran on')
    draw.add_argument('--output', required=True, help='A new folder outside every checkout of this repository')
    draw.add_argument('--size', type=int, default=30, help='The number of outputs to draw; default 30')
    draw.add_argument('--seed', type=int, required=True, help='The seed of the draw; it is recorded in the key and in the report')
    compare = commands.add_parser('report', help='compare one or two reviews with the proxy and write the report of counts')
    compare.add_argument('--key', required=True, help='key.json of the sample')
    compare.add_argument('--review', action='append', required=True, metavar='FILE', help='A review file; give it twice for two reviewers')
    compare.add_argument('--output-root', required=True,
                         help='A checkout of this repository; the report goes to docs/results/proxy-calibration/ below it')
    compare.add_argument('--replace', action='store_true', help='Replace a report that exists; without it an existing report is kept')
    args = parser.parse_args(argv)
    try:
        if args.command == 'sample':
            files = [Path(name) for name in args.requests]
            models = {}
            for value in args.model:
                name, _, file = value.partition('=')
                if not name or not file:
                    raise ValueError('--model takes NAME=FILE')
                if Path(file).resolve() not in {path.resolve() for path in files}:
                    raise ValueError('--model names a file that is not among --requests: ' + file)
                models[Path(file).resolve()] = name
            key = sample(files, args.suite, args.output, seed=args.seed, size=args.size, models=models)
            print(f"Drew {len(key['items'])} of {key['sampled_from']} distinct valid outputs into {Path(args.output).resolve()}")
            print(f'Give the reviewer {PACKET} and {TEMPLATE}. Keep {KEY} private.')
            return 0
        root = Path(args.output_root)
        if not (root / 'experiments' / EXPERIMENT).is_dir():
            raise ValueError(f'The output root is no checkout of this repository: it has no experiments/{EXPERIMENT}')
        key = load_key(args.key)
        markdown, data = report(key, [load_review(path, key) for path in args.review])
        folder = root.joinpath(*proxy_calibration.REPORTS.split('/'))
        existing = [name for name in (EXPERIMENT + '.md', EXPERIMENT + '.json') if (folder / name).exists()]
        if existing and not args.replace:      # a catalog entry may hold the figures of the report that is there
            raise ValueError(f"A report exists ({', '.join(existing)}): it is not overwritten; pass --replace to replace it")
        page, twin = proxy_calibration.write_report(folder, EXPERIMENT, markdown, data)
        print(f'Wrote {page} and {twin.name}')
        return 0
    except (OSError, ValueError) as exc:
        print(f'Cannot {args.command}: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
