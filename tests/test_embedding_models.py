"""Embedding retrieval: vector checks, metrics, frozen suites, both protocols and campaign exports; no model or GPU required."""
from contextlib import contextmanager, redirect_stderr
from copy import deepcopy
import gzip
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import io
import json
import math
from pathlib import Path
import tempfile
import threading
import unittest
from unittest.mock import patch

from llm_eval.common import digest, read_json, sha256_file, write_json


ROOT = Path(__file__).resolve().parents[1]
EXPERIMENT = ROOT / 'experiments/embedding-models'
SUITE = EXPERIMENT / 'workloads/original-v1.json'


class VectorTests(unittest.TestCase):
    def test_unit_length_truncation_and_the_norm_as_returned(self):
        from llm_eval.experiments.embedding_models.vectors import unit
        vector, norm = unit([3, 4.0])
        self.assertEqual((list(vector), norm), ([0.6, 0.8], 5.0))
        shortened, norm = unit([3.0, 4.0, 12.0], output_dimensions=2)
        self.assertEqual((list(shortened), norm), ([0.6, 0.8], 13.0))

    def test_unusable_vectors_are_refused(self):
        from llm_eval.experiments.embedding_models.vectors import unit
        for values in ([], None, 'abc', [0.0, 0.0], [1.0, float('nan')], [1.0, float('inf')], [True, 1.0], [1.0, '2'],
                       [10 ** 400, 1.0], [1e200, 1e200]):
            with self.subTest(values=values), self.assertRaises(ValueError):
                unit(values)

    def test_equal_scores_rank_the_larger_id_first(self):
        from llm_eval.experiments.embedding_models.vectors import ranking, tie_order, unit
        ids = ['a', 'c', 'b', 'd']
        vectors = [unit(v)[0] for v in ([1.0, 0.0], [1.0, 0.0], [1.0, 0.0], [0.6, 0.8])]
        positions, scores = ranking(unit([0.0, 1.0])[0], vectors, tie_order(ids))
        self.assertEqual([ids[p] for p in positions], ['d', 'c', 'b', 'a'])
        self.assertEqual(scores, [0.0, 0.0, 0.0, 0.8])

    def test_fixture_embedder_is_the_same_everywhere(self):
        from llm_eval.experiments.embedding_models.vectors import FIXTURE_DIMENSIONS, hash_vector
        vector = hash_vector('The ferry leaves at nine; the FERRY returns at dusk.')
        self.assertEqual(len(vector), FIXTURE_DIMENSIONS)
        self.assertEqual(vector, hash_vector('ferry the leaves at nine the ferry returns at dusk'))
        self.assertEqual(sum(abs(v) for v in vector), 10.0)
        self.assertEqual(digest(vector), '5a675792ca8408e5fea8646bc2bd25f423f8e8668c4b3f96c7108e99386566ac')


class MetricTests(unittest.TestCase):
    def test_known_values_with_graded_relevance(self):
        from llm_eval.experiments.embedding_models.metrics import query_metrics
        relevant = {'p1': 2, 'p2': 1}
        scores = query_metrics(['p3', 'p1', 'p9', 'p2', 'p7'], relevant)
        self.assertAlmostEqual(scores['ndcg_at_10'], 0.643322, places=6)
        self.assertEqual((scores['recall_at_1'], scores['recall_at_5'], scores['recall_at_10']), (0.0, 1.0, 1.0))
        self.assertEqual((scores['reciprocal_rank_at_10'], scores['first_relevant_rank'], scores['quality_pass']), (0.5, 2, False))
        self.assertEqual(query_metrics(['p1', 'p2', 'p3'], relevant)['ndcg_at_10'], 1.0)
        self.assertAlmostEqual(query_metrics(['p2', 'p1', 'p3'], relevant)['ndcg_at_10'], 0.859719, places=6)
        self.assertTrue(query_metrics(['p2', 'p8'], relevant)['quality_pass'])

    def test_a_late_or_absent_hit_scores_zero_within_the_cutoff(self):
        from llm_eval.experiments.embedding_models.metrics import query_metrics
        late = query_metrics([f'x{i}' for i in range(10)] + ['p1'], {'p1': 1})
        self.assertEqual((late['ndcg_at_10'], late['recall_at_10'], late['reciprocal_rank_at_10'], late['first_relevant_rank']),
                         (0.0, 0.0, 0.0, 11))
        absent = query_metrics(None, {'p1': 1})
        self.assertEqual((absent['ndcg_at_10'], absent['recall_at_1'], absent['first_relevant_rank'], absent['quality_pass']),
                         (0.0, 0.0, None, False))

    def row(self, task, ndcg, *, status='ok', repetition=0, warmup=False, elapsed=0.01, top=('p1',), category='c'):
        return {'task_id': task, 'category': category, 'status': status, 'repetition': repetition, 'warmup': warmup,
                'elapsed_s': elapsed, 'prompt_tokens': 9, 'top_ids': list(top), 'ndcg_at_10': ndcg, 'recall_at_1': ndcg,
                'recall_at_5': ndcg, 'recall_at_10': ndcg, 'reciprocal_rank_at_10': ndcg, 'quality_pass': ndcg == 1.0}

    def test_first_measured_repetition_decides_quality_and_failures_stay_in_the_denominator(self):
        from llm_eval.experiments.embedding_models.metrics import aggregate
        planned = [{'task_id': t, 'category': 'c'} for t in ('a', 'b', 'c', 'd')]
        rows = [self.row('a', 1.0), self.row('a', 1.0, repetition=1, elapsed=0.03, top=('p2',)),
                self.row('b', 0.0, status='error', elapsed=None), self.row('b', 1.0, repetition=1, elapsed=0.02),
                self.row('c', 0.5), self.row('c', 0.5, repetition=1, elapsed=0.04),
                self.row('a', 0.0, warmup=True, elapsed=9.0)]
        result = aggregate(rows, planned, repeats=2)
        self.assertEqual((result['planned_queries'], result['scored_queries'], result['failed_queries'], result['missing_queries']),
                         (4, 2, 1, 1))
        self.assertEqual((result['ndcg_at_10'], result['top1_rate']), (0.375, 0.25))
        self.assertEqual((result['planned_requests'], result['successful_requests']), (8, 5))
        self.assertEqual(result['query_latency']['requests'], 5)
        self.assertAlmostEqual(result['query_latency']['p50_s'], 0.02)
        self.assertEqual(result['ranking_stability'], {'queries_repeated': 2, 'queries_with_changed_top10': 1})

    def test_indexing_throughput_uses_completed_measured_passes_only(self):
        from llm_eval.experiments.embedding_models.metrics import indexing_summary

        def batch(seconds, tokens=100):
            return {'texts': 10, 'elapsed_s': seconds, 'prompt_tokens': tokens, 'backend_load_s': None, 'backend_total_s': None}
        passes = [{'warmup': True, 'repetition': 0, 'status': 'ok', 'passages': 20, 'batches': [batch(3.0), batch(1.0)]},
                  {'warmup': False, 'repetition': 0, 'status': 'ok', 'passages': 20, 'batches': [batch(0.5), batch(0.5)]},
                  {'warmup': False, 'repetition': 1, 'status': 'error', 'passages': 20, 'batches': [batch(0.5)]}]
        result = indexing_summary(passes)
        self.assertEqual((result['measured_passes'], result['completed_passes'], result['passages_per_pass']), (2, 1, 20))
        self.assertEqual((result['passages_per_s'], result['tokens_per_s'], result['tokens_per_passage']), (20.0, 200.0, 10.0))
        self.assertEqual((result['batch_p50_s'], result['pass_median_s']), (0.5, 1.0))
        self.assertEqual(result['first_pass_slowdown'], 2.0)
        untimed = indexing_summary([{'warmup': False, 'repetition': 0, 'status': 'ok', 'passages': 10,
                                     'batches': [{'texts': 10, 'elapsed_s': None, 'prompt_tokens': None}]}])
        self.assertEqual((untimed['completed_passes'], untimed['passages_per_s'], untimed['tokens_per_s']), (1, None, None))


