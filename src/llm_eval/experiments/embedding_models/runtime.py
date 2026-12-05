"""Embed every passage, then answer every query, once per repetition. Every attempt is written, failures included."""
from __future__ import annotations

from contextlib import nullcontext
import json
from pathlib import Path
import sys
import time

from llm_eval.common import digest, write_json
from llm_eval.telemetry import Sampler, host_snapshot
from . import client, metrics
from .settings import PINS, embedding_settings, placeholder, validate_settings
from .vectors import dot, ranking, tie_order
from .workload import load_suite

BENCHMARK = 'embedding-retrieval-v1'
TOP = 10
SAME = 1 - 1e-6      # above this cosine, two inputs produced the same vector
TIMING_SCOPE = ('Client wall time of one request, from sending it to the parsed reply. Indexing embeds every passage in '
                'batches of embedding.batch_size; a query is embedded alone. Ranking and scoring run after the timer '
                'stops. Three probe requests come before the measurement; the first of them can include model loading.')


class IndexUnavailable(RuntimeError):
    """The passages of this repetition were not all embedded, so none of its queries can be ranked."""


class FirstRequestFailed(RuntimeError):
    """The server did not embed the longest input, so nothing can be measured."""


class InputsTruncated(RuntimeError):
    """The server returned the same vector after text was added to the longest input: it drops part of its input."""


class WrongModel(RuntimeError):
    """The server names another model in its reply than the case asks for, so another model produced the vectors."""


