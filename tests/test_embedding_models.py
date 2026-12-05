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


if __name__ == '__main__':
    unittest.main()