def write_suite(base, passages, queries, **suite):
    (base / 'corpus.jsonl').write_bytes(''.join(json.dumps(p) + '\n' for p in passages).encode())
    (base / 'queries.jsonl').write_bytes(''.join(json.dumps(q) + '\n' for q in queries).encode())
    value = {'schema_version': 1, 'id': 'tiny', 'origin': 'test', 'license': 'CC0-1.0',
             'corpus': {'file': 'corpus.jsonl', 'sha256': sha256_file(base / 'corpus.jsonl')},
             'queries': {'file': 'queries.jsonl', 'sha256': sha256_file(base / 'queries.jsonl')}, **suite}
    write_json(base / 'suite.json', value)
    return base / 'suite.json'


class SuiteTests(unittest.TestCase):
    def test_bundled_suite_is_frozen_and_balanced(self):
        from llm_eval.experiments.embedding_models.workload import load_suite
        suite = load_suite(SUITE)
        self.assertEqual((len(suite['passages']), len(suite['queries'])), (48, 24))
        categories = [query['category'] for query in suite['queries']]
        self.assertEqual({c: categories.count(c) for c in set(categories)},
                         dict.fromkeys(('lexical', 'paraphrase', 'hard-negative', 'numeric-detail', 'negation', 'multi-relevant'), 4))
        self.assertEqual(suite['sha256']['corpus'], sha256_file(SUITE.parent / 'original-v1/corpus.jsonl'))
        self.assertEqual(sorted(Path(p).name for p in suite['files']), ['corpus.jsonl', 'queries.jsonl'])
        self.assertNotIn(b'\r', (SUITE.parent / 'original-v1/corpus.jsonl').read_bytes())

    def test_titles_join_text_and_every_judgment_is_checked(self):
        from llm_eval.experiments.embedding_models.workload import load_suite
        passages = [{'id': 'MED-1', 'title': 'Ferry', 'text': 'It leaves at nine.'}, {'id': 'p2', 'text': 'A bakery.'}]
        queries = [{'id': 'PLAIN-7', 'category': 'lexical', 'text': 'When does it leave?', 'relevant': {'MED-1': 2}}]
        with tempfile.TemporaryDirectory() as directory:
            base = Path(directory)
            suite = load_suite(write_suite(base, passages, queries))
            self.assertEqual([p['input'] for p in suite['passages']], ['Ferry It leaves at nine.', 'A bakery.'])
            titled = load_suite(write_suite(base, [*passages, {'id': 'p3', 'title': 'Harbour notice', 'text': ''}], queries))
            self.assertEqual(titled['passages'][2]['input'], 'Harbour notice')     # BEIR embeds such a passage as its title
            self.assertEqual(suite['queries'][0]['relevant'], {'MED-1': 2})
            self.assertIs(suite['ignore_identical_ids'], False)
            self.assertIs(load_suite(write_suite(base, passages, queries, ignore_identical_ids=True))['ignore_identical_ids'], True)
            with self.assertRaises(ValueError):
                load_suite(write_suite(base, passages, queries, ignore_identical_ids='yes'))
            for change in ('duplicate-passage', 'unknown-relevant', 'zero-grade', 'no-relevant', 'empty-text', 'one-passage',
                           'bad-id', 'duplicate-key', 'duplicate-query', 'extra-field', 'blank-title-and-text'):
                p, q = deepcopy(passages), deepcopy(queries)
                if change == 'duplicate-passage': p.append(deepcopy(p[0]))
                if change == 'unknown-relevant': q[0]['relevant'] = {'p9': 1}
                if change == 'zero-grade': q[0]['relevant'] = {'MED-1': 0}
                if change == 'no-relevant': q[0]['relevant'] = {}
                if change == 'empty-text': p[1]['text'] = '  '
                if change == 'one-passage': p.pop()
                if change == 'bad-id': p[1]['id'] = 'has space'
                if change == 'duplicate-query': q.append(deepcopy(q[0]))
                if change == 'extra-field': q[0]['answer'] = 'nine'
                if change == 'blank-title-and-text': p[1].update(title=' ', text='')
                path = write_suite(base, p, q)
                if change == 'duplicate-key':
                    (base / 'corpus.jsonl').write_bytes(b'{"id":"a","id":"b","text":"x"}\n{"id":"c","text":"y"}\n')
                    path = self.write_hashes(base)
                with self.subTest(change=change), self.assertRaises(ValueError):
                    load_suite(path)
            path = write_suite(base, passages, queries)
            (base / 'corpus.jsonl').write_bytes(b'{"id":"MED-1","text":"changed"}\n{"id":"p2","text":"A bakery."}\n')
            with self.assertRaisesRegex(ValueError, 'SHA256'):
                load_suite(path)
            for name in ('../corpus.jsonl', str(base / 'corpus.jsonl'), 'sub\\corpus.jsonl'):
                with self.subTest(name=name), self.assertRaises(ValueError):
                    load_suite(write_suite(base, passages, queries, corpus={'file': name, 'sha256': 'a' * 64}))

    def write_hashes(self, base):
        suite = read_json(base / 'suite.json')
        suite['corpus']['sha256'] = sha256_file(base / 'corpus.jsonl')
        write_json(base / 'suite.json', suite)
        return base / 'suite.json'


def measured_case(endpoint='http://127.0.0.1:11434/api/embed', protocol='ollama', platform='ollama', **embedding):
    return {'identity': {'harness': platform, 'model': 'tiny-embed'}, 'suite': str(SUITE), 'repeats': 2, 'warmups': 1,
            'synthetic': False,
            'embedding': {'dimensions': 4, 'query_prefix': 'query: ', 'document_prefix': 'passage: ', 'batch_size': 20, **embedding},
            'config': {'platform': platform, 'protocol': protocol, 'endpoint': endpoint, 'model_id': 'tiny-embed',
                       'served_model': 'tiny-embed:q8', 'model_revision': 'rev-1', 'model_sha256': 'a' * 64,
                       'backend_version': '1.0', 'quantization': 'Q8_0', 'context_tokens': 512, 'timeout_s': 10,
                       'placement_notes': 'all layers on GPU'}}