def input_probe(embed, prefix, body, other):
    """Three requests before the measurement: the longest input alone, then with text of another passage added
    after it and before it. A refused request is a loud input limit. An unchanged vector means the added text was
    dropped without an error, so the longest input is not read whole either."""
    extra = other[:max(len(body) // 4, 16)]
    try:
        first = embed([prefix + body])
    except Exception as exc:
        # Measured on the pinned servers: an input longer than the loaded context gives HTTP 400 on Ollama and an
        # empty vector on KoboldCpp; a model name Ollama does not know gives HTTP 404.
        raise FirstRequestFailed(f'The server did not embed the longest input ({len(prefix) + len(body)} characters): '
                                 f'{type(exc).__name__}: {exc}. Check that it serves config.served_model with the context '
                                 'length in config.context_tokens. If the input is longer than that context, set '
                                 'embedding.max_input_chars') from exc
    outcome = {'input_chars': len(prefix) + len(body), 'first_request_s': first['elapsed_s'],
               'backend_load_s': first['backend_load_s'], 'reported_model': first['reported_model']}
    for name, text in (('appended', prefix + body + ' ' + extra), ('prepended', prefix + extra + ' ' + body)):
        try:
            same = dot(first['vectors'][0], embed([text])['vectors'][0]) > SAME
        except Exception:
            outcome[name] = 'refused'
        else:
            outcome[name] = 'unchanged' if same else 'changed'
    return outcome


def execute(job, output, root):
    """Run one job. A campaign worker records only the type of an exception, so the type and the message also go to
    standard error, which the worker keeps in the job's worker.log."""
    try:
        return _measure(job, output, root)
    except Exception as exc:
        print(f'{type(exc).__name__}: {exc}', file=sys.stderr)
        raise


def _measure(job, output, root):
    case = job['parameters']
    validate_settings(case)
    suite = load_suite(case['suite'])
    synthetic = case.get('synthetic', False)
    config = case.get('config', {})
    if not synthetic and any(placeholder(config[key]) for key in PINS):
        raise ValueError('Replace example provenance placeholders before model evaluation')
    settings = embedding_settings(case)
    repeats, warmups, cap = case.get('repeats', 3), case.get('warmups', 1), settings['max_input_chars']
    passages, queries = suite['passages'], suite['queries']
    ids = [passage['id'] for passage in passages]
    order = tie_order(ids)
    own = {passage: position for position, passage in enumerate(ids)} if suite['ignore_identical_ids'] else {}
    bodies = [passage['input'][:cap] for passage in passages]
    questions = [query['input'][:cap] for query in queries]

    def embed(texts):
        return client.fixture_embed(texts, settings) if synthetic else client.embed(config, texts, settings)
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    planned = [{'task_id': q['id'], 'category': q['category'], 'relevant_passages': len(q['relevant'])} for q in queries]
    measurement = {'repeats': repeats, 'warmups': warmups, 'synthetic': synthetic}
    fingerprint = digest({'config': config, 'embedding': settings, 'measurement': measurement, 'suite_sha256': suite['sha256']})
    checks = {'vectors': 0, 'dimensions': settings['dimensions'],
              'ranked_dimensions': settings['output_dimensions'] or settings['dimensions'], 'norm_min': None, 'norm_max': None}
    inputs = {'max_input_chars': cap, 'longest_passage_chars': max(len(p['input']) for p in passages),
              'longest_query_chars': max(len(q['input']) for q in queries),
              'passages_cut': sum(len(p['input']) > len(body) for p, body in zip(passages, bodies)),
              'queries_cut': sum(len(q['input']) > len(question) for q, question in zip(queries, questions))}

    def observe(norms):
        checks['vectors'] += len(norms)
        checks['norm_min'] = min([*norms, *([] if checks['norm_min'] is None else [checks['norm_min']])])
        checks['norm_max'] = max([*norms, *([] if checks['norm_max'] is None else [checks['norm_max']])])
    sampler = None if synthetic else Sampler(config.get('backend_pid'))
    failed = completed = 0
    with (sampler if sampler else nullcontext()):
        prefix, longest = max([(settings['document_prefix'], body) for body in bodies] +
                              [(settings['query_prefix'], question) for question in questions],
                              key=lambda pair: len(pair[0]) + len(pair[1]))
        probe = input_probe(embed, prefix, longest, next((body for body in bodies if body != longest), longest[::-1]))
        if probe['reported_model'] not in (None, config.get('served_model')):
            # Measured on the pinned servers: LM Studio and KoboldCpp answer a request for any model name with the
            # model they have loaded, and say which one it was only in the reply.
            raise WrongModel(f"The server answered as {probe['reported_model']!r}, but config.served_model is "
                             f"{config.get('served_model')!r}: load the intended model, or name the one the server reports")
        if 'unchanged' in (probe['appended'], probe['prepended']):
            where = 'after' if probe['appended'] == 'unchanged' else 'before'
            raise InputsTruncated(f"The vector of the longest input ({probe['input_chars']} characters) did not change when "
                                  f'text was added {where} it: the server drops part of its input without an error. '
                                  'Raise the loaded context length or set embedding.max_input_chars')
        metadata = {'experiment_id': job['experiment_id'], 'benchmark': BENCHMARK, 'synthetic': synthetic,
                    'identity': case['identity'], 'config': config, 'embedding': settings, 'measurement': measurement,
                    'published': case.get('published'),
                    'suite': {'id': suite['id'], 'license': suite['license'], 'origin': suite['origin'],
                              'passages': len(passages), 'queries': len(queries),
                              'ignore_identical_ids': suite['ignore_identical_ids'], 'sha256': suite['sha256']},
                    'suite_sha256': suite['sha256']['suite'], 'measurement_sha256': fingerprint,
                    'distinct_tasks': len(queries), 'measured_requests': len(queries) * repeats, 'planned_tasks': planned,
                    'inputs': inputs, 'input_probe': probe, 'indexing': [], 'vector_checks': checks,
                    'completed_measured_requests': 0, 'failed_requests': 0,
                    'host': None if synthetic else host_snapshot(), 'telemetry': None, 'timing_scope': TIMING_SCOPE,
                    'provenance_kind': 'user-declared; model/server identity is not independently attested'}
        write_json(output / 'metadata.json', metadata)
        with (output / 'requests.jsonl').open('w', encoding='utf-8') as handle:
            for index in range(warmups + repeats):
                warmup = index < warmups
                repetition = index if warmup else index - warmups
                record = {'warmup': warmup, 'repetition': repetition, 'status': 'ok', 'passages': len(passages), 'batches': []}
                vectors = []
                try:
                    for start in range(0, len(bodies), settings['batch_size']):
                        texts = [settings['document_prefix'] + body for body in bodies[start:start + settings['batch_size']]]
                        result = embed(texts)
                        vectors.extend(result['vectors'])
                        observe(result['norms'])
                        record['batches'].append({'texts': len(texts), **{key: result[key] for key in
                                                  ('elapsed_s', 'prompt_tokens', 'backend_load_s', 'backend_total_s')}})
                except Exception as exc:
                    record.update(status='error', error_type=type(exc).__name__)
                    vectors = None
                    last = min(start + settings['batch_size'], len(bodies))       # positions in the suite, from 1
                    print(f'Pass {index + 1} of {warmups + repeats}, passages {start + 1} to {last} of {len(bodies)}: '
                          f'{type(exc).__name__}: {exc}', file=sys.stderr)
                metadata['indexing'].append(record)
                write_json(output / 'metadata.json', metadata)      # indexing evidence survives an interrupted job
                for query, question, empty in zip(queries, questions, planned):
                    text = settings['query_prefix'] + question
                    row = {**empty, 'benchmark': BENCHMARK, 'synthetic': synthetic, 'warmup': warmup, 'repetition': repetition,
                           'status': 'ok', 'quality_check_applicable': True, 'suite_sha256': suite['sha256']['suite'],
                           'measurement_sha256': fingerprint, 'prompt_sha256': digest(text.encode('utf-8')),
                           'elapsed_s': None, 'prompt_tokens': None,
                           'token_count_source': 'not_measured' if synthetic else 'unavailable',
                           'top_ids': [], 'top_scores': [], **metrics.query_metrics(None, query['relevant'])}
                    begin = time.perf_counter()
                    try:
                        if vectors is None:
                            raise IndexUnavailable('Passages were not embedded in this repetition')
                        result = embed([text])
                        row.update(elapsed_s=result['elapsed_s'], prompt_tokens=result['prompt_tokens'],
                                   vector_norm=result['norms'][0])
                        if result['prompt_tokens'] is not None:
                            row['token_count_source'] = 'backend_usage'
                        observe(result['norms'])
                        positions, scores = ranking(result['vectors'][0], vectors, order)
                        if query['id'] in own:      # BEIR's ignore_identical_ids: a query never retrieves its own text
                            positions = [position for position in positions if position != own[query['id']]]
                        ranked = [ids[position] for position in positions]
                        row.update(metrics.query_metrics(ranked, query['relevant']), top_ids=ranked[:TOP],
                                   top_scores=[scores[position] for position in positions[:TOP]])
                    except Exception as exc:
                        row.update(status='error', error_type=type(exc).__name__, quality_pass=False)
                        if not synthetic and row['elapsed_s'] is None:
                            row['elapsed_s'] = time.perf_counter() - begin
                        if not isinstance(exc, IndexUnavailable):      # the failed batch was reported already
                            print(f'Pass {index + 1} of {warmups + repeats}, query id {query["id"]}: '
                                  f'{type(exc).__name__}: {exc}', file=sys.stderr)
                    failed += row['status'] != 'ok'
                    completed += not warmup
                    handle.write(json.dumps(row, ensure_ascii=False, allow_nan=False) + '\n')
                    handle.flush()
    write_json(output / 'telemetry.json', sampler.samples if sampler else [])
    metadata.update(completed_measured_requests=completed, failed_requests=failed,
                    telemetry=sampler.summary() if sampler else None)
    write_json(output / 'metadata.json', metadata)
    return {'status': 'failed' if failed else 'succeeded', 'requests': len(queries) * (warmups + repeats),
            'failed_requests': failed, 'synthetic': synthetic}
