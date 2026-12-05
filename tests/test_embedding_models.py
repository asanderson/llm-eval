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
            self.assertEqual(suite['queries'][0]['relevant'], {'MED-1': 2})
            self.assertIs(suite['ignore_identical_ids'], False)
            self.assertIs(load_suite(write_suite(base, passages, queries, ignore_identical_ids=True))['ignore_identical_ids'], True)
            with self.assertRaises(ValueError):
                load_suite(write_suite(base, passages, queries, ignore_identical_ids='yes'))
            for change in ('duplicate-passage', 'unknown-relevant', 'zero-grade', 'no-relevant', 'empty-text', 'one-passage',
                           'bad-id', 'duplicate-key', 'duplicate-query', 'extra-field'):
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


if __name__ == '__main__':
    unittest.main()