class SettingsTests(unittest.TestCase):
    def test_fixture_and_measured_cases_validate_offline(self):
        from llm_eval.experiments.embedding_models import host_requirements, setup_platforms, validate
        fixture = read_json(EXPERIMENT / 'cases/fixture.json')['parameters']
        fixture['suite'] = str(SUITE)
        self.assertIsNone(validate(fixture, ROOT, 'retrieval'))
        self.assertEqual(setup_platforms(fixture, 'retrieval'), [])
        case = measured_case()
        self.assertIsNone(validate(case, ROOT))
        self.assertEqual(setup_platforms(case, 'retrieval'), ['ollama'])
        self.assertEqual(host_requirements(case, 'retrieval'), {'gpu': True})
        self.assertEqual(host_requirements({**case, 'require_gpu': False}, 'retrieval'), {'gpu': False})
        tuned = measured_case(max_input_chars=1200)
        tuned['config']['request_options'] = {'keep_alive': '10m', 'options': {'num_gpu': 0}}
        self.assertIsNone(validate(tuned, ROOT))
        placeholders = measured_case()
        placeholders['config'].update(model_sha256='REPLACE_WITH_SHA256', model_revision='REPLACE_WITH_REVISION')
        self.assertIsNone(validate(placeholders, ROOT))
        with self.assertRaises(ValueError):
            validate(case, ROOT, 'evaluate')

    def test_invalid_settings_are_refused(self):
        from llm_eval.experiments.embedding_models import validate
        changes = {
            'missing-dimensions': lambda c: c['embedding'].pop('dimensions'),
            'missing-prefix': lambda c: c['embedding'].pop('query_prefix'),
            'wide-truncation': lambda c: c['embedding'].update(output_dimensions=5),
            'reply-too-large': lambda c: c['embedding'].update(dimensions=8192, batch_size=256),
            'unknown-field': lambda c: c.update(temperature=0),
            'chat-template': lambda c: c['config'].update(template_sha256='a' * 64),
            'controlled-option': lambda c: c['config'].update(request_options={'input': ['x']}),
            'server-side-dimensions': lambda c: c['config'].update(request_options={'dimensions': 2}),
            'ollama-context-option': lambda c: c['config'].update(request_options={'options': {'num_ctx': 4096}}),
            'options-outside-ollama': lambda c: c['config'].update(protocol='openai', request_options={'options': {'num_gpu': 0}}),
            'empty-cap': lambda c: c['embedding'].update(max_input_chars=0),
            'nan-option': lambda c: c['config'].update(request_options={'x': float('nan')}),
            'remote-endpoint': lambda c: c['config'].update(endpoint='http://10.0.0.5:11434/api/embed'),
            'protocol': lambda c: c['config'].update(protocol='grpc'),
            'harness-mismatch': lambda c: c['identity'].update(harness='lmstudio'),
            'model-mismatch': lambda c: c['identity'].update(model='other'),
            'bad-hash': lambda c: c['config'].update(model_sha256='abc'),
            'credential': lambda c: c['config'].update(api_key='secret'),
            'no-config': lambda c: c.pop('config'),
            'published-range': lambda c: c.update(published={'ndcg_at_10': 77.4, 'citation': 'model card'}),
            'published-citation': lambda c: c.update(published={'ndcg_at_10': 0.774, 'citation': ' '}),
            'missing-suite': lambda c: c.update(suite=str(ROOT / 'absent.json')),
            'boolean': lambda c: c.update(synthetic='no'),
        }
        for name, change in changes.items():
            case = measured_case()
            change(case)
            with self.subTest(change=name), self.assertRaises(ValueError):
                validate(case, ROOT)


@contextmanager
def serving(reply):
    """A loopback server whose POST replies come from `reply(path, payload) -> (status, body)`."""
    class Handler(BaseHTTPRequestHandler):
        protocol_version = 'HTTP/1.1'

        def log_message(self, *args):
            pass

        def do_POST(self):
            payload = json.loads(self.rfile.read(int(self.headers['Content-Length'])))
            self.server.requests.append((self.path, payload))
            status, value = reply(self.path, payload)
            body = json.dumps(value).encode()
            self.send_response(status)
            self.send_header('Content-Type', 'application/json')
            self.send_header('Content-Length', str(len(body)))
            self.send_header('Connection', 'close')
            self.end_headers()
            self.wfile.write(body)
            self.close_connection = True
    server = ThreadingHTTPServer(('127.0.0.1', 0), Handler)
    server.requests = []
    thread = threading.Thread(target=server.serve_forever, kwargs={'poll_interval': 0.01}, daemon=True)
    thread.start()
    try:
        yield server
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)


def word_vector(text):
    """Four buckets by text length and letters: enough for a stub server to return distinct, finite vectors."""
    return [float(len(text)), float(text.count('e') + 1), float(text.count('a') + 1), float(len(text.split()))]


def stub_reply(path, payload):
    texts = payload['input']
    if path == '/api/embed':
        return 200, {'model': payload['model'], 'embeddings': [word_vector(t) for t in texts],
                     'prompt_eval_count': sum(len(t.split()) for t in texts), 'load_duration': 2_000_000_000,
                     'total_duration': 2_500_000_000}
    items = [{'object': 'embedding', 'index': i, 'embedding': word_vector(t)} for i, t in enumerate(texts)]
    return 200, {'object': 'list', 'data': items[::-1], 'usage': {'prompt_tokens': 0, 'total_tokens': 0}}


class ClientTests(unittest.TestCase):
    SETTINGS = {'dimensions': 4, 'output_dimensions': None, 'query_prefix': '', 'document_prefix': '', 'batch_size': 16,
                'max_input_chars': None}

    def config(self, server, protocol):
        path = '/api/embed' if protocol == 'ollama' else '/v1/embeddings'
        case = measured_case(f'http://127.0.0.1:{server.server_address[1]}{path}', protocol)
        options = {'options': {'num_gpu': 0}} if protocol == 'ollama' else {}
        return {**case['config'], 'request_options': {'keep_alive': '10m', **options}}

    def test_both_protocols_send_only_inputs_and_keep_input_order(self):
        from llm_eval.experiments.embedding_models.client import embed
        texts = ['passage: a harbour ferry', 'passage: an early bakery opens']
        with serving(stub_reply) as server:
            ollama = embed(self.config(server, 'ollama'), texts, self.SETTINGS)
            openai = embed(self.config(server, 'openai'), texts, self.SETTINGS)
            (first_path, first), (second_path, second) = server.requests
        self.assertEqual((first_path, second_path), ('/api/embed', '/v1/embeddings'))
        self.assertEqual(first, {'model': 'tiny-embed:q8', 'input': texts, 'truncate': False,
                                 'options': {'num_gpu': 0, 'num_ctx': 512, 'num_batch': 512}, 'keep_alive': '10m'})
        self.assertEqual(second, {'model': 'tiny-embed:q8', 'input': texts, 'encoding_format': 'float', 'truncate': False,
                                  'keep_alive': '10m'})
        for result in (ollama, openai):
            self.assertEqual([list(v) for v in result['vectors']], [list(v) for v in ollama['vectors']])
            self.assertAlmostEqual(math.fsum(x * x for x in result['vectors'][0]), 1.0)
            self.assertEqual(result['norms'], [math.sqrt(math.fsum(x * x for x in word_vector(t))) for t in texts])
            self.assertGreater(result['elapsed_s'], 0)
        self.assertEqual((ollama['prompt_tokens'], ollama['backend_load_s'], ollama['backend_total_s']), (9, 2.0, 2.5))
        self.assertEqual((openai['prompt_tokens'], openai['backend_load_s']), (None, None))
        self.assertEqual((ollama['reported_model'], openai['reported_model']), ('tiny-embed:q8', None))

    def test_malformed_replies_never_become_vectors(self):
        from llm_eval.experiments.embedding_models.client import embed
        replies = {
            'http-error': (500, {'error': 'model not loaded'}),
            'error-body': (200, {'error': 'model not loaded'}),
            'not-an-object': (200, [[1.0, 0.0, 0.0, 0.0]]),
            'too-few': (200, {'embeddings': [[1.0, 0.0, 0.0, 0.0]]}),
            'wrong-length': (200, {'embeddings': [[1.0, 0.0, 0.0], [1.0, 0.0, 0.0]]}),
            'zero': (200, {'embeddings': [[0.0] * 4, [1.0, 0.0, 0.0, 0.0]]}),
            'text-values': (200, {'embeddings': [['1', '0', '0', '0'], [1.0, 0.0, 0.0, 0.0]]}),
            'null-vector': (200, {'embeddings': [None, [1.0, 0.0, 0.0, 0.0]]}),
        }
        for name, answer in replies.items():
            with self.subTest(reply=name), serving(lambda path, payload: answer) as server, \
                    self.assertRaises((RuntimeError, ValueError)):
                embed(self.config(server, 'ollama'), ['one', 'two'], self.SETTINGS)
        vector = [1.0, 0.0, 0.0, 0.0]
        for name, items in {'repeated-index': [{'index': 0, 'embedding': vector}, {'index': 0, 'embedding': vector}],
                            'missing-index': [{'embedding': vector}, {'embedding': vector}],
                            'no-embedding': [{'index': 0}, {'index': 1}], 'not-a-list': {'index': 0}}.items():
            with self.subTest(reply=name), serving(lambda path, payload: (200, {'data': items})) as server, \
                    self.assertRaises((RuntimeError, ValueError)):
                embed(self.config(server, 'openai'), ['one', 'two'], self.SETTINGS)


def fixture_job():
    from llm_eval.orchestration.planner import compile_campaign
    return compile_campaign(ROOT / 'campaigns/embedding-models-smoke.json', ROOT)['jobs'][0]


def rows_of(directory):
    return [json.loads(line) for line in (Path(directory) / 'requests.jsonl').read_text(encoding='utf-8').splitlines()]


class RunnerTests(unittest.TestCase):
    def test_fixture_run_writes_every_attempt_without_invented_measurements(self):
        from llm_eval.experiments.embedding_models import execute
        from llm_eval.experiments.embedding_models.metrics import aggregate
        job = fixture_job()
        self.assertEqual(sorted(Path(f['path']).name for f in job['input_files']),
                         ['corpus.jsonl', 'original-v1.json', 'queries.jsonl'])
        with tempfile.TemporaryDirectory() as directory:
            result = execute(job, Path(directory), ROOT)
            rows, metadata = rows_of(directory), read_json(Path(directory) / 'metadata.json')
            self.assertEqual(read_json(Path(directory) / 'telemetry.json'), [])
        self.assertEqual(result, {'status': 'succeeded', 'requests': 72, 'failed_requests': 0, 'synthetic': True})
        self.assertEqual((len(rows), sum(r['warmup'] for r in rows)), (72, 24))
        self.assertTrue(all(r['synthetic'] and r['elapsed_s'] is None and r['prompt_tokens'] is None for r in rows))
        self.assertTrue(all(r['token_count_source'] == 'not_measured' and len(r['top_ids']) == 10 for r in rows))
        self.assertEqual([(p['warmup'], p['repetition'], p['status'], len(p['batches'])) for p in metadata['indexing']],
                         [(True, 0, 'ok', 3), (False, 0, 'ok', 3), (False, 1, 'ok', 3)])
        self.assertEqual((metadata['vector_checks']['vectors'], metadata['host'], metadata['telemetry']), (216, None, None))
        self.assertEqual(metadata['inputs'], {'max_input_chars': None, 'longest_passage_chars': 194, 'longest_query_chars': 80,
                                              'passages_cut': 0, 'queries_cut': 0})
        self.assertEqual(metadata['input_probe'], {'input_chars': 194, 'first_request_s': None, 'backend_load_s': None,
                                                   'reported_model': None, 'appended': 'changed', 'prepended': 'changed'})
        summary = aggregate(rows, metadata['planned_tasks'], 2)
        self.assertAlmostEqual(summary['ndcg_at_10'], 0.700481, places=6)
        self.assertEqual((summary['scored_queries'], summary['top1_rate']), (24, 0.625))
        self.assertEqual(summary['ranking_stability'], {'queries_repeated': 24, 'queries_with_changed_top10': 0})
        first = next(r for r in rows if r['task_id'] == 'q01' and not r['warmup'])
        self.assertEqual((first['top_ids'][0], first['quality_pass'], first['relevant_passages']), ('kiln-error-codes', True, 1))

    def test_gold_judgments_never_reach_the_embedder(self):
        from llm_eval.experiments.embedding_models import execute
        from llm_eval.experiments.embedding_models.client import fixture_embed
        seen = []

        def spy(texts, settings):
            seen.extend(texts)
            return fixture_embed(texts, settings)
        with tempfile.TemporaryDirectory() as directory, \
                patch('llm_eval.experiments.embedding_models.client.fixture_embed', side_effect=spy):
            execute(fixture_job(), Path(directory), ROOT)
        self.assertEqual(len(seen), 3 + 3 * (48 + 24))          # three probe inputs, then three passes
        self.assertFalse(any('relevant' in text or 'kiln-error-codes' in text for text in seen))

    def test_a_failed_index_pass_fails_its_queries_and_keeps_the_denominator(self):
        from llm_eval.experiments.embedding_models import execute
        from llm_eval.experiments.embedding_models.client import fixture_embed
        from llm_eval.experiments.embedding_models.metrics import aggregate
        calls = []

        def flaky(texts, settings):
            calls.append(len(texts))
            if len(calls) == 7:           # 3 probe calls, 3 passage batches, then the first query of the warmup pass
                raise ValueError('fixture query')
            if len(calls) == 32:          # 3 probe calls, 27 warmup calls, then the second passage batch of repetition 0
                raise TimeoutError('fixture')
            return fixture_embed(texts, settings)
        with tempfile.TemporaryDirectory() as directory, redirect_stderr(io.StringIO()) as log, \
                patch('llm_eval.experiments.embedding_models.client.fixture_embed', side_effect=flaky):
            result = execute(fixture_job(), Path(directory), ROOT)
            rows, metadata = rows_of(directory), read_json(Path(directory) / 'metadata.json')
        # A campaign keeps only the type of an error. Standard error, which it keeps in worker.log, names each
        # failed batch and query once; the queries that fail only because their pass has no index add nothing.
        self.assertIn('Pass 1 of 3, query id q01: ValueError: fixture query\n', log.getvalue())
        self.assertIn('Pass 2 of 3, passages 17 to 32 of 48: TimeoutError: fixture\n', log.getvalue())
        self.assertNotIn('IndexUnavailable', log.getvalue())
        self.assertEqual((result['status'], result['failed_requests']), ('failed', 25))
        broken = [r for r in rows if not r['warmup'] and r['repetition'] == 0]
        self.assertTrue(all(r['status'] == 'error' and r['error_type'] == 'IndexUnavailable' and r['ndcg_at_10'] == 0 for r in broken))
        self.assertEqual([(p['status'], p.get('error_type')) for p in metadata['indexing']],
                         [('ok', None), ('error', 'TimeoutError'), ('ok', None)])
        summary = aggregate(rows, metadata['planned_tasks'], 2)
        self.assertEqual((summary['scored_queries'], summary['failed_queries'], summary['ndcg_at_10']), (0, 24, 0.0))
        self.assertEqual(summary['successful_requests'], 24)

    def test_measured_run_over_both_protocols_records_timing_tokens_and_norms(self):
        from llm_eval.experiments.embedding_models import execute
        for protocol, platform, path in (('ollama', 'ollama', '/api/embed'), ('openai', 'lmstudio', '/v1/embeddings')):
            with self.subTest(protocol=protocol), serving(stub_reply) as server, tempfile.TemporaryDirectory() as directory:
                case = measured_case(f'http://127.0.0.1:{server.server_address[1]}{path}', protocol, platform)
                job = {'experiment_id': 'embedding-models', 'mode': 'retrieval', 'parameters': case}
                with patch('llm_eval.experiments.embedding_models.runtime.host_snapshot', return_value={'system': 'test'}):
                    result = execute(job, Path(directory), ROOT)
                rows, metadata = rows_of(directory), read_json(Path(directory) / 'metadata.json')
                payloads = [payload for _, payload in server.requests]
                self.assertEqual(result['status'], 'succeeded')
                self.assertEqual(len(payloads), 3 + 3 * (3 + 24))
                self.assertEqual([len(p['input']) for p in payloads[:7]], [1, 1, 1, 20, 20, 8, 1])
                self.assertTrue(payloads[3]['input'][0].startswith('passage: On weekdays the Brindle Point ferry'))
                self.assertEqual(payloads[6]['input'], ['query: What does error code E4 on the kiln controller mean?'])
                probe = metadata['input_probe']
                self.assertEqual((probe['input_chars'], probe['appended'], probe['prepended']), (203, 'changed', 'changed'))
                self.assertGreater(probe['first_request_s'], 0)
                self.assertTrue(all(r['status'] == 'ok' and r['elapsed_s'] > 0 and r['vector_norm'] > 0 for r in rows))
                counted = protocol == 'ollama'
                self.assertTrue(all((r['prompt_tokens'] is not None) == counted for r in rows))
                self.assertEqual({r['token_count_source'] for r in rows}, {'backend_usage' if counted else 'unavailable'})
                self.assertEqual(metadata['vector_checks']['vectors'], 3 * (48 + 24))
                self.assertGreater(metadata['vector_checks']['norm_max'], metadata['vector_checks']['norm_min'])
                self.assertEqual(metadata['indexing'][0]['batches'][0]['backend_load_s'], 2.0 if counted else None)
                self.assertEqual((probe['backend_load_s'], probe['reported_model']),
                                 (2.0, 'tiny-embed:q8') if counted else (None, None))
                self.assertIsInstance(read_json(Path(directory) / 'telemetry.json'), list)

    def run_against(self, reply, directory, **embedding):
        from llm_eval.experiments.embedding_models import execute
        with serving(reply) as server:
            case = measured_case(f'http://127.0.0.1:{server.server_address[1]}/api/embed', **embedding)
            job = {'experiment_id': 'embedding-models', 'mode': 'retrieval', 'parameters': case}
            with patch('llm_eval.experiments.embedding_models.runtime.host_snapshot', return_value={'system': 'test'}), \
                    redirect_stderr(io.StringIO()) as log:
                try:
                    outcome = execute(job, Path(directory), ROOT)
                except Exception as exc:
                    outcome = exc
            if isinstance(outcome, Exception):      # a campaign keeps only the type; worker.log keeps standard error
                self.assertIn(f'{type(outcome).__name__}: {outcome}\n', log.getvalue())
            return outcome, server.requests

    def test_a_server_that_drops_input_silently_fails_before_measuring(self):
        from llm_eval.experiments.embedding_models.runtime import InputsTruncated

        def keeps_the_first_80_characters(path, payload):
            return stub_reply(path, {**payload, 'input': [text[:80] for text in payload['input']]})

        def keeps_the_last_80_characters(path, payload):
            return stub_reply(path, {**payload, 'input': [text[-80:] for text in payload['input']]})
        for reply, where in ((keeps_the_first_80_characters, 'after'), (keeps_the_last_80_characters, 'before')):
            with self.subTest(reply=reply.__name__), tempfile.TemporaryDirectory() as directory:
                outcome, requests = self.run_against(reply, directory)
                self.assertIsInstance(outcome, InputsTruncated)
                self.assertIn(f'text was added {where} it', str(outcome))
                self.assertEqual((len(requests), list(Path(directory).iterdir())), (3, []))
        with tempfile.TemporaryDirectory() as directory:      # the cap makes every input fit, and says what it cut
            outcome, requests = self.run_against(keeps_the_first_80_characters, directory, max_input_chars=60)
            metadata = read_json(Path(directory) / 'metadata.json')
        self.assertEqual(outcome['status'], 'succeeded')
        self.assertEqual(max(len(text) for _, payload in requests[3:] for text in payload['input']), len('passage: ') + 60)
        self.assertEqual(metadata['inputs'], {'max_input_chars': 60, 'longest_passage_chars': 194, 'longest_query_chars': 80,
                                              'passages_cut': 48, 'queries_cut': 5})
        self.assertEqual((metadata['input_probe']['input_chars'], metadata['embedding']['max_input_chars']), (69, 60))

    def test_a_server_that_answers_as_another_model_fails_before_measuring(self):
        from llm_eval.experiments.embedding_models.runtime import WrongModel

        def answers_as_another_model(path, payload):
            status, reply = stub_reply(path, payload)
            return status, {**reply, 'model': 'another-embedder'}
        with tempfile.TemporaryDirectory() as directory:
            outcome, requests = self.run_against(answers_as_another_model, directory)
            self.assertIsInstance(outcome, WrongModel)
            self.assertIn("'another-embedder'", str(outcome))
            self.assertEqual((len(requests), list(Path(directory).iterdir())), (3, []))

    def test_a_server_that_does_not_embed_the_longest_input_fails_with_the_cause(self):
        from llm_eval.experiments.embedding_models.runtime import FirstRequestFailed

        def refuses_everything(path, payload):
            return 400, {'error': 'the input length exceeds the context length'}

        def answers_with_an_empty_vector(path, payload):
            return 200, {'model': payload['model'], 'embeddings': [[] for _ in payload['input']]}
        for reply, cause in ((refuses_everything, 'RuntimeError: Backend HTTP status 400'),
                             (answers_with_an_empty_vector, 'ValueError: Returned vector length differs')):
            with self.subTest(reply=reply.__name__), tempfile.TemporaryDirectory() as directory:
                outcome, requests = self.run_against(reply, directory)
                self.assertIsInstance(outcome, FirstRequestFailed)
                self.assertIn('(203 characters): ' + cause, str(outcome))
                self.assertIn('embedding.max_input_chars', str(outcome))
                self.assertNotIn('exceeds the context length', str(outcome))      # the server's own text is not copied
                self.assertEqual((len(requests), list(Path(directory).iterdir())), (1, []))

    def test_a_server_that_refuses_longer_input_passes_the_probe(self):
        def refuses_more_than_the_longest_passage(path, payload):
            if any(len(text) > len('passage: ') + 194 for text in payload['input']):
                return 400, {'error': 'the input length exceeds the context length'}
            return stub_reply(path, payload)
        with tempfile.TemporaryDirectory() as directory:
            outcome, requests = self.run_against(refuses_more_than_the_longest_passage, directory)
            probe = read_json(Path(directory) / 'metadata.json')['input_probe']
        self.assertEqual((outcome['status'], outcome['failed_requests']), ('succeeded', 0))
        self.assertEqual((probe['appended'], probe['prepended']), ('refused', 'refused'))

    def test_a_query_never_retrieves_the_passage_with_its_own_id_when_the_suite_says_so(self):
        from llm_eval.experiments.embedding_models import execute
        passages = [{'id': 'a1', 'text': 'Night ferries should stay because shift workers need them.'},
                    {'id': 'a2', 'text': 'Night ferries should end because they run nearly empty.'},
                    {'id': 'a3', 'text': 'The bakery opens before sunrise on market days.'}]
        queries = [{'id': 'a1', 'category': 'counter', 'text': passages[0]['text'], 'relevant': {'a2': 1}}]
        for flag, first in ((True, 'a2'), (False, 'a1')):
            with self.subTest(ignore_identical_ids=flag), tempfile.TemporaryDirectory() as directory:
                path = write_suite(Path(directory), passages, queries, **({'ignore_identical_ids': True} if flag else {}))
                case = {'identity': {'harness': 'fixture', 'model': 'hashed-words-v1'}, 'suite': str(path), 'synthetic': True,
                        'repeats': 1, 'warmups': 0}
                execute({'experiment_id': 'embedding-models', 'mode': 'retrieval', 'parameters': case},
                        Path(directory) / 'run', ROOT)
                row = rows_of(Path(directory) / 'run')[0]
                self.assertEqual((row['top_ids'][0], len(row['top_ids']), row['quality_pass']), (first, 2 if flag else 3, flag))
                self.assertEqual(read_json(Path(directory) / 'run/metadata.json')['suite']['ignore_identical_ids'], flag)

    def test_unresolved_pins_are_refused_before_any_request(self):
        from llm_eval.experiments.embedding_models import execute
        with serving(stub_reply) as server, tempfile.TemporaryDirectory() as directory:
            case = measured_case(f'http://127.0.0.1:{server.server_address[1]}/api/embed')
            case['config']['model_revision'] = 'REPLACE_WITH_IMMUTABLE_REVISION'
            with self.assertRaisesRegex(ValueError, 'placeholders'), redirect_stderr(io.StringIO()) as log:
                execute({'experiment_id': 'embedding-models', 'mode': 'retrieval', 'parameters': case}, Path(directory), ROOT)
            self.assertEqual(server.requests, [])
            self.assertIn('ValueError: Replace example provenance placeholders before model evaluation\n', log.getvalue())


class ReportTests(unittest.TestCase):
    def test_fixture_campaign_exports_the_supplement_and_a_stable_bundle(self):
        from llm_eval.experiments.embedding_models import execute
        from llm_eval.orchestration.planner import compile_campaign
        from llm_eval.orchestration.scheduler import initialize
        from llm_eval.reporting.experiment import build_report
        from llm_eval.reporting.publish import validate_bundle
        plan = compile_campaign(ROOT / 'campaigns/embedding-models-smoke.json', ROOT)
        self.assertEqual([(j['mode'], j['status']) for j in plan['jobs']], [('retrieval', 'planned')])
        with tempfile.TemporaryDirectory() as directory:
            campaign = initialize(plan, directory)
            state = read_json(campaign / 'campaign.json')
            job = plan['jobs'][0]
            relative = f"experiments/{job['experiment_run_id']}/jobs/{job['job_id']}/attempt-fixture"
            attempt = campaign / relative
            attempt.mkdir(parents=True)
            result = execute(job, attempt, ROOT)
            write_json(attempt / 'job.json', job)
            write_json(attempt / 'result.json', result)
            state['jobs'][job['job_id']] = {'status': 'succeeded', 'attempts': [
                {'attempt_id': 'attempt-fixture', 'output': relative, 'status': 'succeeded'}]}
            write_json(campaign / 'campaign.json', state)
            report = build_report(campaign / 'experiments' / job['experiment_run_id'])
            spec, manifest, _ = validate_bundle(report)
            destination = report / 'bundle' / spec['report_path']
            supplement = read_json(destination / 'embedding-models-summary.json')
            whole = next(j for j in supplement['jobs'] if j['category'] is None)
            self.assertEqual((supplement['benchmark'], supplement['quality_repetition'], len(supplement['jobs'])),
                             ('embedding-retrieval-v1', 0, 7))
            self.assertAlmostEqual(whole['ndcg_at_10'], 0.700481, places=6)
            self.assertEqual((whole['planned_queries'], whole['query_latency']['requests'], whole['indexing']['passages_per_s']),
                             (24, 0, None))
            self.assertEqual((whole['suite']['passages'], whole['vectors']['dimensions'], whole['published']), (48, 256, None))
            self.assertEqual((whole['inputs']['passages_cut'], whole['input_probe']['appended']), (0, 'changed'))
            paraphrase = next(j for j in supplement['jobs'] if j['category'] == 'paraphrase')
            self.assertEqual((paraphrase['planned_queries'], paraphrase['top1_rate']), (4, 0.25))
            self.assertNotIn('indexing', paraphrase)
            self.assertTrue(manifest['synthetic'])
            text = (destination / 'README.md').read_text(encoding='utf-8')
            self.assertIn('embedding-models-summary.json', text)
            self.assertIn('| all categories | 24 / 24 | 0.7005 |', text)
            self.assertIn('| none | 0 | 0 | 194 | changed / changed | unavailable | unavailable |', text)
            raw = gzip.decompress((destination / 'raw/measurements.jsonl.gz').read_bytes()).decode()
            self.assertNotIn('Brindle Point', raw)
            self.assertIn('kiln-error-codes', raw)
            fingerprint = manifest['report_fingerprint']
            build_report(campaign / 'experiments' / job['experiment_run_id'])
            self.assertEqual(validate_bundle(report)[1]['report_fingerprint'], fingerprint)

    def test_published_score_is_compared_and_older_attempts_are_ignored(self):
        from llm_eval.experiments.embedding_models import report_supplement
        from llm_eval.experiments.embedding_models.runtime import BENCHMARK
        row = {'task_id': 'q', 'category': 'lexical', 'benchmark': BENCHMARK, 'status': 'ok', 'warmup': False, 'repetition': 0,
               'elapsed_s': 0.004, 'prompt_tokens': 7, 'top_ids': ['p'], 'ndcg_at_10': 0.5, 'recall_at_1': 0.0, 'recall_at_5': 1.0,
               'recall_at_10': 1.0, 'reciprocal_rank_at_10': 0.5, 'quality_pass': False}
        info = {'benchmark': BENCHMARK, 'synthetic': False, 'measurement': {'repeats': 1},
                'planned_tasks': [{'task_id': 'q', 'category': 'lexical'}], 'published': {'ndcg_at_10': 0.75, 'citation': 'model card'},
                'inputs': {'max_input_chars': 1200, 'passages_cut': 3, 'queries_cut': 0},
                'input_probe': {'input_chars': 1209, 'appended': 'refused', 'prepended': 'changed', 'first_request_s': 2.5,
                                'backend_load_s': 2.25, 'reported_model': 'tiny-embed:q8'},
                'indexing': [{'warmup': False, 'repetition': 0, 'status': 'ok', 'passages': 4,
                              'batches': [{'texts': 4, 'elapsed_s': 0.5, 'prompt_tokens': 100}]}]}
        records = [{'job_id': 'j', 'record_type': 'request', 'latest_attempt': True, 'data': row},
                   {'job_id': 'j', 'record_type': 'request', 'latest_attempt': False, 'data': {**row, 'ndcg_at_10': 1.0}},
                   {'job_id': 'j', 'record_type': 'metadata', 'latest_attempt': True, 'source_file': 'metadata.json', 'data': info},
                   {'job_id': 'j', 'record_type': 'metadata', 'latest_attempt': True, 'source_file': 'job.json', 'data': {}}]
        value, markdown = report_supplement(records)
        whole = value['jobs'][0]
        self.assertEqual((whole['ndcg_at_10'], whole['ndcg_at_10_minus_published'], whole['indexing']['passages_per_s']), (0.5, -0.25, 8.0))
        self.assertIn('| j | all categories | 1 / 1 | 0.5 | 0 / 1 / 1 | 0.5 | 4 / 4 | 8 | 200 |', markdown)
        self.assertIn('| j | 1200 | 3 | 0 | 1209 | refused / changed | 2.5 | tiny-embed:q8 |', markdown)
        self.assertEqual(whole['input_probe']['backend_load_s'], 2.25)
        bare = [dict(r, data={k: v for k, v in r['data'].items() if k not in ('inputs', 'input_probe')}) for r in records]
        self.assertIn('| j | none | unavailable | unavailable | unavailable | unavailable / unavailable | unavailable | unavailable |',
                      report_supplement(bare)[1])
        self.assertEqual(report_supplement([r for r in records if r['record_type'] == 'request']), (None, ''))
        named = {**info, 'input_probe': {**info['input_probe'], 'reported_model': 'odd | name\n## heading'}}
        odd = [dict(r, data=named) if r.get('source_file') == 'metadata.json' else r for r in records]
        self.assertIn('| 2.5 | odd \\| name ## heading |', report_supplement(odd)[1])      # one table cell, whatever the server says

    def test_results_index_reads_the_job_total_and_names_the_experiment(self):
        from llm_eval.orchestration.quickstart import PRESETS
        from llm_eval.reporting import recommend, task_scores
        row = {'job_id': 'j', 'category': None, 'ndcg_at_10': 0.7742, 'planned_queries': 300, 'recall_at_10': 0.9,
               'indexing': {'passages_per_s': 412.6}}
        with tempfile.TemporaryDirectory() as directory:
            (Path(directory) / 'embedding-models-summary.json').write_text(
                json.dumps({'jobs': [row, {**row, 'category': 'lexical'}]}), encoding='utf-8')
            self.assertEqual(task_scores.read_scores(Path(directory), 'embedding-models')['j'], [row])
        self.assertEqual(task_scores.describe('embedding-models', row),
                         'nDCG@10 77.42% on 300 queries, recall@10 90.00%, 413 passages/s indexed')
        self.assertIn('indexing speed unavailable', task_scores.describe('embedding-models', {}))
        self.assertEqual(recommend.EXPERIMENTS['embedding-models'][0], 'Embedding models')
        self.assertEqual(PRESETS['embedding-models'], 'campaigns/embedding-models-smoke.json')


class PrepareTests(unittest.TestCase):
    def test_a_beir_directory_becomes_a_frozen_suite(self):
        from llm_eval.experiments.embedding_models import execute
        from llm_eval.experiments.embedding_models.prepare import convert, main
        from llm_eval.experiments.embedding_models.workload import load_suite
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'beir'
            (source / 'qrels').mkdir(parents=True)
            (source / 'corpus.jsonl').write_text(
                '{"_id": "MED-1", "title": "Ferry times", "text": "The ferry leaves at nine.", "metadata": {}}\n'
                '{"_id": "MED-2", "title": "", "text": "The bakery opens before sunrise."}\n'
                '{"_id": 3, "text": "Storms close the harbour."}\n', encoding='utf-8')
            (source / 'queries.jsonl').write_text(
                '{"_id": "PLAIN-1", "text": "When does the ferry leave?"}\n'
                '{"_id": "PLAIN-2", "text": "Who owns the bakery?"}\n'
                '{"_id": "PLAIN-3", "text": "Why is the harbour closed?"}\n', encoding='utf-8')
            (source / 'qrels/test.tsv').write_text(
                'query-id\tcorpus-id\tscore\nPLAIN-1\tMED-1\t2\nPLAIN-1\tMED-2\t0\nPLAIN-2\tMED-2\t0\nPLAIN-3\t3\t1\n', encoding='utf-8')
            output = Path(directory) / 'frozen'
            kept = convert(source, 'test', 'tiny-beir', 'CC BY-SA 4.0 (stated by the publisher)', 'test fixture', output)
            path = kept['suite']
            self.assertEqual(kept, {'suite': output / 'suite.json', 'passages': 3, 'queries': 2, 'unjudged_queries': 1})
            self.assertNotIn(b'\r', path.read_bytes())      # the same bytes, and the same SHA-256, on every system
            suite = load_suite(path)
            self.assertIs(suite['ignore_identical_ids'], False)
            self.assertEqual([p['input'] for p in suite['passages']],
                             ['Ferry times The ferry leaves at nine.', 'The bakery opens before sunrise.', 'Storms close the harbour.'])
            self.assertEqual([(q['id'], q['category'], q['relevant']) for q in suite['queries']],
                             [('PLAIN-1', 'tiny-beir', {'MED-1': 2}), ('PLAIN-3', 'tiny-beir', {'3': 1})])
            self.assertEqual(suite['license'], 'CC BY-SA 4.0 (stated by the publisher)')
            with self.assertRaises(FileExistsError):
                convert(source, 'test', 'tiny-beir', 'x', 'y', output)
            case = {'identity': {'harness': 'fixture', 'model': 'hashed-words-v1'}, 'suite': str(path), 'synthetic': True,
                    'repeats': 1, 'warmups': 0}
            run = Path(directory) / 'run'
            result = execute({'experiment_id': 'embedding-models', 'mode': 'retrieval', 'parameters': case}, run, ROOT)
            self.assertEqual((result['status'], result['requests']), ('succeeded', 2))
            self.assertEqual([r['top_ids'][0] for r in rows_of(run)], ['MED-1', '3'])
            with patch('builtins.print') as shown:
                main(['--beir', str(source), '--id', 'tiny-two', '--license', 'x', '--origin', 'y', '--ignore-identical-ids',
                      '--output', str(Path(directory) / 'second')])
            self.assertEqual(shown.call_args.args[0], f"{Path(directory) / 'second/suite.json'}: 3 passages, 2 queries, "
                                                      '1 queries without a relevant passage left out')
            self.assertIs(load_suite(Path(directory) / 'second/suite.json')['ignore_identical_ids'], True)
            (source / 'qrels/test.tsv').write_text('query-id\tcorpus-id\tscore\nPLAIN-1\tMED-9\t1\n', encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'not in the corpus'):
                convert(source, 'test', 'tiny-three', 'x', 'y', Path(directory) / 'third')
            self.assertFalse((Path(directory) / 'third').exists())       # a refused dataset leaves no output directory

    def test_a_passage_with_only_a_title_is_kept(self):
        from llm_eval.experiments.embedding_models.prepare import convert
        from llm_eval.experiments.embedding_models.workload import load_suite
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'beir'
            (source / 'qrels').mkdir(parents=True)
            (source / 'corpus.jsonl').write_text(
                '{"_id": "d1", "title": "Ferry times", "text": "The ferry leaves at nine."}\n'
                '{"_id": "d2", "title": "Bakery opening hours on market days", "text": ""}\n', encoding='utf-8')
            (source / 'queries.jsonl').write_text('{"_id": "q1", "text": "When does the bakery open?"}\n', encoding='utf-8')
            (source / 'qrels/test.tsv').write_text('query-id\tcorpus-id\tscore\nq1\td2\t1\n', encoding='utf-8')
            kept = convert(source, 'test', 'title-only', 'x', 'y', Path(directory) / 'frozen')
            self.assertEqual((kept['passages'], kept['queries']), (2, 1))
            self.assertEqual([p['input'] for p in load_suite(kept['suite'])['passages']],
                             ['Ferry times The ferry leaves at nine.', 'Bakery opening hours on market days'])

    def test_judgments_in_json_lines_with_whole_number_scores_are_read(self):
        from llm_eval.experiments.embedding_models.prepare import convert
        from llm_eval.experiments.embedding_models.workload import load_suite
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / 'hub'
            (source / 'qrels').mkdir(parents=True)
            (source / 'corpus.jsonl').write_text(
                '{"_id": "riLRc3", "title": "", "text": "By using the service you agree to these terms."}\n'
                '{"_id": "OZM4Ot", "title": "", "text": "Some features need an account."}\n', encoding='utf-8')
            (source / 'queries.jsonl').write_text(
                '{"_id": "00000", "text": "Using it means you accept the terms."}\n'
                '{"_id": "00001", "text": "Who owns the bakery?"}\n', encoding='utf-8')
            (source / 'qrels/test.jsonl').write_text(
                '{"query-id": "00000", "corpus-id": "riLRc3", "score": 1.0}\n'
                '{"query-id": "00001", "corpus-id": "OZM4Ot", "score": 0.0}\n', encoding='utf-8')
            kept = convert(source, 'test', 'tiny-hub', 'Apache-2.0 (stated by the publisher)', 'test fixture',
                           Path(directory) / 'frozen')
            self.assertEqual((kept['passages'], kept['queries'], kept['unjudged_queries']), (2, 1, 1))
            self.assertEqual(load_suite(kept['suite'])['queries'][0]['relevant'], {'riLRc3': 1})
            (source / 'qrels/test.jsonl').write_text('{"query-id": "00000", "corpus-id": "riLRc3", "score": 0.5}\n',
                                                     encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'whole numbers'):
                convert(source, 'test', 'tiny-half', 'x', 'y', Path(directory) / 'half')
            (source / 'qrels/test.jsonl').unlink()
            with self.assertRaisesRegex(ValueError, 'qrels/test.tsv or qrels/test.jsonl'):
                convert(source, 'test', 'tiny-none', 'x', 'y', Path(directory) / 'none')
            self.assertEqual(sorted(p.name for p in Path(directory).iterdir()), ['frozen', 'hub'])


class ExampleTests(unittest.TestCase):
    def test_every_os_example_plans_five_models_on_three_servers_with_recorded_origins(self):
        from llm_eval.orchestration.planner import compile_campaign
        from llm_eval.reporting.index import origins
        known = origins(ROOT)
        for platform in ('raider-windows', 'raider-wsl', 'raider-ubuntu'):
            with self.subTest(platform=platform):
                jobs = compile_campaign(ROOT / f'configs/examples/embedding-models/{platform}/campaign.json', ROOT)['jobs']
                self.assertEqual(len(jobs), 7)
                self.assertTrue(all(job['status'] == 'planned' and job['hardware_config_id'] == platform for job in jobs))
                identities = [job['parameters']['identity'] for job in jobs]
                self.assertEqual({identity['harness'] for identity in identities}, {'ollama', 'lmstudio', 'koboldcpp'})
                models = {identity['model'] for identity in identities}
                self.assertGreaterEqual(len(models), 5)
                self.assertEqual(models - set(known), set())      # a model without an origin shows as "not recorded"
                suites = [p for job in jobs for p in job['input_files'] if p['path'].endswith('.jsonl')]
                self.assertEqual(len(suites), 14)
                self.assertTrue(all(p['sha256'] == sha256_file(p['path']) for p in suites))

    def test_example_cases_refuse_to_run_until_their_pins_are_resolved(self):
        from llm_eval.experiments.embedding_models import execute
        from llm_eval.orchestration.planner import compile_campaign
        jobs = compile_campaign(ROOT / 'configs/examples/embedding-models/raider-windows/campaign.json', ROOT)['jobs']
        for job in jobs:
            with self.subTest(case=job['case_id']), tempfile.TemporaryDirectory() as directory:
                with patch('llm_eval.experiments.embedding_models.client.embed') as embed, redirect_stderr(io.StringIO()):
                    with self.assertRaisesRegex(ValueError, 'placeholders'):
                        execute(job, Path(directory), ROOT)
                embed.assert_not_called()
                self.assertEqual(list(Path(directory).iterdir()), [])


if __name__ == '__main__':
    unittest.main()
