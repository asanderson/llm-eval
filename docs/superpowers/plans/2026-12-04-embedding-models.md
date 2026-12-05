# Embedding Models Experiment Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a ninth experiment, `embedding-models`, that measures how well a local embedding model retrieves the right passage for a query (nDCG@10, recall, MRR) and how fast it embeds (indexing throughput, query latency) behind Ollama, LM Studio or KoboldCpp.

**Architecture:** One plugin package, `llm_eval.experiments.embedding_models`, behind the experiment contract of [docs/NEW_EXPERIMENT.md](../../NEW_EXPERIMENT.md). A job embeds every passage of a frozen suite and then every query, ranks the passages by exact cosine similarity in pure Python and scores each ranking against frozen relevance judgments. Three requests before the measurement stop a job whose server does not embed the longest input, drops part of it, or answers as another model.

**Tech Stack:** Python 3.11 to 3.13, standard library only; `unittest`; the existing planner, adapters, telemetry and report code of `llm_eval`.

**Spec:** [2026-12-04-embedding-models-design.md](../specs/2026-12-04-embedding-models-design.md)

**Status:** Part A was built and tested as a prototype, and then this document was executed step by step from a clean checkout of `main` at `67b4a1b`: see [Validation evidence](#validation-evidence). Part B has not been run. Nothing here is a published measurement.

## Global Constraints

- Python 3.11, 3.12 and 3.13 on Linux and Windows. Standard library only in the package and its tests; no new dependency.
- The names are fixed: experiment id `embedding-models`, package `llm_eval.experiments.embedding_models`, mode `retrieval`, benchmark `embedding-retrieval-v1`, supplement file `embedding-models-summary.json`.
- A job talks only to a literal loopback endpoint. It starts no server and downloads nothing. A server that loads a model on request, as Ollama does, loads it at the job's first request.
- Every request sends `truncate: false`. An Ollama request sets `num_ctx` and `num_batch` to `config.context_tokens`.
- Quality uses the first measured repetition of every planned query; a failed or absent query scores zero. Query latency uses every successful measured request; indexing throughput uses the batches of the measured passes that completed.
- A fixture run records `null` for time and tokens. It never invents a measurement, and its scores describe no model.
- Relevance judgments never reach the request code. Passage and query text never enters a report.
- A job prints its errors to standard error with their type and message: the check that stops it, each failed batch, and each failed query of a pass whose passages were all embedded. A campaign records only the type, and keeps standard error in the job's `worker.log`.
- Files in the repository are UTF-8 with LF line endings and one final line break. The two `.jsonl` suite files must match their SHA-256 byte for byte.
- Part A needs no model and no GPU. Only `git fetch`, `git push` and `gh` use the network.
- Part B downloads a file only after the owner has approved it by name, source and size, and deletes every downloaded model after its runs.
- Do not run the whole test suite or a campaign while a measurement campaign is running on the machine: both take the host lock `raider`.
- Work on a branch or worktree of your own, never on `main`. Commit once for each task with the repository's configured identity. The commit commands below give the subject line only: if your session's instructions ask for an attribution trailer, add it with a second `-m` option.
- No closing keyword (`close`, `fix`, `resolve`) before an issue number in a commit message or a pull request body.
- Open the pull request as a draft when Part A is complete, not earlier. The owner merges.

## How to read a step

Every command runs in bash (Git Bash on Windows) from the root of your checkout. Run `export PYTHONPATH="$PWD/src"` once in each shell, so that Python imports this checkout even where an editable install points at another one. On Windows, also run `export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.longpaths GIT_CONFIG_VALUE_0=true` once in each shell: a test clones the repository into a temporary directory, and without long paths some files under `results/` cannot be checked out there. CI sets the same option for the whole system. `python` is the interpreter of an environment that has the project's extras, which CI installs with `python -m pip install -e ".[telemetry,reporting]"`.

A step changes files with one of five instructions. A block is fenced with more backticks than any run of backticks inside it; the content is everything between the two fence lines.

- **Create** `path`: the block is the whole new file.
- **Replace the whole of** `path` **with:** the block is the whole file from now on.
- **In** `path`**, replace this text (it occurs once):** the first block, without its last line break, is the text to find. It can be part of a line, one line or several lines. The block after **with:**, without its last line break, takes its place.
- **Insert into** `tests/test_embedding_models.py` **above the line** `if __name__ == '__main__':`: put the block there, with two blank lines before it and two blank lines after it.
- **Append to** `path`: add the block at the end of the file, after one blank line.

A step runs a command with **Run:** and states the result with **Expected:**. `PASS` means exit status 0 and `FAIL` means any other exit status. Where the line says "The output contains", each string in backticks after it appears in the output. A test step that is expected to fail must fail for the stated reason before you write the code; if it fails for another reason, stop and find out why.

## Before you start

1. Read [docs/NEW_EXPERIMENT.md](../../NEW_EXPERIMENT.md) and the spec.
2. Create a branch in a worktree of its own from the current `main`, set the import path and check the base:

```bash
git fetch origin
git worktree add --no-track -b experiment/embedding-models configs/local/wt/embedding-models origin/main
cd configs/local/wt/embedding-models
export PYTHONPATH="$PWD/src"
python -m unittest tests.test_project
```

The last command ends with `OK`. `configs/local/` is ignored by git, so the worktree does not show up as a change of the main checkout. If `main` has moved since `67b4a1b`, an anchor text of a replace instruction may have changed: find the line it names and apply the same change.

## File map

| New file | Responsibility |
|---|---|
| `src/llm_eval/experiments/embedding_models/__init__.py` | The plugin: `MANIFEST`, `validate`, `execute`, `input_files`, `setup_platforms`, `host_requirements`, `report_supplement`, `GENERIC_RANKING` |
| `src/llm_eval/experiments/embedding_models/vectors.py` | Check a vector, scale it to unit length, exact dot product, tie order, ranking, the fixture embedder |
| `src/llm_eval/experiments/embedding_models/metrics.py` | Scores of one query, totals of a job, indexing throughput |
| `src/llm_eval/experiments/embedding_models/workload.py` | Load and check a frozen suite |
| `src/llm_eval/experiments/embedding_models/settings.py` | Check a case without a server |
| `src/llm_eval/experiments/embedding_models/client.py` | One request in either protocol; check the reply |
| `src/llm_eval/experiments/embedding_models/runtime.py` | A job: the three checks, the passes, the evidence files |
| `src/llm_eval/experiments/embedding_models/reporting.py` | The report supplement |
| `src/llm_eval/experiments/embedding_models/prepare.py` | Freeze a BEIR-layout dataset into a suite |
| `tests/test_embedding_models.py` | 31 tests with stub servers; no model |
| `experiments/embedding-models/experiment.json`, `cases/fixture.json`, seven `cases/*.example.json` | Case aliases, the fixture case, the example cases |
| `experiments/embedding-models/workloads/original-v1.json`, `original-v1/corpus.jsonl`, `original-v1/queries.jsonl`, `LICENSE.md` | The original suite: 48 passages, 24 queries, CC0 |
| `experiments/embedding-models/README.md` | The experiment guide |
| `campaigns/embedding-models-smoke.json` | The fixture campaign |
| `configs/examples/embedding-models/README.md`, `raider-windows/`, `raider-wsl/`, `raider-ubuntu/` | Copy-and-run instructions; a campaign and an inventory for each OS target |

| Changed file | Change |
|---|---|
| `.gitattributes` | LF line endings for the suite's `.jsonl` files |
| `src/llm_eval/experiments/__init__.py` | The registry entry |
| `src/llm_eval/orchestration/quickstart.py` | The preset `embedding-models` |
| `src/llm_eval/reporting/recommend.py` | Title, question and measure of the experiment; wall time as its latency |
| `src/llm_eval/reporting/task_scores.py` | Where the supplement keeps its rows; the index line of a job |
| `.github/workflows/experiment-smoke.yml` | The preset as an option of the fixture workflow |
| `catalog/model-origins.json` | One organization and five models |
| `README.md`, `docs/TEST_DATA.md`, `docs/PLATFORMS.md`, `docs/MODEL_CANDIDATES.md`, `docs/METHODOLOGY.md`, `docs/VISUAL_GUIDE.md` | A row or a section for the experiment |

## Part A: the experiment

Ten tasks build the plugin test first, and Task 11 checks the whole repository. Nothing in Part A needs a model, a GPU or the network. After every task the module `tests.test_embedding_models` passes with the number of tests the task states, and the repository is committed.

### Task 1: Vector checks and exact ranking

**Files:**
- Create: `tests/test_embedding_models.py`
- Create: `src/llm_eval/experiments/embedding_models/__init__.py`
- Create: `src/llm_eval/experiments/embedding_models/vectors.py`

**Interfaces:**
- Consumes: `llm_eval.common.digest(value)` (exists): the SHA-256 of a value written as sorted JSON. In this task only the test uses it.
- Produces, in `vectors.py`:
  - `unit(values, output_dimensions=None) -> (array('d'), float)`: the vector scaled to unit length, and the length of the reply as the server returned it. `output_dimensions` keeps the leading values before scaling. It raises `ValueError` unless `values` is a non-empty list of finite numbers with a length above zero.
  - `dot(a, b) -> float`: the dot product, summed with `math.fsum`.
  - `tie_order(ids) -> list[int]`: passage positions sorted by id, the larger id first.
  - `ranking(query, vectors, order) -> (list[int], list[float])`: positions with the best first, and the score of every position.
  - `hash_vector(text, dimensions=FIXTURE_DIMENSIONS) -> list[float]` and `FIXTURE_DIMENSIONS = 256`: the fixture embedder.

**Why it is built this way.** `math.fsum` returns the same float on Python 3.11, 3.12 and 3.13, so a ranking never depends on the interpreter. Do not replace it with `math.sumprod` (Python 3.11 does not have it, and it gave a different result for 43 % of 5,183 products in a check on 2026-12-04) or with NumPy (a new dependency). `ranking` sorts `order` by score with a stable sort, so passages with equal scores stay in the order of `tie_order`: the larger id first, as `trec_eval` ranks them.

- [ ] **Step 1: Write the failing tests**

The header imports the standard-library modules and the `llm_eval.common` helpers that the tests of all tasks use, so later steps only add code below it. Each test imports the modules of the experiment itself, so a module that does not exist yet fails only the tests that need it.

**Create** `tests/test_embedding_models.py`:

```python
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
```

- [ ] **Step 2: Run the tests and see them fail**

Run:

```bash
python -m unittest tests.test_embedding_models
```

Expected: FAIL. The four new tests end with an error, because the package does not exist yet. The output contains: `No module named 'llm_eval.experiments.embedding_models'`; `FAILED (errors=4)`.

- [ ] **Step 3: Write the code**

**Create** `src/llm_eval/experiments/embedding_models/__init__.py`:

```python
"""Retrieval quality and speed of local embedding models behind Ollama or OpenAI-compatible servers."""
```

**Create** `src/llm_eval/experiments/embedding_models/vectors.py`:

```python
"""Vector checks, cosine ranking and the deterministic fixture embedder."""
from array import array
import hashlib
import math
import operator
import re

FIXTURE_DIMENSIONS = 256
_WORD = re.compile(r'[a-z0-9]+')


def unit(values, output_dimensions=None):
    """(unit vector, L2 norm as returned) of one embedding. `output_dimensions` keeps the leading values only
    (Matryoshka truncation) before the vector is scaled to unit length; the norm describes the full reply."""
    if not isinstance(values, list) or not values:
        raise ValueError('Embedding must be a nonempty list of numbers')
    if any(isinstance(v, bool) or not isinstance(v, (int, float)) for v in values):
        raise ValueError('Embedding values must be numbers')
    try:
        numbers = [float(v) for v in values]
    except OverflowError as exc:
        raise ValueError('Embedding values must be finite') from exc
    if not all(map(math.isfinite, numbers)):
        raise ValueError('Embedding values must be finite')
    kept = numbers[:output_dimensions] if output_dimensions else numbers
    length = math.sqrt(math.fsum(v * v for v in kept))
    if length == 0 or not math.isfinite(length):
        raise ValueError('Embedding has no usable length')
    return array('d', (v / length for v in kept)), math.sqrt(math.fsum(v * v for v in numbers))


def dot(a, b):
    """Dot product with exactly rounded summation: the same float on every supported Python version."""
    return math.fsum(map(operator.mul, a, b))


def tie_order(ids):
    """Passage positions in the order equal scores are ranked: larger id first, as trec_eval breaks ties."""
    return sorted(range(len(ids)), key=ids.__getitem__, reverse=True)


def ranking(query, vectors, order):
    """(positions best first, scores by position) for unit vectors. `order` comes from `tie_order`."""
    scores = [dot(query, vector) for vector in vectors]
    return sorted(order, key=scores.__getitem__, reverse=True), scores


def hash_vector(text, dimensions=FIXTURE_DIMENSIONS):
    """Signed bag-of-words buckets for fixtures. It measures no model: equal words give equal vectors everywhere."""
    vector = [0.0] * dimensions
    for word in _WORD.findall(text.lower()):
        value = int.from_bytes(hashlib.sha256(word.encode('utf-8')).digest()[:8], 'big')
        vector[value % dimensions] += 1.0 if value >> 63 else -1.0
    return vector
```

- [ ] **Step 4: Run the tests and see them pass**

Run:

```bash
python -m unittest tests.test_embedding_models
```

Expected: PASS. The output contains: `Ran 4 tests`; `OK`.

- [ ] **Step 5: Commit**

Run:

```bash
git add tests/test_embedding_models.py src/llm_eval/experiments/embedding_models
git commit -m "Add vector checks and exact cosine ranking for embedding retrieval"
git status --short
```

Expected: PASS. The last command prints nothing: the working tree is clean.

### Task 2: Retrieval metrics

**Files:**
- Modify: `tests/test_embedding_models.py`
- Create: `src/llm_eval/experiments/embedding_models/metrics.py`

**Interfaces:**
- Consumes: `llm_eval.report.quantile(values, q)` (exists): a quantile with linear interpolation, `None` for an empty list.
- Produces, in `metrics.py`:
  - `query_metrics(ranked, relevant) -> dict` with the keys `ndcg_at_10`, `recall_at_1`, `recall_at_5`, `recall_at_10`, `reciprocal_rank_at_10`, `first_relevant_rank` and `quality_pass`. `ranked` is a list of passage ids with the best first, or `None` for a query without a ranking, which scores zero. `relevant` maps a passage id to a grade above zero.
  - `aggregate(rows, planned, repeats) -> dict`: the scores of one group of queries of one job. Keys: `planned_queries`, `scored_queries`, `failed_queries`, `missing_queries`, `planned_requests`, `successful_requests`, `ndcg_at_10`, `recall_at_1`, `recall_at_5`, `recall_at_10`, `mrr_at_10`, `top1_rate`, `query_latency` (`requests`, `p50_s`, `p95_s`), `query_tokens_median` and `ranking_stability`.
  - `indexing_summary(passes) -> dict`: throughput of the measured indexing passes that completed.
  - `number(value) -> bool`, `DEFINITIONS` (the metric definitions, which the report supplement stores in `embedding-models-summary.json`) and `CUTOFF = 10`.

**Why it is built this way.** The definitions are those of `trec_eval`, the scorer behind BEIR and MTEB: nDCG@10 with the grade as gain and a log2(rank + 1) discount. The values in the first test were computed by hand: for the grades 2 and 1 found at ranks 2 and 4, DCG is 2 / log2(3) + 1 / log2(5) = 1.692536 and the ideal DCG is 2 + 1 / log2(3) = 2.630930, so nDCG@10 is 0.643322. Every mean divides by the number of planned queries, so a failed or absent query counts as zero and a later success never replaces it.

- [ ] **Step 1: Write the failing tests**

**Insert into** `tests/test_embedding_models.py` **above the line** `if __name__ == '__main__':`**:**

```python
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
```

- [ ] **Step 2: Run the tests and see them fail**

Run:

```bash
python -m unittest tests.test_embedding_models
```

Expected: FAIL. The four new tests end with an error, and the four tests of Task 1 pass. The output contains: `No module named 'llm_eval.experiments.embedding_models.metrics'`; `FAILED (errors=4)`.

- [ ] **Step 3: Write the code**

**Create** `src/llm_eval/experiments/embedding_models/metrics.py`:

```python
"""Retrieval metrics on ranked passage ids. Definitions follow trec_eval: ndcg_cut_10 with linear gain,
recall_1/5/10 over all judged-relevant passages and the reciprocal rank of the first relevant passage within 10."""
import math
from statistics import median

from llm_eval.report import quantile

CUTOFF = 10
DEFINITIONS = {
    'ndcg_at_10': 'DCG@10 / ideal DCG@10; gain is the relevance grade, discount log2(rank + 1)',
    'recall_at_k': 'judged-relevant passages in the top k / all judged-relevant passages of the query',
    'mrr_at_10': 'mean of 1 / rank of the first relevant passage, 0 when none is in the top 10',
    'top1_rate': 'share of planned queries whose first passage is judged relevant',
    'denominator': 'every planned query; a failed or absent query scores zero',
}


def number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool) and math.isfinite(value)


def dcg(gains):
    return math.fsum(gain / math.log2(rank + 1) for rank, gain in enumerate(gains, 1))


def query_metrics(ranked, relevant):
    """Scores of one ranked list of passage ids, best first. `relevant` maps passage id to a positive grade.
    `ranked=None` is a query without a ranking: every score is zero, so it stays in the denominator."""
    ranked = ranked or []
    top = ranked[:CUTOFF]
    first = next((rank for rank, passage in enumerate(ranked, 1) if passage in relevant), None)

    def recall(k):
        return len(relevant.keys() & set(ranked[:k])) / len(relevant)
    return {'ndcg_at_10': dcg(relevant.get(p, 0) for p in top) / dcg(sorted(relevant.values(), reverse=True)[:CUTOFF]),
            'recall_at_1': recall(1), 'recall_at_5': recall(5), 'recall_at_10': recall(10),
            'reciprocal_rank_at_10': 1 / first if first and first <= CUTOFF else 0.0,
            'first_relevant_rank': first, 'quality_pass': bool(top) and top[0] in relevant}


def aggregate(rows, planned, repeats):
    """One cohort of one job. Quality uses the first measured repetition of every planned query; timing uses
    every successful measured request. Warmups are ignored."""
    measured = [r for r in rows if not r.get('warmup')]
    first = {r['task_id']: r for r in measured if r.get('repetition') == 0}
    wanted = [task['task_id'] for task in planned]
    scored = [first[t] for t in wanted if t in first and first[t].get('status') == 'ok']
    count = len(wanted)

    def mean(key):
        return math.fsum(r[key] for r in scored) / count if count else None
    times = [r['elapsed_s'] for r in measured if r.get('status') == 'ok' and number(r.get('elapsed_s'))]
    tokens = [r['prompt_tokens'] for r in measured if r.get('status') == 'ok' and number(r.get('prompt_tokens'))]
    tops = {}
    for r in measured:
        if r.get('status') == 'ok':
            tops.setdefault(r['task_id'], []).append(tuple(r.get('top_ids') or ()))
    return {'planned_queries': count, 'scored_queries': len(scored),
            'failed_queries': sum(t in first for t in wanted) - len(scored),
            'missing_queries': sum(t not in first for t in wanted),
            'planned_requests': count * repeats, 'successful_requests': sum(r.get('status') == 'ok' for r in measured),
            'ndcg_at_10': mean('ndcg_at_10'), 'recall_at_1': mean('recall_at_1'), 'recall_at_5': mean('recall_at_5'),
            'recall_at_10': mean('recall_at_10'), 'mrr_at_10': mean('reciprocal_rank_at_10'),
            'top1_rate': sum(r['quality_pass'] is True for r in scored) / count if count else None,
            'query_latency': {'requests': len(times), 'p50_s': quantile(times, .5), 'p95_s': quantile(times, .95)},
            'query_tokens_median': median(tokens) if tokens else None,
            'ranking_stability': {'queries_repeated': sum(len(v) > 1 for v in tops.values()),
                                  'queries_with_changed_top10': sum(len(set(v)) > 1 for v in tops.values())}}


def indexing_summary(passes):
    """Throughput of the measured indexing passes that completed. A pass is one embedding of the whole corpus."""
    measured = [p for p in passes if not p.get('warmup')]
    done = [p for p in measured if p.get('status') == 'ok']
    batches = [b for p in done for b in p['batches']]
    seconds = [b['elapsed_s'] for b in batches if number(b.get('elapsed_s'))]
    timed = bool(batches) and len(seconds) == len(batches)
    total = math.fsum(seconds) if timed else None
    counted = timed and all(number(b.get('prompt_tokens')) for b in batches)
    texts = sum(b['texts'] for b in batches)

    def steady(group):
        values = [b['elapsed_s'] for p in group for b in p['batches'][1:] if number(b.get('elapsed_s'))]
        return median(values) if values else None
    completed = [p for p in passes if p.get('status') == 'ok']
    opening, later = steady(completed[:1]), steady(completed[1:])
    return {'measured_passes': len(measured), 'completed_passes': len(done),
            'passages_per_pass': done[0]['passages'] if done else None,
            'passages_per_s': texts / total if total else None,
            'tokens_per_s': sum(b['prompt_tokens'] for b in batches) / total if counted and total else None,
            'tokens_per_passage': sum(b['prompt_tokens'] for b in batches) / texts if counted and texts else None,
            'batch_p50_s': quantile(seconds, .5) if timed else None, 'batch_p95_s': quantile(seconds, .95) if timed else None,
            'pass_median_s': median(math.fsum(b['elapsed_s'] for b in p['batches']) for p in done) if timed else None,
            'first_pass_slowdown': opening / later if opening and later else None}
```

- [ ] **Step 4: Run the tests and see them pass**

Run:

```bash
python -m unittest tests.test_embedding_models
```

Expected: PASS. The output contains: `Ran 8 tests`; `OK`.

- [ ] **Step 5: Commit**

Run:

```bash
git add tests/test_embedding_models.py src/llm_eval/experiments/embedding_models/metrics.py
git commit -m "Add retrieval metrics with trec_eval definitions"
git status --short
```

Expected: PASS. The last command prints nothing: the working tree is clean.

### Task 3: The frozen suite format and the original suite

**Files:**
- Modify: `tests/test_embedding_models.py`
- Create: `src/llm_eval/experiments/embedding_models/workload.py`
- Create: `experiments/embedding-models/workloads/original-v1.json`
- Create: `experiments/embedding-models/workloads/original-v1/corpus.jsonl`
- Create: `experiments/embedding-models/workloads/original-v1/queries.jsonl`
- Create: `experiments/embedding-models/workloads/LICENSE.md`
- Modify: `.gitattributes`

**Interfaces:**
- Consumes (all exist): `llm_eval.common.read_json(path)` and `sha256_file(path)`; `llm_eval.core.contracts.fields(value, allowed, required)`, which refuses unknown and missing keys, and `identifier(value)`, which accepts a lowercase id of at most 100 characters.
- Produces, in `workload.py`:
  - `load_suite(path) -> dict` with the keys `id`, `origin`, `license`, `passages` (a list of `{'id', 'input'}`), `queries` (a list of `{'id', 'category', 'input', 'relevant'}`), `ignore_identical_ids` (a boolean), `files` (the resolved paths of the corpus and the queries file) and `sha256` (`{'suite', 'corpus', 'queries'}`). It raises `ValueError` for any defect.
  - `suite_file(base, name) -> Path`, the limits `MAX_PASSAGES`, `MAX_QUERIES`, `MAX_FILE_BYTES`, `MAX_TEXT_CHARS` and `MAX_GRADE`, and the id pattern `ITEM_ID`.

**Why it is built this way.** A suite is three files: `suite.json` names `corpus.jsonl` and `queries.jsonl` with their SHA-256, so the planner can hash all three into a job and a changed file is refused. The embedding input of a passage is its title, one space and its text, which is the BEIR convention. Passage and query ids keep their upstream spelling (`MED-10`, `PLAIN-2`), so they have a pattern of their own and do not use `identifier`.

- [ ] **Step 1: Write the failing tests**

**Insert into** `tests/test_embedding_models.py` **above the line** `if __name__ == '__main__':`**:**

```python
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
```

- [ ] **Step 2: Run the tests and see them fail**

Run:

```bash
python -m unittest tests.test_embedding_models
```

Expected: FAIL. The two new tests end with an error. The output contains: `No module named 'llm_eval.experiments.embedding_models.workload'`; `FAILED (errors=2)`.

- [ ] **Step 3: Write the code**

**Create** `src/llm_eval/experiments/embedding_models/workload.py`:

```python
"""Frozen passages, queries and relevance judgments for local embedding retrieval."""
from __future__ import annotations

import json
from pathlib import Path, PurePosixPath
import re

from llm_eval.common import read_json, sha256_file
from llm_eval.core.contracts import fields, identifier

MAX_PASSAGES = 20000
MAX_QUERIES = 5000
MAX_FILE_BYTES = 64 * 1024 * 1024
MAX_TEXT_CHARS = 100000
MAX_GRADE = 3
ITEM_ID = re.compile(r'[A-Za-z0-9][A-Za-z0-9._:-]{0,127}')
SUITE_REQUIRED = {'schema_version', 'id', 'origin', 'license', 'corpus', 'queries'}
SUITE_FIELDS = SUITE_REQUIRED | {'ignore_identical_ids'}


def _text(value, name, limit=MAX_TEXT_CHARS):
    if not isinstance(value, str) or not value.strip() or len(value) > limit:
        raise ValueError(name + ' must be nonempty bounded text')
    return value


def _item_id(value, name):
    if not isinstance(value, str) or not ITEM_ID.fullmatch(value):
        raise ValueError(name + ' must be 1 to 128 characters of A-Z a-z 0-9 . _ : - and start with a letter or digit')
    return value


def suite_file(base, name):
    """A portable, regular file below the suite directory, with no symlink indirection."""
    _text(name, 'file', 1000)
    relative = PurePosixPath(name)
    if relative.is_absolute() or '..' in relative.parts or '\\' in name or ':' in name:
        raise ValueError('Suite files must stay below the suite directory using relative POSIX paths')
    path = Path(base)
    for part in relative.parts:
        path = path / part
        if path.is_symlink():
            raise ValueError('Symlinked suite files are not supported')
    if not path.is_file() or not path.resolve().is_relative_to(Path(base).resolve()):
        raise ValueError('Suite file is missing or outside the suite directory')
    return path.resolve()


def _pairs(items):
    result = {}
    for key, value in items:
        if key in result:
            raise ValueError('Duplicate JSON key')
        result[key] = value
    return result


def _constant(value):
    raise ValueError('Non-finite JSON constant')


def _records(base, entry, name):
    fields(entry, {'file', 'sha256'}, {'file', 'sha256'})
    if not isinstance(entry['sha256'], str) or not re.fullmatch('[0-9a-f]{64}', entry['sha256']):
        raise ValueError(name + '.sha256 must be a lowercase SHA256')
    path = suite_file(base, entry['file'])
    if path.stat().st_size > MAX_FILE_BYTES:
        raise ValueError(name + ' file exceeds 64 MiB')
    if sha256_file(path) != entry['sha256']:
        raise ValueError(name + ' SHA256 does not match the frozen file')
    rows = []
    with path.open(encoding='utf-8', newline='') as handle:
        for line in handle:
            if line.strip():
                rows.append(json.loads(line, object_pairs_hook=_pairs, parse_constant=_constant))
    return path, rows


def load_suite(path):
    """Validate a whole frozen suite and return it with the embedding input of every passage."""
    path = Path(path).resolve()
    suite = read_json(path)
    fields(suite, SUITE_FIELDS, SUITE_REQUIRED)
    if type(suite['schema_version']) is not int or suite['schema_version'] != 1:
        raise ValueError('Embedding suite schema_version must be 1')
    if type(suite.get('ignore_identical_ids', False)) is not bool:
        raise ValueError('ignore_identical_ids must be a boolean')
    identifier(suite['id'])
    for key in ('origin', 'license'):
        _text(suite[key], key, 4000)
    corpus_path, corpus = _records(path.parent, suite['corpus'], 'corpus')
    queries_path, queries = _records(path.parent, suite['queries'], 'queries')
    if not 2 <= len(corpus) <= MAX_PASSAGES:
        raise ValueError(f'A suite needs between 2 and {MAX_PASSAGES} passages')
    if not 1 <= len(queries) <= MAX_QUERIES:
        raise ValueError(f'A suite needs between 1 and {MAX_QUERIES} queries')
    passages, known = [], set()
    for row in corpus:
        fields(row, {'id', 'title', 'text'}, {'id', 'text'})
        _item_id(row['id'], 'passage id')
        if row['id'] in known:
            raise ValueError('Duplicate passage id')
        known.add(row['id'])
        _text(row['text'], 'passage text')
        title = row.get('title', '')
        if not isinstance(title, str) or len(title) > 1000:
            raise ValueError('passage title must be bounded text')
        # The BEIR convention: title, one space, text.
        passages.append({'id': row['id'], 'input': (title + ' ' + row['text']).strip()})
    tasks, seen = [], set()
    for row in queries:
        fields(row, {'id', 'category', 'text', 'relevant'}, {'id', 'category', 'text', 'relevant'})
        _item_id(row['id'], 'query id')
        if row['id'] in seen:
            raise ValueError('Duplicate query id')
        seen.add(row['id'])
        identifier(row['category'])
        _text(row['text'], 'query text')
        relevant = row['relevant']
        if not isinstance(relevant, dict) or not relevant:
            raise ValueError('Every query needs at least one relevant passage')
        for passage, grade in relevant.items():
            if passage not in known:
                raise ValueError('A relevant passage is not in the corpus')
            if type(grade) is not int or not 1 <= grade <= MAX_GRADE:
                raise ValueError(f'Relevance grades are integers from 1 to {MAX_GRADE}')
        tasks.append({'id': row['id'], 'category': row['category'], 'input': row['text'], 'relevant': dict(relevant)})
    return {'id': suite['id'], 'origin': suite['origin'], 'license': suite['license'], 'passages': passages, 'queries': tasks,
            'ignore_identical_ids': suite.get('ignore_identical_ids', False),
            'files': [str(corpus_path), str(queries_path)],
            'sha256': {'suite': sha256_file(path), 'corpus': suite['corpus']['sha256'], 'queries': suite['queries']['sha256']}}
```

The suite files follow. Write them as UTF-8 with LF line endings and one final line break; the next step checks their SHA-256. The texts are original and fictional: do not reword them, because the hashes and several test values depend on every character.

**Create** `experiments/embedding-models/workloads/original-v1/corpus.jsonl`:

```json
{"id": "ferry-weekdays", "text": "On weekdays the Brindle Point ferry leaves the north quay at 07:10, 09:40 and 16:25. The crossing takes thirty-five minutes, and boarding closes five minutes before departure."}
{"id": "ferry-weekends", "text": "On Saturdays and Sundays the Brindle Point ferry sails only twice, at 08:30 and at 17:00. There is no early crossing at the weekend, and the ticket office opens half an hour before each sailing."}
{"id": "ferry-refunds", "text": "Ferry tickets are refunded in full when the harbour master closes the port because the wind is above forty knots. In all other cases a ticket cannot be refunded once boarding has begun."}
{"id": "ferry-bicycles", "text": "Bicycles travel free on the ferry outside the morning peak. Between 07:00 and 09:00 a bicycle needs a supplement of two crowns, paid at the ticket office before boarding."}
{"id": "ferry-dogs", "text": "Dogs are welcome on the car deck of the ferry if they are kept on a lead. Dogs are not allowed in the upper lounge, where food is served."}
{"id": "ferry-night-boat", "text": "A night boat runs only during the Lantern Festival. It leaves the north quay at 23:15 and returns at one in the morning, and ordinary day tickets are not valid on it."}
{"id": "library-loans", "text": "Library books can be borrowed for twenty-one days and films for seven days. A loan can be renewed twice unless another member has reserved the item."}
{"id": "library-late-fees", "text": "An overdue library item costs 0.20 crowns for each day it is late, up to a limit of six crowns per item. Cards held by children are exempt from late fees."}
{"id": "library-silent-room", "text": "The east reading room of the library is a silent room. Phones must be switched off there, and group study is not permitted in it at any time."}
{"id": "library-group-rooms", "text": "Groups who want to study together can book one of the glass rooms on the second floor of the library for up to two hours. Conversation is expected in these rooms."}
{"id": "library-printing", "text": "Printing at the library costs 0.10 crowns per page in black and 0.40 crowns per page in colour. Members get their first twenty pages of each month free."}
{"id": "library-seeds", "text": "The library keeps a seed collection. A member may take up to five packets each season and is asked to bring back seeds saved from the harvest."}
{"id": "kiln-temperatures", "text": "The studio fires bisque ware to 950 °C. Earthenware glaze firings run to 1060 °C and stoneware glaze firings to 1240 °C, each with a short hold at the top temperature."}
{"id": "kiln-cooling", "text": "Do not open the kiln lid until the display shows a temperature below 120 °C. Opening it earlier lets cold air in, which cracks glazes and can damage the elements."}
{"id": "kiln-loading", "text": "When loading the kiln, leave a finger width between pieces. Glazed surfaces must never touch a shelf, and every shelf needs a fresh coat of kiln wash."}
{"id": "kiln-error-codes", "text": "If the kiln controller shows error code E4, the thermocouple has failed: switch the kiln off and call a technician. Error code E7 means that the door switch is open."}
{"id": "kiln-ventilation", "text": "The extractor fan in the kiln room must run for the whole firing and for two hours after it ends. Never fire the kiln while the fan is out of order."}
{"id": "kiln-clay-storage", "text": "Wrap unused clay tightly in plastic and store it in the cool cupboard. Clay that has dried out can be reclaimed by soaking it in water and wedging it again."}
{"id": "clinic-booking", "text": "Appointments at the clinic can be booked by phone from 08:00 or through the website at any time. Same-day appointments are released at 08:00 each morning."}
{"id": "clinic-cancelling", "text": "Please cancel a clinic appointment at least four hours before it starts. A patient who misses three appointments in one year receives a warning letter."}
{"id": "clinic-prescriptions", "text": "A repeat prescription takes two working days to prepare. Ask for it at the pharmacy or with the online form; repeat prescriptions are not accepted by phone."}
{"id": "clinic-flu-vaccine", "text": "From October the clinic offers the flu vaccine to adults over sixty and to people with asthma. On Saturdays no appointment is needed for it."}
{"id": "clinic-test-results", "text": "Results of a blood test are ready three working days after the sample is taken. The clinic calls you only when a result needs a follow-up."}
{"id": "clinic-travel-advice", "text": "Advice on staying healthy abroad is given by appointment only. Book it at least six weeks before you leave, because some vaccines need several doses."}
{"id": "hut-season", "text": "The Corrie Hut is staffed from the middle of June to the end of September. Outside that season only the winter room is open, with six bunks and no heating."}
{"id": "hut-route", "text": "The climb from Alder Bridge to the Corrie Hut takes about three and a half hours. The path is marked with red and white stripes, and the Stone Spring is the last place to fill a bottle."}
{"id": "hut-weather", "text": "In July and August thunderstorms are common around the Corrie Hut in the afternoon. Set out before seven and turn back if clouds are building by midday."}
{"id": "hut-reservations", "text": "A group of more than six people needs a reservation at the Corrie Hut, with a deposit of ten crowns per person. The deposit is returned if you cancel at least two days ahead."}
{"id": "hut-meals", "text": "Dinner at the Corrie Hut is served at 18:30 and breakfast from 05:30. Say when you book if you need a vegetarian meal."}
{"id": "hut-rubbish", "text": "Nothing is collected from the Corrie Hut, so carry all your rubbish back down to the valley. Empty gas canisters must not be left behind."}
{"id": "tallybook-3-2", "text": "Tallybook version 3.2 adds export to CSV files and corrects a rounding fault in tax totals. Reports now open on the month that was viewed last."}
{"id": "tallybook-3-3", "text": "Tallybook version 3.3 removes the legacy sync server. Anyone who still uses it has to move to account sync before the first of March, or their devices will stop updating."}
{"id": "tallybook-password-reset", "text": "A password reset link for Tallybook stops working thirty minutes after it is sent. If yours has expired, ask for a new link from the sign-in page."}
{"id": "tallybook-backups", "text": "Tallybook makes an automatic backup every night at 02:00 and keeps the backups of the last 14 days. A backup that you start yourself is kept until you delete it."}
{"id": "tallybook-import", "text": "Tallybook imports CSV and OFX files of up to 10 MB. It recognises a duplicate transaction by its date, amount and payee and skips it."}
{"id": "tallybook-two-step", "text": "Two-step sign-in for Tallybook is switched on under Security. The recovery codes are shown once, when you switch it on, and cannot be displayed again."}
{"id": "bakery-rye-loaf", "text": "For the rye loaf mix 500 g of rye flour, 350 g of water, 100 g of sourdough starter and 10 g of salt. Let the dough rise for four hours and bake it for fifty minutes at 220 °C."}
{"id": "bakery-storing-bread", "text": "Keep bread in a cloth bag at room temperature and eat it within three days. Do not put it in the refrigerator, where it goes stale faster; freeze slices instead."}
{"id": "bakery-starter-care", "text": "Feed a sourdough starter with equal weights of flour and water once a day if it stands in the kitchen, or once a week if it is kept in the fridge."}
{"id": "bakery-oat-biscuits", "text": "The oat biscuits are made from oats, butter, sugar and golden syrup and contain no eggs. Bake them for twelve minutes at 180 °C until the edges turn brown."}
{"id": "bakery-crumb-faults", "text": "A dense crumb usually means that the dough rose for too short a time or had too little water. A gummy crumb means the loaf was cut while it was still hot."}
{"id": "bakery-allergens", "text": "The seeded roll contains wheat and sesame. The oat biscuit contains gluten and milk but no nuts. Ask at the counter for the full list of ingredients."}
{"id": "garden-watering", "text": "From May to September a hose may be used in the community garden only before 09:00 and after 19:00. Watering cans may be used at any time of day."}
{"id": "garden-plot-fees", "text": "The annual fee for the community garden is 30 crowns for a half plot and 55 crowns for a full plot. Fees are due by 31 January."}
{"id": "garden-compost", "text": "Green waste and plain cardboard are welcome in the compost bays of the garden. Cooked food, meat and dairy must not be put in them, because they attract rats."}
{"id": "garden-bonfires", "text": "Bonfires are not permitted in the community garden at any time of year. Woody prunings can be left at the tool shed, where they are chipped for the paths."}
{"id": "garden-bees", "text": "Beehives may be kept in the community garden only with the written consent of the committee. No plot may hold more than two hives."}
{"id": "garden-waiting-list", "text": "Free plots in the community garden are offered in the order in which people applied. An offer lapses if it is not answered within 14 days."}
```

**Create** `experiments/embedding-models/workloads/original-v1/queries.jsonl`:

```json
{"id": "q01", "category": "lexical", "text": "What does error code E4 on the kiln controller mean?", "relevant": {"kiln-error-codes": 2}}
{"id": "q02", "category": "lexical", "text": "For how many days can library books be borrowed?", "relevant": {"library-loans": 2}}
{"id": "q03", "category": "lexical", "text": "What is the annual fee for a full plot in the community garden?", "relevant": {"garden-plot-fees": 2}}
{"id": "q04", "category": "lexical", "text": "Which file types and file size does the Tallybook import accept?", "relevant": {"tallybook-import": 2}}
{"id": "q05", "category": "paraphrase", "text": "Will a loaf last longer if I chill it?", "relevant": {"bakery-storing-bread": 2}}
{"id": "q06", "category": "paraphrase", "text": "How soon will I hear what the laboratory found in my sample?", "relevant": {"clinic-test-results": 2}}
{"id": "q07", "category": "paraphrase", "text": "May I burn cut branches on my allotment?", "relevant": {"garden-bonfires": 2}}
{"id": "q08", "category": "paraphrase", "text": "The email for choosing a new login secret no longer works. Why?", "relevant": {"tallybook-password-reset": 2}}
{"id": "q09", "category": "hard-negative", "text": "At what times does the ferry leave on a Sunday?", "relevant": {"ferry-weekends": 2}}
{"id": "q10", "category": "hard-negative", "text": "Where in the library can a group study together?", "relevant": {"library-group-rooms": 2}}
{"id": "q11", "category": "hard-negative", "text": "Until when can a reservation at the hut be cancelled without losing the deposit?", "relevant": {"hut-reservations": 2}}
{"id": "q12", "category": "hard-negative", "text": "Which Tallybook version takes away the old sync server?", "relevant": {"tallybook-3-3": 2}}
{"id": "q13", "category": "numeric-detail", "text": "Which boat leaves the quay at 23:15?", "relevant": {"ferry-night-boat": 2}}
{"id": "q14", "category": "numeric-detail", "text": "What costs 0.40 crowns per page?", "relevant": {"library-printing": 2}}
{"id": "q15", "category": "numeric-detail", "text": "What has to fall below 120 °C before it may be opened?", "relevant": {"kiln-cooling": 2}}
{"id": "q16", "category": "numeric-detail", "text": "What lapses after 14 days without an answer?", "relevant": {"garden-waiting-list": 2}}
{"id": "q17", "category": "negation", "text": "Where on the ferry are dogs not allowed?", "relevant": {"ferry-dogs": 2}}
{"id": "q18", "category": "negation", "text": "In which library room is group study not permitted?", "relevant": {"library-silent-room": 2}}
{"id": "q19", "category": "negation", "text": "Which request does the clinic not accept by phone?", "relevant": {"clinic-prescriptions": 2}}
{"id": "q20", "category": "negation", "text": "Which baked item is made without eggs?", "relevant": {"bakery-oat-biscuits": 2}}
{"id": "q21", "category": "multi-relevant", "text": "When does the Brindle Point ferry sail?", "relevant": {"ferry-weekdays": 2, "ferry-weekends": 2, "ferry-night-boat": 1}}
{"id": "q22", "category": "multi-relevant", "text": "How do I keep a sourdough starter alive and my bread fresh?", "relevant": {"bakery-starter-care": 2, "bakery-storing-bread": 2}}
{"id": "q23", "category": "multi-relevant", "text": "What does the library charge money for?", "relevant": {"library-late-fees": 2, "library-printing": 2}}
{"id": "q24", "category": "multi-relevant", "text": "What should I know before walking up to the Corrie Hut in summer?", "relevant": {"hut-route": 2, "hut-weather": 2, "hut-season": 1}}
```

**Create** `experiments/embedding-models/workloads/original-v1.json`:

```json
{
  "schema_version": 1,
  "id": "embedding-original-v1",
  "origin": "Original fictional passages, queries and relevance judgments written for this experiment",
  "license": "CC0-1.0",
  "corpus": {
    "file": "original-v1/corpus.jsonl",
    "sha256": "721d1dde279494958c9028ce8259d1ef095fded87db5ed880524f28373232068"
  },
  "queries": {
    "file": "original-v1/queries.jsonl",
    "sha256": "188da33a2dfef145d348423dedcad26ad73052082502c9f80933abcb01e15ab4"
  }
}
```

**Create** `experiments/embedding-models/workloads/LICENSE.md`:

```markdown
# Original fixture license

The original fictional passages, queries and relevance judgments in this
directory are dedicated to the public domain under CC0 1.0. They were authored
for this experiment and do not reproduce a public retrieval benchmark, private
documents or model-generated benchmark results.

The names, timetables, prices and rules in the passages are invented. Fixture
scores test software behavior and do not measure an embedding model, a server
or hardware.

Public datasets are not part of this directory. An operator who freezes one
with the conversion helper keeps it outside the repository and states its
license and origin in the suite file.
```

The next rule keeps the two `.jsonl` files at LF on every checkout, Windows included. On Windows, git checks `.gitattributes` itself out with CRLF line endings: keep the line endings the file has. Git stores LF either way.

**In** `.gitattributes`**, replace this text (it occurs once):**

```text
experiments/categorization/workloads/**/*.txt text eol=lf
```

**with:**

```text
experiments/categorization/workloads/**/*.txt text eol=lf
experiments/embedding-models/workloads/**/*.jsonl text eol=lf
```

- [ ] **Step 4: Check the hashes of the suite files**

Run:

```bash
python - <<'EOF'
from llm_eval.common import sha256_file
for name in ('corpus', 'queries'):
    print(name, sha256_file(f'experiments/embedding-models/workloads/original-v1/{name}.jsonl'))
EOF
```

Expected: PASS. The output contains: `corpus 721d1dde279494958c9028ce8259d1ef095fded87db5ed880524f28373232068`; `queries 188da33a2dfef145d348423dedcad26ad73052082502c9f80933abcb01e15ab4`.

A different hash means the file differs from the block above, usually by its line endings or its final line break.

- [ ] **Step 5: Run the tests and see them pass**

Run:

```bash
python -m unittest tests.test_embedding_models
```

Expected: PASS. The output contains: `Ran 10 tests`; `OK`.

- [ ] **Step 6: Commit**

Run:

```bash
git add .gitattributes experiments/embedding-models/workloads src/llm_eval/experiments/embedding_models/workload.py tests/test_embedding_models.py
git commit -m "Add the frozen embedding suite format and an original 48-passage suite"
git status --short
```

Expected: PASS. The last command prints nothing: the working tree is clean.

### Task 4: Case settings and the plugin hooks

**Files:**
- Modify: `tests/test_embedding_models.py`
- Create: `src/llm_eval/experiments/embedding_models/settings.py`
- Create: `experiments/embedding-models/cases/fixture.json`
- Modify: `src/llm_eval/experiments/embedding_models/__init__.py`

**Interfaces:**
- Consumes (all exist): `llm_eval.adapters.endpoint_parts(url)`, which accepts only a literal loopback `http://` address, and `MAX_RESPONSE_BYTES` (16 MiB); `llm_eval.common.finite_number(value, name, minimum, maximum)`; `llm_eval.core.contracts.fields`, `identifier`, `integer(value, name, low, high)` and `no_credentials(value)`. From Tasks 1 and 3: `FIXTURE_DIMENSIONS`, `MAX_TEXT_CHARS` and `load_suite`.
- Produces, in `settings.py`:
  - `validate_settings(case) -> None`: raises `ValueError` for an invalid case. It needs no server.
  - `embedding_settings(case) -> dict` with the keys `dimensions`, `output_dimensions`, `query_prefix`, `document_prefix`, `batch_size` and `max_input_chars`, every default filled in.
  - `placeholder(value) -> bool` and `PINS`, the six provenance fields that must be resolved before a real run.
- Produces, in the package: `MANIFEST`, `GENERIC_RANKING = False`, `validate(case, root, mode='retrieval')`, `input_files(case, root, mode)`, `setup_platforms(case, mode)` and `host_requirements(parameters, mode)`, as [docs/NEW_EXPERIMENT.md](../../NEW_EXPERIMENT.md) defines these hooks.

**Why it is built this way.** A plan must validate without a server, so that the example cases can be inspected: `REPLACE_WITH_...` placeholders pass here and are refused when a job starts (Task 6). A measured case must state `dimensions`, `query_prefix` and `document_prefix`, because a wrong or missing prefix lowers the score without an error. `request_options` may not set a field the benchmark controls, so no case can switch truncation on or change the context length behind the record.

- [ ] **Step 1: Write the failing tests**

**Insert into** `tests/test_embedding_models.py` **above the line** `if __name__ == '__main__':`**:**

```python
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
```

- [ ] **Step 2: Run the tests and see them fail**

Run:

```bash
python -m unittest tests.test_embedding_models
```

Expected: FAIL. The two new tests end with an error. The output contains: `cannot import name 'host_requirements'`; `cannot import name 'validate'`; `FAILED (errors=2)`.

- [ ] **Step 3: Write the code**

**Create** `src/llm_eval/experiments/embedding_models/settings.py`:

```python
"""Case settings of an embedding retrieval job. Plans validate offline; unresolved pins are refused at run time."""
from __future__ import annotations

import json
from pathlib import Path
import re

from llm_eval.adapters import MAX_RESPONSE_BYTES, endpoint_parts
from llm_eval.common import finite_number
from llm_eval.core.contracts import fields, identifier, integer, no_credentials
from .vectors import FIXTURE_DIMENSIONS
from .workload import MAX_TEXT_CHARS

CASE_FIELDS = {'identity', 'suite', 'config', 'embedding', 'repeats', 'warmups', 'synthetic', 'require_gpu', 'published'}
CONFIG_REQUIRED = {'platform', 'protocol', 'endpoint', 'model_id', 'served_model', 'model_revision', 'model_sha256',
                   'backend_version', 'quantization', 'context_tokens', 'timeout_s', 'placement_notes'}
CONFIG_FIELDS = CONFIG_REQUIRED | {'backend_pid', 'api_key_env', 'request_options', 'hardware_profile', 'os_id',
                                  'hardware_attestation', 'ram_budget_gib', 'gpu_budget_gib'}
EMBEDDING_FIELDS = {'dimensions', 'output_dimensions', 'query_prefix', 'document_prefix', 'batch_size', 'max_input_chars'}
# Request fields the benchmark sets itself; request_options may not replace them.
CONTROLLED = {'model', 'input', 'encoding_format', 'truncate', 'dimensions', 'prompt', 'stream'}
OLLAMA_CONTROLLED = {'num_ctx', 'num_batch'}      # both follow config.context_tokens
PINS = ('model_revision', 'model_sha256', 'backend_version', 'quantization', 'placement_notes', 'served_model')
PROTOCOLS = ('ollama', 'openai')
REPLY_BYTES_PER_VALUE = 26        # a JSON float with sign, 17 digits, exponent and separator


def placeholder(value):
    return (isinstance(value, str) and
            (value.upper().startswith(('REPLACE', 'TODO', 'YOUR_')) or
             value.lower() in {'latest', 'main', 'unknown', 'unavailable', 'unpinned'}))


def embedding_settings(case):
    """The embedding settings of a validated case with every default filled in."""
    given = case.get('embedding', {})
    return {'dimensions': given.get('dimensions', FIXTURE_DIMENSIONS), 'output_dimensions': given.get('output_dimensions'),
            'query_prefix': given.get('query_prefix', ''), 'document_prefix': given.get('document_prefix', ''),
            'batch_size': given.get('batch_size', 16), 'max_input_chars': given.get('max_input_chars')}


def validate_settings(case):
    fields(case, CASE_FIELDS, {'identity', 'suite'})
    fields(case['identity'], {'harness', 'model'}, {'harness', 'model'})
    for value in case['identity'].values():
        identifier(value)
    if not isinstance(case['suite'], str) or not Path(case['suite']).is_file():
        raise ValueError('suite must name an existing file')
    for name in ('synthetic', 'require_gpu'):
        if type(case.get(name, False)) is not bool:
            raise ValueError(name + ' must be a boolean')
    synthetic = case.get('synthetic', False)
    integer(case.get('repeats', 3), 'repeats', 1, 100)
    integer(case.get('warmups', 1), 'warmups', 0, 10)
    embedding = fields(case.get('embedding', {}), EMBEDDING_FIELDS,
                       () if synthetic else {'dimensions', 'query_prefix', 'document_prefix'})
    settings = embedding_settings(case)
    integer(settings['dimensions'], 'embedding.dimensions', 1, 8192)
    if 'output_dimensions' in embedding:
        integer(embedding['output_dimensions'], 'embedding.output_dimensions', 1, settings['dimensions'])
    integer(settings['batch_size'], 'embedding.batch_size', 1, 256)
    if settings['batch_size'] * settings['dimensions'] * REPLY_BYTES_PER_VALUE > MAX_RESPONSE_BYTES:
        raise ValueError('embedding.batch_size times embedding.dimensions can exceed the 16 MiB reply limit; lower batch_size')
    for key in ('query_prefix', 'document_prefix'):
        if not isinstance(settings[key], str) or len(settings[key]) > 2000:
            raise ValueError('embedding.' + key + ' must be a string of at most 2000 characters')
    if 'max_input_chars' in embedding:
        integer(embedding['max_input_chars'], 'embedding.max_input_chars', 1, MAX_TEXT_CHARS)
    if 'published' in case:
        published = fields(case['published'], {'ndcg_at_10', 'citation'}, {'ndcg_at_10', 'citation'})
        finite_number(published['ndcg_at_10'], 'published.ndcg_at_10', 0, 1)
        if not isinstance(published['citation'], str) or not 0 < len(published['citation'].strip()) <= 500:
            raise ValueError('published.citation must say where the score comes from')
    config = case.get('config')
    if config is None:
        if not synthetic:
            raise ValueError('config is required for local model evaluation')
        return
    fields(config, CONFIG_FIELDS, CONFIG_REQUIRED)
    no_credentials(config)
    for key in CONFIG_REQUIRED - {'context_tokens', 'timeout_s'}:
        if not isinstance(config[key], str) or not config[key].strip():
            raise ValueError('config.' + key + ' must be a nonempty string')
    if config['protocol'] not in PROTOCOLS:
        raise ValueError('protocol must be ollama or openai')
    endpoint_parts(config['endpoint'])
    identifier(config['model_id'])
    label = case['identity']['model']
    if not synthetic:
        if case['identity']['harness'] != config['platform']:
            raise ValueError('identity.harness must match config.platform')
        if label != config['model_id'] and not label.startswith(config['model_id'] + '-'):
            raise ValueError('identity.model must match config.model_id, optionally with a suffix')
    integer(config['context_tokens'], 'context_tokens', 128, 2 ** 24)
    finite_number(config['timeout_s'], 'timeout_s', 1, 86400)
    if not placeholder(config['model_sha256']) and not re.fullmatch('[0-9a-fA-F]{64}', config['model_sha256']):
        raise ValueError('model_sha256 must be a SHA256 or an explicit REPLACE placeholder')
    if 'backend_pid' in config:
        integer(config['backend_pid'], 'backend_pid', 1, 2 ** 32)
    if 'api_key_env' in config and (not isinstance(config['api_key_env'], str) or
                                  not re.fullmatch('[A-Za-z_][A-Za-z0-9_]*', config['api_key_env'])):
        raise ValueError('api_key_env must name an environment variable')
    for key in ('ram_budget_gib', 'gpu_budget_gib'):
        if key in config:
            finite_number(config[key], key, 0)
    extra = config.get('request_options', {})
    if not isinstance(extra, dict) or CONTROLLED.intersection(extra):
        raise ValueError('request_options cannot override benchmark-controlled fields')
    if 'options' in extra and (config['protocol'] != 'ollama' or not isinstance(extra['options'], dict) or
                               OLLAMA_CONTROLLED.intersection(extra['options'])):
        raise ValueError('request_options.options is for the ollama protocol and cannot set num_ctx or num_batch')
    try:
        json.dumps(extra, allow_nan=False)
    except (TypeError, ValueError) as exc:
        raise ValueError('request_options must contain finite JSON values') from exc
```

**Create** `experiments/embedding-models/cases/fixture.json`:

```json
{
  "id": "original-retrieval",
  "parameters": {
    "suite": "../workloads/original-v1.json",
    "repeats": 2,
    "warmups": 1,
    "synthetic": true,
    "identity": {
      "harness": "fixture",
      "model": "hashed-words-v1"
    }
  }
}
```

The package gets its hooks. `execute` and `report_supplement` are added in Tasks 6 and 7.

**Replace the whole of** `src/llm_eval/experiments/embedding_models/__init__.py` **with:**

```python
"""Retrieval quality and speed of local embedding models behind Ollama or OpenAI-compatible servers."""
from .settings import validate_settings
from .workload import load_suite

MANIFEST = {'id': 'embedding-models', 'version': 1, 'modes': ['retrieval'],
            'description': 'Embedding retrieval: nDCG@10, recall and MRR on frozen passages, indexing throughput and query latency'}
GENERIC_RANKING = False


def validate(case, root, mode='retrieval'):
    if mode not in MANIFEST['modes']:
        raise ValueError('Unsupported embedding mode')
    validate_settings(case)
    load_suite(case['suite'])
    return None


def input_files(case, root, mode):
    return load_suite(case['suite'])['files']


def setup_platforms(case, mode):
    return [] if case.get('synthetic') else [case['config']['platform']]


def host_requirements(parameters, mode):
    return {'gpu': parameters.get('require_gpu', True)}
```

- [ ] **Step 4: Run the tests and see them pass**

Run:

```bash
python -m unittest tests.test_embedding_models
```

Expected: PASS. The output contains: `Ran 12 tests`; `OK`.

- [ ] **Step 5: Commit**

Run:

```bash
git add experiments/embedding-models/cases/fixture.json src/llm_eval/experiments/embedding_models tests/test_embedding_models.py
git commit -m "Validate embedding case settings offline"
git status --short
```

Expected: PASS. The last command prints nothing: the working tree is clean.

### Task 5: The request client for both protocols

**Files:**
- Modify: `tests/test_embedding_models.py`
- Create: `src/llm_eval/experiments/embedding_models/client.py`

**Interfaces:**
- Consumes: `llm_eval.adapters.request_events(url, payload, 'json', timeout_s, api_key_env)` (exists): a generator whose first value is the parsed JSON reply. It raises `RuntimeError` for an HTTP error status and never copies the body of the reply into the message. From Task 1: `unit` and `hash_vector`.
- Produces, in `client.py`:
  - `request_payload(config, texts) -> dict`: the request body of either protocol.
  - `parse_reply(protocol, reply, expected) -> (vectors, prompt_tokens, load_seconds, total_seconds, model_name)`.
  - `embed(config, texts, settings) -> dict` with the keys `vectors` (unit vectors in input order), `norms` (lengths as returned), `prompt_tokens`, `elapsed_s`, `backend_load_s`, `backend_total_s` and `reported_model`.
  - `fixture_embed(texts, settings) -> dict`: the same keys from the hashed stand-in, with `None` for every measurement.

**Why it is built this way.** The tests start a real HTTP server on a free loopback port (`serving`), so the request bytes, both reply formats and malformed replies are exercised without a model. Every request sends `truncate: false`. An Ollama request also sets `num_ctx` and `num_batch` to `config.context_tokens`: an encoder embeds an input in one physical batch, so the smaller of the two would otherwise be the real input limit. A token count of 0 is recorded as unavailable, because a non-empty input has at least one token (LM Studio reports 0). OpenAI-format items are put in the order of their `index`, and a reply with a repeated or missing index is refused.

- [ ] **Step 1: Write the failing tests**

**Insert into** `tests/test_embedding_models.py` **above the line** `if __name__ == '__main__':`**:**

```python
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
```

- [ ] **Step 2: Run the tests and see them fail**

Run:

```bash
python -m unittest tests.test_embedding_models
```

Expected: FAIL. The two new tests end with an error. The output contains: `No module named 'llm_eval.experiments.embedding_models.client'`; `FAILED (errors=2)`.

- [ ] **Step 3: Write the code**

**Create** `src/llm_eval/experiments/embedding_models/client.py`:

```python
"""One embedding request to a loopback server. A reply is checked completely before any vector is used."""
import time

from llm_eval import adapters
from .vectors import hash_vector, unit


def request_payload(config, texts):
    """The request body. Gold judgments never reach this function: it sees prefixed input text only."""
    extra = dict(config.get('request_options', {}))
    if config['protocol'] == 'ollama':
        # An encoder embeds an input in one physical batch, so the batch is raised with the context:
        # the smaller of the two would otherwise be the real input limit.
        options = {**extra.pop('options', {}), 'num_ctx': config['context_tokens'], 'num_batch': config['context_tokens']}
        return {'model': config['served_model'], 'input': texts, 'truncate': False, 'options': options, **extra}
    return {'model': config['served_model'], 'input': texts, 'encoding_format': 'float', 'truncate': False, **extra}


def _count(value):
    # A nonempty input has at least one token: a server that reports 0 does not count tokens.
    return value if isinstance(value, int) and not isinstance(value, bool) and value > 0 else None


def _seconds(nanoseconds):
    ok = isinstance(nanoseconds, (int, float)) and not isinstance(nanoseconds, bool) and nanoseconds >= 0
    return nanoseconds / 1e9 if ok else None


def parse_reply(protocol, reply, expected):
    """(vectors as returned in input order, prompt tokens, backend load seconds, backend total seconds,
    the model name the server reports)."""
    if not isinstance(reply, dict) or reply.get('error'):
        raise RuntimeError('Backend reported an error (body omitted)')
    if protocol == 'ollama':
        vectors = reply.get('embeddings')
        tokens = _count(reply.get('prompt_eval_count'))
        load, total = _seconds(reply.get('load_duration')), _seconds(reply.get('total_duration'))
    else:
        items = reply.get('data')
        if not isinstance(items, list) or any(not isinstance(item, dict) for item in items):
            raise ValueError('Embedding reply has no data list')
        indexes = [item.get('index') for item in items]
        if any(type(i) is not int for i in indexes) or sorted(indexes) != list(range(len(items))):
            raise ValueError('Embedding reply indexes are not 0 to n-1')
        vectors = [item.get('embedding') for item in sorted(items, key=lambda item: item['index'])]
        usage = reply.get('usage')
        tokens, load, total = _count(usage.get('prompt_tokens')) if isinstance(usage, dict) else None, None, None
    if not isinstance(vectors, list) or len(vectors) != expected:
        raise ValueError('Embedding reply does not hold one vector per input')
    name = reply.get('model')
    return vectors, tokens, load, total, name[:200] if isinstance(name, str) and name else None


def _checked(raw, settings):
    vectors, norms = [], []
    for values in raw:
        if not isinstance(values, list) or len(values) != settings['dimensions']:
            raise ValueError('Returned vector length differs from embedding.dimensions')
        vector, norm = unit(values, settings['output_dimensions'])
        vectors.append(vector)
        norms.append(norm)
    return vectors, norms


def embed(config, texts, settings):
    """Embed `texts` in one request. Wall time runs from sending the request to the parsed reply."""
    events = adapters.request_events(config['endpoint'], request_payload(config, texts), 'json',
                                     config['timeout_s'], config.get('api_key_env'))
    start = time.perf_counter()
    try:
        reply = next(events)
    finally:
        events.close()
    elapsed = time.perf_counter() - start
    raw, tokens, load, total, name = parse_reply(config['protocol'], reply, len(texts))
    vectors, norms = _checked(raw, settings)
    return {'vectors': vectors, 'norms': norms, 'prompt_tokens': tokens, 'elapsed_s': elapsed,
            'backend_load_s': load, 'backend_total_s': total, 'reported_model': name}


def fixture_embed(texts, settings):
    """The in-process fixture embedder: no request, no timing, no token count."""
    vectors, norms = _checked([hash_vector(text, settings['dimensions']) for text in texts], settings)
    return {'vectors': vectors, 'norms': norms, 'prompt_tokens': None, 'elapsed_s': None,
            'backend_load_s': None, 'backend_total_s': None, 'reported_model': None}
```

- [ ] **Step 4: Run the tests and see them pass**

Run:

```bash
python -m unittest tests.test_embedding_models
```

Expected: PASS. The output contains: `Ran 14 tests`; `OK`.

- [ ] **Step 5: Commit**

Run:

```bash
git add src/llm_eval/experiments/embedding_models/client.py tests/test_embedding_models.py
git commit -m "Add the embedding request client for Ollama and OpenAI-compatible servers"
git status --short
```

Expected: PASS. The last command prints nothing: the working tree is clean.

### Task 6: The job runner and its checks

**Files:**
- Modify: `tests/test_embedding_models.py`
- Create: `src/llm_eval/experiments/embedding_models/runtime.py`
- Modify: `src/llm_eval/experiments/embedding_models/__init__.py`
- Modify: `src/llm_eval/experiments/__init__.py`
- Create: `experiments/embedding-models/experiment.json`
- Create: `campaigns/embedding-models-smoke.json`

**Interfaces:**
- Consumes: everything from Tasks 1 to 5; `llm_eval.common.digest` and `write_json`; `llm_eval.telemetry.Sampler(backend_pid)` (a context manager with `samples` and `summary()`) and `host_snapshot()` (both exist). The planner gives `execute` a job with the keys `experiment_id`, `mode` and `parameters` (the case).
- Produces, in `runtime.py`:
  - `execute(job, output, root) -> {'status': 'succeeded' | 'failed', 'requests': int, 'failed_requests': int, 'synthetic': bool}`. It writes `metadata.json`, `requests.jsonl` and `telemetry.json` into `output`.
  - The exceptions `FirstRequestFailed`, `InputsTruncated` and `WrongModel` (raised before anything is written) and `IndexUnavailable` (recorded on every query of a pass whose passages were not all embedded). `execute` prints the type and the message of an exception it raises to standard error before it raises it again. A failed batch or query does not stop the job; it prints one line, `Pass N of M, passages K to L of P: TYPE: MESSAGE`, where K, L and P are positions in the suite counted from 1, or `Pass N of M, query id ID: TYPE: MESSAGE`. N counts the warmup passes first.
  - `BENCHMARK = 'embedding-retrieval-v1'`, `TOP = 10` and `TIMING_SCOPE`.
- Produces: the registry entry, `experiment.json` with the `fixture` case, and the fixture campaign.

**Why it is built this way.** A pass embeds every passage in batches and then every query alone, so a query time is the time of one query. Before the first pass, three requests check the server: the longest input alone, then with text of another passage added after it, then with that text added before it. A failed first request is `FirstRequestFailed`; a vector that does not change is `InputsTruncated`; a reply that names another model is `WrongModel`. All three were measured as necessary on the pinned servers (see the spec). The message of `FirstRequestFailed` names the length of the input, the exception type and the adapter's own text, never the body of the reply, and says what to check. A campaign records only the type of an exception, and a failed request records only its type in the evidence, so the job also prints the type and the message to standard error, which the campaign keeps in the job's `worker.log`. A query that fails only because its pass has no index prints nothing: the line of the failed batch explains it. The gold judgments are read by the scoring code and never reach `embed`: one test checks every text that was sent.

- [ ] **Step 1: Write the failing tests**

**Insert into** `tests/test_embedding_models.py` **above the line** `if __name__ == '__main__':`**:**

```python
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
```

- [ ] **Step 2: Run the tests and see them fail**

Run:

```bash
python -m unittest tests.test_embedding_models
```

Expected: FAIL. The ten new tests end with an error. The output contains: `cannot import name 'execute'`; `FAILED (errors=10)`.

- [ ] **Step 3: Write the code**

**Create** `src/llm_eval/experiments/embedding_models/runtime.py`:

```python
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
```

**In** `src/llm_eval/experiments/embedding_models/__init__.py`**, replace this text (it occurs once):**

```python
from .settings import validate_settings
```

**with:**

```python
from .runtime import execute
from .settings import validate_settings
```

**In** `src/llm_eval/experiments/__init__.py`**, replace this text (it occurs once):**

```python
    'transcription': 'llm_eval.experiments.transcription',
```

**with:**

```python
    'transcription': 'llm_eval.experiments.transcription',
    'embedding-models': 'llm_eval.experiments.embedding_models',
```

The example cases are added to this file in Task 9.

**Create** `experiments/embedding-models/experiment.json`:

```json
{
  "id": "embedding-models",
  "version": 1,
  "modes": [
    "retrieval"
  ],
  "cases": {
    "fixture": "cases/fixture.json"
  }
}
```

**Create** `campaigns/embedding-models-smoke.json`:

```json
{
  "schema_version": 2,
  "id": "embedding-models-smoke",
  "inventory": "../configs/targets/local.example.json",
  "phases": [
    {
      "id": "embed",
      "experiments": [
        {
          "id": "embedding-models",
          "version": 1,
          "mode": "retrieval",
          "cases": [
            "fixture"
          ],
          "hardware_configs": [
            "raider-ubuntu"
          ]
        }
      ]
    }
  ],
  "reporting": {
    "on_experiment_end": true,
    "include_outputs": false,
    "publish": {
      "mode": "none"
    }
  }
}
```

- [ ] **Step 4: Run the tests and see them pass**

Run:

```bash
python -m unittest tests.test_embedding_models
```

Expected: PASS. The output contains: `Ran 24 tests`; `OK`.

- [ ] **Step 5: Plan the fixture campaign**

Run:

```bash
python -m llm_eval plan --campaign campaigns/embedding-models-smoke.json
```

Expected: PASS. The command prints the plan as JSON. The output contains: `"campaign_id": "embedding-models-smoke"`; `"experiment_run_id": "embed-embedding-models-1"`.

- [ ] **Step 6: Commit**

Run:

```bash
git add campaigns/embedding-models-smoke.json experiments/embedding-models/experiment.json src/llm_eval/experiments tests/test_embedding_models.py
git commit -m "Run embedding retrieval jobs with input and model checks"
git status --short
```

Expected: PASS. The last command prints nothing: the working tree is clean.

### Task 7: The report supplement and the results index

**Files:**
- Modify: `tests/test_embedding_models.py`
- Create: `src/llm_eval/experiments/embedding_models/reporting.py`
- Modify: `src/llm_eval/experiments/embedding_models/__init__.py`
- Modify: `src/llm_eval/orchestration/quickstart.py`
- Modify: `src/llm_eval/reporting/recommend.py`
- Modify: `src/llm_eval/reporting/task_scores.py`
- Modify: `.github/workflows/experiment-smoke.yml`

**Interfaces:**
- Consumes: from Task 2 `DEFINITIONS`, `aggregate`, `indexing_summary` and `number`; from Task 6 `BENCHMARK`. The report builder (exists) calls the hook with every record of the campaign: `{'job_id', 'attempt_id', 'latest_attempt': bool, 'record_type', 'source_file', 'data'}`. `record_type` is `request` for a line of `requests.jsonl`, `metadata` for `metadata.json` and also for `job.json`, `result.json` and `host.json`, `telemetry` for `telemetry.json`, or a kind that this experiment does not write. The hook keeps the request records and the `metadata.json` records of the latest attempt.
- Produces, in `reporting.py`: `report_supplement(records) -> (dict | None, str)`. The dictionary becomes `embedding-models-summary.json`: `{'schema_version': 1, 'benchmark', 'quality_repetition': 0, 'definitions', 'jobs'}`, where `jobs` holds one entry for all queries of a job (`category` is `None`) and one for each category. The string is Markdown with two tables for the report.
- Produces: the quickstart preset `embedding-models`, the results index entries (`recommend.EXPERIMENTS`, `task_scores.SUPPLEMENTS`, `task_scores.describe`) and the preset option of the fixture workflow.

**Why it is built this way.** The supplement uses only the latest attempt of a job. The entry for all queries also carries the indexing throughput, the vector checks, the cut counts, the three checks and, when the case states a published nDCG@10, the difference from it. The name of the model comes from the server, so the table code keeps it inside one cell. The results index reads the entry for all queries and prints one line for a job. The index shows wall time for this experiment, because an embedding request has no first text.

- [ ] **Step 1: Write the failing tests**

**Insert into** `tests/test_embedding_models.py` **above the line** `if __name__ == '__main__':`**:**

```python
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
```

- [ ] **Step 2: Run the tests and see them fail**

Run:

```bash
python -m unittest tests.test_embedding_models
```

Expected: FAIL. Two of the three new tests end with an error, and the test of the results index fails. The output contains: `cannot import name 'report_supplement'`; `FAILED (failures=1, errors=2)`.

- [ ] **Step 3: Write the code**

**Create** `src/llm_eval/experiments/embedding_models/reporting.py`:

```python
"""Embedding supplement over sanitized, latest-attempt measurements."""
from collections import defaultdict

from .metrics import DEFINITIONS, aggregate, indexing_summary, number
from .runtime import BENCHMARK


def report_supplement(records):
    requests, metadata = defaultdict(list), {}
    for record in records:
        if not record.get('latest_attempt'):
            continue
        data = record.get('data', {})
        if data.get('benchmark') != BENCHMARK:
            continue
        if record['record_type'] == 'request':
            requests[record['job_id']].append(data)
        elif record['record_type'] == 'metadata' and record.get('source_file') == 'metadata.json':
            metadata[record['job_id']] = data
    if not metadata:
        return None, ''
    jobs = []
    for job_id, info in sorted(metadata.items()):
        planned = info.get('planned_tasks', [])
        for category in [None, *sorted({task['category'] for task in planned})]:
            tasks = [task for task in planned if category is None or task['category'] == category]
            rows = [row for row in requests[job_id] if category is None or row.get('category') == category]
            entry = {'job_id': job_id, 'category': category, 'synthetic': info.get('synthetic', False),
                     **aggregate(rows, tasks, info['measurement']['repeats'])}
            if category is None:
                published = (info.get('published') or {}).get('ndcg_at_10')
                entry.update(indexing=indexing_summary(info.get('indexing', [])), vectors=info.get('vector_checks'),
                             inputs=info.get('inputs'), input_probe=info.get('input_probe'),
                             embedding=info.get('embedding'), suite=info.get('suite'), published=info.get('published'),
                             ndcg_at_10_minus_published=entry['ndcg_at_10'] - published
                             if number(published) and number(entry['ndcg_at_10']) else None)
            jobs.append(entry)
    value = {'schema_version': 1, 'benchmark': BENCHMARK, 'quality_repetition': 0, 'definitions': DEFINITIONS, 'jobs': jobs}

    def fmt(number_or_none, digits=4):
        return 'unavailable' if number_or_none is None else f'{number_or_none:.{digits}g}'

    def ms(seconds):
        return 'unavailable' if seconds is None else f'{seconds * 1000:.3g}'
    lines = ['## Embedding retrieval measurements', '',
             'Quality uses the first measured repetition of every planned query: a failed or absent query scores zero and '
             'is never replaced by a later success. nDCG@10 uses the relevance grade as gain and a log2(rank + 1) discount; '
             'recall counts judged-relevant passages in the top k over all judged-relevant passages of the query; MRR@10 is '
             'the reciprocal rank of the first relevant passage, zero beyond rank 10.', '',
             'Query latency uses every successful measured request; indexing throughput uses the batches of the measured '
             'passes that completed. A query is embedded alone; indexing embeds every passage in batches. Times are client '
             'wall time and exclude ranking and scoring. Warmups stay in the raw records only. '
             'Synthetic fixtures use a hashed bag-of-words stand-in and measure no model.', '',
             '| Job | Category | Queries scored / planned | nDCG@10 | Recall@1 / @5 / @10 | MRR@10 | Query p50 / p95 (ms) | Passages/s | Tokens/s |',
             '|---|---|---:|---:|---:|---:|---:|---:|---:|']
    for job in jobs:
        indexing = job.get('indexing') or {}
        latency = job['query_latency']
        lines.append('| ' + ' | '.join([
            job['job_id'], job['category'] or 'all categories', f"{job['scored_queries']} / {job['planned_queries']}",
            fmt(job['ndcg_at_10']), ' / '.join(fmt(job[key]) for key in ('recall_at_1', 'recall_at_5', 'recall_at_10')),
            fmt(job['mrr_at_10']), f"{ms(latency['p50_s'])} / {ms(latency['p95_s'])}",
            fmt(indexing.get('passages_per_s')) if job['category'] is None else '',
            fmt(indexing.get('tokens_per_s')) if job['category'] is None else '']) + ' |')
    lines += ['', 'Inputs as sent. A cut input lost its end to `embedding.max_input_chars` before the request. The probe '
              'adds text after and before the longest input: `changed` means the server read it, `refused` means it '
              'rejects longer input with an error. A server that returns the same vector fails the job before any '
              'measurement.', '',
              '| Job | Cap (characters) | Passages cut | Queries cut | Longest input sent (characters) | Text added after / before | First request (s) | Model the server reports |',
              '|---|---:|---:|---:|---:|---|---:|---|']
    for job in jobs:
        if job['category'] is None:
            inputs, probe = job.get('inputs') or {}, job.get('input_probe') or {}
            lines.append('| ' + ' | '.join([
                job['job_id'], str(inputs.get('max_input_chars') or 'none'), str(inputs.get('passages_cut', 'unavailable')),
                str(inputs.get('queries_cut', 'unavailable')), str(probe.get('input_chars', 'unavailable')),
                f"{probe.get('appended', 'unavailable')} / {probe.get('prepended', 'unavailable')}",
                # The server chooses this name: keep it inside one table cell.
                fmt(probe.get('first_request_s')),
                ' '.join(str(probe.get('reported_model') or 'unavailable').split()).replace('|', '\\|')]) + ' |')
    return value, '\n'.join(lines) + '\n'
```

**In** `src/llm_eval/experiments/embedding_models/__init__.py`**, replace this text (it occurs once):**

```python
from .runtime import execute
```

**with:**

```python
from .reporting import report_supplement
from .runtime import execute
```

**In** `src/llm_eval/orchestration/quickstart.py`**, replace this text (it occurs once):**

```python
    'transcription': 'campaigns/transcription-smoke.json',
```

**with:**

```python
    'transcription': 'campaigns/transcription-smoke.json',
    'embedding-models': 'campaigns/embedding-models-smoke.json',
```

**In** `src/llm_eval/reporting/recommend.py`**, replace this text (it occurs once):**

```python
if experiment == 'decision-models' else ('First text (median s)', 'visible_s')
```

**with:**

```python
if experiment in ('decision-models', 'embedding-models') else ('First text (median s)', 'visible_s')
```

**In** `src/llm_eval/reporting/recommend.py`**, replace this text (it occurs once):**

```python
    'transcription': ('Transcription', 'How accurately does it transcribe local audio?', 'Word-error rate (lower is better)'),
```

**with:**

```python
    'transcription': ('Transcription', 'How accurately does it transcribe local audio?', 'Word-error rate (lower is better)'),
    'embedding-models': ('Embedding models', 'Does the model retrieve the right passage, and how fast?', 'nDCG@10, recall and MRR on judged queries'),
```

**In** `src/llm_eval/reporting/task_scores.py`**, replace this text (it occurs once):**

```python
    'visual-analysis': None,
```

**with:**

```python
    'visual-analysis': None,
    'embedding-models': 'jobs',
```

**In** `src/llm_eval/reporting/task_scores.py`**, replace this text (it occurs once):**

```python
    return (f"exact task {percent(row.get('task_accuracy'))} on {count(row.get('unique_tasks'))} tasks, "
```

**with:**

```python
    if experiment == 'embedding-models':
        speed = (row.get('indexing') or {}).get('passages_per_s')
        rate = f'{speed:.3g} passages/s indexed' if number(speed) else 'indexing speed unavailable'
        return (f"nDCG@10 {percent(row.get('ndcg_at_10'))} on {count(row.get('planned_queries'))} queries, "
                f"recall@10 {percent(row.get('recall_at_10'))}, {rate}")
    return (f"exact task {percent(row.get('task_accuracy'))} on {count(row.get('unique_tasks'))} tasks, "
```

**In** `.github/workflows/experiment-smoke.yml`**, replace this text (it occurs once):**

```yaml
          - transcription
```

**with:**

```yaml
          - transcription
          - embedding-models
```

- [ ] **Step 4: Run the tests and see them pass**

Run:

```bash
python -m unittest tests.test_embedding_models
```

Expected: PASS. The output contains: `Ran 27 tests`; `OK`.

- [ ] **Step 5: Commit**

Run:

```bash
git add .github/workflows/experiment-smoke.yml src/llm_eval tests/test_embedding_models.py
git commit -m "Report embedding retrieval scores and index them"
git status --short
```

Expected: PASS. The last command prints nothing: the working tree is clean.

### Task 8: The dataset helper

**Files:**
- Modify: `tests/test_embedding_models.py`
- Create: `src/llm_eval/experiments/embedding_models/prepare.py`

**Interfaces:**
- Consumes: `llm_eval.common.sha256_file` and `llm_eval.core.contracts.identifier` (both exist); from Task 3 `load_suite`.
- Produces, in `prepare.py`:
  - `convert(source, split, suite_id, license_text, origin, output, ignore_identical_ids=False) -> {'suite': Path, 'passages': int, 'queries': int, 'unjudged_queries': int}`. It writes `suite.json`, `corpus.jsonl` and `queries.jsonl` into the new directory `output`.
  - `main(argv=None)`: the command line, run as `python -m llm_eval.experiments.embedding_models.prepare`.

**Why it is built this way.** Public retrieval sets stay outside the repository, because their licences differ. The helper downloads nothing: the operator supplies a directory in BEIR's layout and states the licence and the origin. It reads the judgments from `qrels/SPLIT.tsv` (BEIR) or `qrels/SPLIT.jsonl` (the `mteb` datasets on Hugging Face, whose scores are numbers such as `1.0`). It refuses an existing output directory, and a dataset it refuses leaves no output directory. It writes `suite.json` as bytes with LF line endings, so that a suite frozen on Windows has the same SHA-256 as one frozen on Linux.

- [ ] **Step 1: Write the failing tests**

**Insert into** `tests/test_embedding_models.py` **above the line** `if __name__ == '__main__':`**:**

```python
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
```

- [ ] **Step 2: Run the tests and see them fail**

Run:

```bash
python -m unittest tests.test_embedding_models
```

Expected: FAIL. The two new tests end with an error. The output contains: `No module named 'llm_eval.experiments.embedding_models.prepare'`; `FAILED (errors=2)`.

- [ ] **Step 3: Write the code**

**Create** `src/llm_eval/experiments/embedding_models/prepare.py`:

```python
"""Freeze a BEIR-format retrieval dataset, supplied by the operator, into a local embedding suite.

The dataset stays outside the repository. This helper downloads nothing and grants no rights: the operator
states the licence and the origin as the publisher gives them and decides whether the data may be used.
"""
import argparse
import csv
import json
from pathlib import Path
import shutil

from llm_eval.common import sha256_file
from llm_eval.core.contracts import identifier
from .workload import load_suite


def _rows(path):
    with Path(path).open(encoding='utf-8', newline='') as handle:
        return [json.loads(line) for line in handle if line.strip()]


def _judgments(source, split):
    """Rows with query-id, corpus-id and score from qrels/SPLIT.tsv (BEIR) or qrels/SPLIT.jsonl (Hugging Face)."""
    table, lines = source / 'qrels' / (split + '.tsv'), source / 'qrels' / (split + '.jsonl')
    if table.is_file():
        with table.open(encoding='utf-8', newline='') as handle:
            return list(csv.DictReader(handle, delimiter='\t'))
    if lines.is_file():
        return _rows(lines)
    raise ValueError(f'The dataset has no qrels/{split}.tsv or qrels/{split}.jsonl')


def _grade(value):
    grade = float(value)      # "1" in a table, 1 or 1.0 in JSON lines
    if not grade.is_integer():
        raise ValueError('Relevance scores must be whole numbers')
    return int(grade)


def convert(source, split, suite_id, license_text, origin, output, ignore_identical_ids=False):
    """Write suite.json, corpus.jsonl and queries.jsonl into the new directory `output` and return what was kept:
    {'suite': path, 'passages', 'queries', 'unjudged_queries'}. Every passage is kept. A query is kept when the split
    judges at least one passage relevant (grade above 0); the others are counted as unjudged and left out."""
    source, output = Path(source), Path(output)
    identifier(suite_id)
    judged = {}
    for row in _judgments(source, split):
        grade = _grade(row['score'])
        if grade > 0:
            judged.setdefault(str(row['query-id']), {})[str(row['corpus-id'])] = grade
    corpus = [{'id': str(doc['_id']), **({'title': doc['title']} if doc.get('title') else {}), 'text': doc['text']}
              for doc in _rows(source / 'corpus.jsonl')]
    asked = _rows(source / 'queries.jsonl')
    queries = [{'id': str(query['_id']), 'category': suite_id, 'text': query['text'], 'relevant': judged[str(query['_id'])]}
               for query in asked if str(query['_id']) in judged]
    output.mkdir(parents=True, exist_ok=False)
    try:
        for name, rows in (('corpus.jsonl', corpus), ('queries.jsonl', queries)):
            (output / name).write_bytes(''.join(json.dumps(row, ensure_ascii=False) + '\n' for row in rows).encode('utf-8'))
        suite = {'schema_version': 1, 'id': suite_id, 'origin': origin, 'license': license_text,
                 **({'ignore_identical_ids': True} if ignore_identical_ids else {}),
                 'corpus': {'file': 'corpus.jsonl', 'sha256': sha256_file(output / 'corpus.jsonl')},
                 'queries': {'file': 'queries.jsonl', 'sha256': sha256_file(output / 'queries.jsonl')}}
        # Written as bytes, so that the file, and with it the suite's SHA-256, is the same on Windows and Linux.
        (output / 'suite.json').write_bytes((json.dumps(suite, indent=2, ensure_ascii=False) + '\n').encode('utf-8'))
        load_suite(output / 'suite.json')
    except Exception:
        shutil.rmtree(output)      # this call created the directory: a refused dataset leaves no output directory
        raise
    return {'suite': output / 'suite.json', 'passages': len(corpus), 'queries': len(queries),
            'unjudged_queries': len(asked) - len(queries)}


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--beir', type=Path, required=True, help='Directory holding corpus.jsonl, queries.jsonl and qrels/SPLIT.tsv or qrels/SPLIT.jsonl')
    parser.add_argument('--split', default='test', help='Name of the qrels file without its extension (default: test)')
    parser.add_argument('--id', required=True, help='Suite id, for example scifact-test')
    parser.add_argument('--license', required=True, help='Licence of the dataset, as its publisher states it')
    parser.add_argument('--origin', required=True, help='Publisher, version or address of the dataset and the date it was fetched')
    parser.add_argument('--output', type=Path, required=True, help='A new directory; an existing one is refused')
    parser.add_argument('--ignore-identical-ids', action='store_true',
                        help='Never rank the passage whose id equals the query id (BEIR default; MTEB for ArguAna and FiQA2018)')
    args = parser.parse_args(argv)
    kept = convert(args.beir, args.split, args.id, args.license, args.origin, args.output, args.ignore_identical_ids)
    print(f"{kept['suite']}: {kept['passages']} passages, {kept['queries']} queries, "
          f"{kept['unjudged_queries']} queries without a relevant passage left out")


if __name__ == '__main__':
    main()
```

- [ ] **Step 4: Run the tests and see them pass**

Run:

```bash
python -m unittest tests.test_embedding_models
```

Expected: PASS. The output contains: `Ran 29 tests`; `OK`.

- [ ] **Step 5: Commit**

Run:

```bash
git add src/llm_eval/experiments/embedding_models/prepare.py tests/test_embedding_models.py
git commit -m "Add a helper that freezes a BEIR-layout dataset into an embedding suite"
git status --short
```

Expected: PASS. The last command prints nothing: the working tree is clean.

### Task 9: Example cases, OS campaigns and model origins

**Files:**
- Modify: `tests/test_embedding_models.py`
- Create: `experiments/embedding-models/cases/ollama-embeddinggemma-2.example.json`
- Create: `experiments/embedding-models/cases/ollama-nomic-embed-text.example.json`
- Create: `experiments/embedding-models/cases/lmstudio-nomic-embed-text.example.json`
- Create: `experiments/embedding-models/cases/koboldcpp-nomic-embed-text.example.json`
- Create: `experiments/embedding-models/cases/ollama-granite-embedding-r2.example.json`
- Create: `experiments/embedding-models/cases/ollama-lfm25-embedding.example.json`
- Create: `experiments/embedding-models/cases/ollama-llama-nemotron-embed.example.json`
- Modify: `experiments/embedding-models/experiment.json`
- Create: `configs/examples/embedding-models/raider-windows/campaign.json`
- Create: `configs/examples/embedding-models/raider-windows/inventory.json`
- Create: `configs/examples/embedding-models/raider-wsl/campaign.json`
- Create: `configs/examples/embedding-models/raider-wsl/inventory.json`
- Create: `configs/examples/embedding-models/raider-ubuntu/campaign.json`
- Create: `configs/examples/embedding-models/raider-ubuntu/inventory.json`
- Modify: `catalog/model-origins.json`

**Interfaces:**
- Consumes: the planner `llm_eval.orchestration.planner.compile_campaign(path, root)` and `llm_eval.reporting.index.origins(root)` (both exist); `execute` from Task 6.
- Produces: seven example cases for five models, one example campaign and inventory for each of the three OS targets, and the origin of each model in `catalog/model-origins.json`.

**Why it is built this way.** The repository measures at least five models in an experiment, so the examples name five. nomic-embed-text v1.5 has a case on each of the three servers, so that one model file can be compared across them. Every provenance field is a `REPLACE_WITH_...` placeholder: the examples plan as shipped, and a real run refuses them before it sends a request. The prefixes and dimensions follow each model's card as read on 2026-12-04, and so do the context lengths, except two: nomic-embed-text v1.5 uses 2,048, the length its GGUF file records (the card gives 8,192), and Granite Embedding 311M multilingual R2 uses 8,192 (the card gives 32,768). A model without an origin entry shows as "not recorded" in the results index, so each new model gets one; all five are US models by the rule in that file.

- [ ] **Step 1: Write the failing tests**

**Insert into** `tests/test_embedding_models.py` **above the line** `if __name__ == '__main__':`**:**

```python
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
```

- [ ] **Step 2: Run the tests and see them fail**

Run:

```bash
python -m unittest tests.test_embedding_models
```

Expected: FAIL. The two new tests end with an error, the first once for each of its three OS targets, because the example files do not exist yet. The output contains: `FileNotFoundError`; `FAILED (errors=4)`.

- [ ] **Step 3: Write the code**

**Create** `experiments/embedding-models/cases/ollama-embeddinggemma-2.example.json`:

```json
{
  "id": "ollama-embeddinggemma-2",
  "parameters": {
    "identity": {
      "harness": "ollama",
      "model": "embeddinggemma-2"
    },
    "suite": "../workloads/original-v1.json",
    "config": {
      "platform": "ollama",
      "protocol": "ollama",
      "endpoint": "http://127.0.0.1:11434/api/embed",
      "model_id": "embeddinggemma-2",
      "served_model": "REPLACE_WITH_THE_MODEL_NAME_THE_SERVER_REPORTS",
      "model_revision": "REPLACE_WITH_IMMUTABLE_REVISION",
      "model_sha256": "REPLACE_WITH_SHA256_OF_LOADED_MODEL_ARTIFACT",
      "backend_version": "REPLACE_WITH_EXACT_BACKEND_VERSION",
      "quantization": "REPLACE_WITH_LOADED_PRECISION",
      "context_tokens": 8192,
      "timeout_s": 120,
      "placement_notes": "REPLACE_WITH_OBSERVED_CPU_GPU_PLACEMENT",
      "hardware_profile": "msi-raider-18-hx-ai",
      "os_id": "ubuntu-26.04-native",
      "hardware_attestation": "REPLACE_WITH_BIOS_POWER_MUX_SSD_AND_DRIVER_OBSERVATIONS"
    },
    "embedding": {
      "dimensions": 768,
      "query_prefix": "task: search result | query: ",
      "document_prefix": "title: none | text: ",
      "batch_size": 16
    },
    "synthetic": false,
    "warmups": 1,
    "repeats": 3
  }
}
```

**Create** `experiments/embedding-models/cases/ollama-nomic-embed-text.example.json`:

```json
{
  "id": "ollama-nomic-embed-text",
  "parameters": {
    "identity": {
      "harness": "ollama",
      "model": "nomic-embed-text-v1.5"
    },
    "suite": "../workloads/original-v1.json",
    "config": {
      "platform": "ollama",
      "protocol": "ollama",
      "endpoint": "http://127.0.0.1:11434/api/embed",
      "model_id": "nomic-embed-text-v1.5",
      "served_model": "REPLACE_WITH_THE_MODEL_NAME_THE_SERVER_REPORTS",
      "model_revision": "REPLACE_WITH_IMMUTABLE_REVISION",
      "model_sha256": "REPLACE_WITH_SHA256_OF_LOADED_MODEL_ARTIFACT",
      "backend_version": "REPLACE_WITH_EXACT_BACKEND_VERSION",
      "quantization": "REPLACE_WITH_LOADED_PRECISION",
      "context_tokens": 2048,
      "timeout_s": 120,
      "placement_notes": "REPLACE_WITH_OBSERVED_CPU_GPU_PLACEMENT",
      "hardware_profile": "msi-raider-18-hx-ai",
      "os_id": "ubuntu-26.04-native",
      "hardware_attestation": "REPLACE_WITH_BIOS_POWER_MUX_SSD_AND_DRIVER_OBSERVATIONS"
    },
    "embedding": {
      "dimensions": 768,
      "query_prefix": "search_query: ",
      "document_prefix": "search_document: ",
      "batch_size": 16
    },
    "synthetic": false,
    "warmups": 1,
    "repeats": 3
  }
}
```

**Create** `experiments/embedding-models/cases/lmstudio-nomic-embed-text.example.json`:

```json
{
  "id": "lmstudio-nomic-embed-text",
  "parameters": {
    "identity": {
      "harness": "lmstudio",
      "model": "nomic-embed-text-v1.5"
    },
    "suite": "../workloads/original-v1.json",
    "config": {
      "platform": "lmstudio",
      "protocol": "openai",
      "endpoint": "http://127.0.0.1:1234/v1/embeddings",
      "model_id": "nomic-embed-text-v1.5",
      "served_model": "REPLACE_WITH_THE_MODEL_NAME_THE_SERVER_REPORTS",
      "model_revision": "REPLACE_WITH_IMMUTABLE_REVISION",
      "model_sha256": "REPLACE_WITH_SHA256_OF_LOADED_MODEL_ARTIFACT",
      "backend_version": "REPLACE_WITH_EXACT_BACKEND_VERSION",
      "quantization": "REPLACE_WITH_LOADED_PRECISION",
      "context_tokens": 2048,
      "timeout_s": 120,
      "placement_notes": "REPLACE_WITH_OBSERVED_CPU_GPU_PLACEMENT",
      "hardware_profile": "msi-raider-18-hx-ai",
      "os_id": "ubuntu-26.04-native",
      "hardware_attestation": "REPLACE_WITH_BIOS_POWER_MUX_SSD_AND_DRIVER_OBSERVATIONS"
    },
    "embedding": {
      "dimensions": 768,
      "query_prefix": "search_query: ",
      "document_prefix": "search_document: ",
      "batch_size": 16
    },
    "synthetic": false,
    "warmups": 1,
    "repeats": 3
  }
}
```

**Create** `experiments/embedding-models/cases/koboldcpp-nomic-embed-text.example.json`:

```json
{
  "id": "koboldcpp-nomic-embed-text",
  "parameters": {
    "identity": {
      "harness": "koboldcpp",
      "model": "nomic-embed-text-v1.5"
    },
    "suite": "../workloads/original-v1.json",
    "config": {
      "platform": "koboldcpp",
      "protocol": "openai",
      "endpoint": "http://127.0.0.1:5001/v1/embeddings",
      "model_id": "nomic-embed-text-v1.5",
      "served_model": "REPLACE_WITH_THE_MODEL_NAME_THE_SERVER_REPORTS",
      "model_revision": "REPLACE_WITH_IMMUTABLE_REVISION",
      "model_sha256": "REPLACE_WITH_SHA256_OF_LOADED_MODEL_ARTIFACT",
      "backend_version": "REPLACE_WITH_EXACT_BACKEND_VERSION",
      "quantization": "REPLACE_WITH_LOADED_PRECISION",
      "context_tokens": 2048,
      "timeout_s": 120,
      "placement_notes": "REPLACE_WITH_OBSERVED_CPU_GPU_PLACEMENT",
      "hardware_profile": "msi-raider-18-hx-ai",
      "os_id": "ubuntu-26.04-native",
      "hardware_attestation": "REPLACE_WITH_BIOS_POWER_MUX_SSD_AND_DRIVER_OBSERVATIONS"
    },
    "embedding": {
      "dimensions": 768,
      "query_prefix": "search_query: ",
      "document_prefix": "search_document: ",
      "batch_size": 16
    },
    "synthetic": false,
    "warmups": 1,
    "repeats": 3
  }
}
```

**Create** `experiments/embedding-models/cases/ollama-granite-embedding-r2.example.json`:

```json
{
  "id": "ollama-granite-embedding-r2",
  "parameters": {
    "identity": {
      "harness": "ollama",
      "model": "granite-embedding-311m-multilingual-r2"
    },
    "suite": "../workloads/original-v1.json",
    "config": {
      "platform": "ollama",
      "protocol": "ollama",
      "endpoint": "http://127.0.0.1:11434/api/embed",
      "model_id": "granite-embedding-311m-multilingual-r2",
      "served_model": "REPLACE_WITH_THE_MODEL_NAME_THE_SERVER_REPORTS",
      "model_revision": "REPLACE_WITH_IMMUTABLE_REVISION",
      "model_sha256": "REPLACE_WITH_SHA256_OF_LOADED_MODEL_ARTIFACT",
      "backend_version": "REPLACE_WITH_EXACT_BACKEND_VERSION",
      "quantization": "REPLACE_WITH_LOADED_PRECISION",
      "context_tokens": 8192,
      "timeout_s": 120,
      "placement_notes": "REPLACE_WITH_OBSERVED_CPU_GPU_PLACEMENT",
      "hardware_profile": "msi-raider-18-hx-ai",
      "os_id": "ubuntu-26.04-native",
      "hardware_attestation": "REPLACE_WITH_BIOS_POWER_MUX_SSD_AND_DRIVER_OBSERVATIONS"
    },
    "embedding": {
      "dimensions": 768,
      "query_prefix": "",
      "document_prefix": "",
      "batch_size": 16
    },
    "synthetic": false,
    "warmups": 1,
    "repeats": 3
  }
}
```

**Create** `experiments/embedding-models/cases/ollama-lfm25-embedding.example.json`:

```json
{
  "id": "ollama-lfm25-embedding",
  "parameters": {
    "identity": {
      "harness": "ollama",
      "model": "lfm2.5-embedding-350m"
    },
    "suite": "../workloads/original-v1.json",
    "config": {
      "platform": "ollama",
      "protocol": "ollama",
      "endpoint": "http://127.0.0.1:11434/api/embed",
      "model_id": "lfm2.5-embedding-350m",
      "served_model": "REPLACE_WITH_THE_MODEL_NAME_THE_SERVER_REPORTS",
      "model_revision": "REPLACE_WITH_IMMUTABLE_REVISION",
      "model_sha256": "REPLACE_WITH_SHA256_OF_LOADED_MODEL_ARTIFACT",
      "backend_version": "REPLACE_WITH_EXACT_BACKEND_VERSION",
      "quantization": "REPLACE_WITH_LOADED_PRECISION",
      "context_tokens": 512,
      "timeout_s": 120,
      "placement_notes": "REPLACE_WITH_OBSERVED_CPU_GPU_PLACEMENT",
      "hardware_profile": "msi-raider-18-hx-ai",
      "os_id": "ubuntu-26.04-native",
      "hardware_attestation": "REPLACE_WITH_BIOS_POWER_MUX_SSD_AND_DRIVER_OBSERVATIONS"
    },
    "embedding": {
      "dimensions": 1024,
      "query_prefix": "query: ",
      "document_prefix": "document: ",
      "batch_size": 16
    },
    "synthetic": false,
    "warmups": 1,
    "repeats": 3
  }
}
```

**Create** `experiments/embedding-models/cases/ollama-llama-nemotron-embed.example.json`:

```json
{
  "id": "ollama-llama-nemotron-embed",
  "parameters": {
    "identity": {
      "harness": "ollama",
      "model": "llama-nemotron-embed-1b-v2"
    },
    "suite": "../workloads/original-v1.json",
    "config": {
      "platform": "ollama",
      "protocol": "ollama",
      "endpoint": "http://127.0.0.1:11434/api/embed",
      "model_id": "llama-nemotron-embed-1b-v2",
      "served_model": "REPLACE_WITH_THE_MODEL_NAME_THE_SERVER_REPORTS",
      "model_revision": "REPLACE_WITH_IMMUTABLE_REVISION",
      "model_sha256": "REPLACE_WITH_SHA256_OF_LOADED_MODEL_ARTIFACT",
      "backend_version": "REPLACE_WITH_EXACT_BACKEND_VERSION",
      "quantization": "REPLACE_WITH_LOADED_PRECISION",
      "context_tokens": 8192,
      "timeout_s": 120,
      "placement_notes": "REPLACE_WITH_OBSERVED_CPU_GPU_PLACEMENT",
      "hardware_profile": "msi-raider-18-hx-ai",
      "os_id": "ubuntu-26.04-native",
      "hardware_attestation": "REPLACE_WITH_BIOS_POWER_MUX_SSD_AND_DRIVER_OBSERVATIONS"
    },
    "embedding": {
      "dimensions": 2048,
      "query_prefix": "query: ",
      "document_prefix": "passage: ",
      "batch_size": 16
    },
    "synthetic": false,
    "warmups": 1,
    "repeats": 3
  }
}
```

**Replace the whole of** `experiments/embedding-models/experiment.json` **with:**

```json
{
  "id": "embedding-models",
  "version": 1,
  "modes": [
    "retrieval"
  ],
  "cases": {
    "fixture": "cases/fixture.json",
    "ollama-embeddinggemma-2": "cases/ollama-embeddinggemma-2.example.json",
    "ollama-nomic-embed-text": "cases/ollama-nomic-embed-text.example.json",
    "lmstudio-nomic-embed-text": "cases/lmstudio-nomic-embed-text.example.json",
    "koboldcpp-nomic-embed-text": "cases/koboldcpp-nomic-embed-text.example.json",
    "ollama-granite-embedding-r2": "cases/ollama-granite-embedding-r2.example.json",
    "ollama-lfm25-embedding": "cases/ollama-lfm25-embedding.example.json",
    "ollama-llama-nemotron-embed": "cases/ollama-llama-nemotron-embed.example.json"
  }
}
```

**Create** `configs/examples/embedding-models/raider-windows/campaign.json`:

```json
{
  "schema_version": 2,
  "id": "embedding-models-raider-windows",
  "inventory": "inventory.json",
  "phases": [
    {
      "id": "embed",
      "experiments": [
        {
          "id": "embedding-models",
          "version": 1,
          "mode": "retrieval",
          "cases": [
            "ollama-embeddinggemma-2",
            "ollama-nomic-embed-text",
            "lmstudio-nomic-embed-text",
            "koboldcpp-nomic-embed-text",
            "ollama-granite-embedding-r2",
            "ollama-lfm25-embedding",
            "ollama-llama-nemotron-embed"
          ],
          "hardware_configs": [
            "raider-windows"
          ]
        }
      ]
    }
  ],
  "execution": {
    "max_parallel_jobs": 1,
    "measurement_isolation": "physical-host"
  },
  "reporting": {
    "on_experiment_end": true,
    "include_outputs": false,
    "publish": {
      "mode": "none"
    }
  }
}
```

**Create** `configs/examples/embedding-models/raider-windows/inventory.json`:

```json
{
  "targets": {
    "raider": {
      "transport": "local",
      "physical_host_id": "raider"
    }
  },
  "hardware_configs": {
    "raider-windows": {
      "target": "raider",
      "hardware_profile": "msi-raider-18-hx-ai",
      "os_id": "windows-11-native"
    }
  }
}
```

**Create** `configs/examples/embedding-models/raider-wsl/campaign.json`:

```json
{
  "schema_version": 2,
  "id": "embedding-models-raider-wsl",
  "inventory": "inventory.json",
  "phases": [
    {
      "id": "embed",
      "experiments": [
        {
          "id": "embedding-models",
          "version": 1,
          "mode": "retrieval",
          "cases": [
            "ollama-embeddinggemma-2",
            "ollama-nomic-embed-text",
            "lmstudio-nomic-embed-text",
            "koboldcpp-nomic-embed-text",
            "ollama-granite-embedding-r2",
            "ollama-lfm25-embedding",
            "ollama-llama-nemotron-embed"
          ],
          "hardware_configs": [
            "raider-wsl"
          ]
        }
      ]
    }
  ],
  "execution": {
    "max_parallel_jobs": 1,
    "measurement_isolation": "physical-host"
  },
  "reporting": {
    "on_experiment_end": true,
    "include_outputs": false,
    "publish": {
      "mode": "none"
    }
  }
}
```

**Create** `configs/examples/embedding-models/raider-wsl/inventory.json`:

```json
{
  "targets": {
    "raider": {
      "transport": "local",
      "physical_host_id": "raider",
      "lock_root": "REPLACE_WITH_SHARED_WINDOWS_LOCK_ROOT"
    }
  },
  "hardware_configs": {
    "raider-wsl": {
      "target": "raider",
      "hardware_profile": "msi-raider-18-hx-ai",
      "os_id": "windows-11-wsl2-ubuntu-26.04"
    }
  }
}
```

**Create** `configs/examples/embedding-models/raider-ubuntu/campaign.json`:

```json
{
  "schema_version": 2,
  "id": "embedding-models-raider-ubuntu",
  "inventory": "inventory.json",
  "phases": [
    {
      "id": "embed",
      "experiments": [
        {
          "id": "embedding-models",
          "version": 1,
          "mode": "retrieval",
          "cases": [
            "ollama-embeddinggemma-2",
            "ollama-nomic-embed-text",
            "lmstudio-nomic-embed-text",
            "koboldcpp-nomic-embed-text",
            "ollama-granite-embedding-r2",
            "ollama-lfm25-embedding",
            "ollama-llama-nemotron-embed"
          ],
          "hardware_configs": [
            "raider-ubuntu"
          ]
        }
      ]
    }
  ],
  "execution": {
    "max_parallel_jobs": 1,
    "measurement_isolation": "physical-host"
  },
  "reporting": {
    "on_experiment_end": true,
    "include_outputs": false,
    "publish": {
      "mode": "none"
    }
  }
}
```

**Create** `configs/examples/embedding-models/raider-ubuntu/inventory.json`:

```json
{
  "targets": {
    "raider": {
      "transport": "local",
      "physical_host_id": "raider"
    }
  },
  "hardware_configs": {
    "raider-ubuntu": {
      "target": "raider",
      "hardware_profile": "msi-raider-18-hx-ai",
      "os_id": "ubuntu-26.04-native"
    }
  }
}
```

**In** `catalog/model-origins.json`**, replace this text (it occurs once):**

```json
"checked_on": "2026-12-03"
```

**with:**

```json
"checked_on": "2026-12-04"
```

**In** `catalog/model-origins.json`**, replace this text (it occurs once):**

```json
    "NVIDIA": {"country": "US", "headquarters": "Santa Clara, California", "source": "https://en.wikipedia.org/wiki/Nvidia"},
```

**with:**

```json
    "NVIDIA": {"country": "US", "headquarters": "Santa Clara, California", "source": "https://en.wikipedia.org/wiki/Nvidia"},
    "Nomic AI": {"country": "US", "headquarters": "New York City, New York", "source": "https://www.nomic.ai/about", "note": "Nomic AI, Inc.; its about page names New York City, United States as its headquarters"},
```

**In** `catalog/model-origins.json`**, replace this text (it occurs once):**

```json
    "autotrust-jev": {"developer": "AutoTrust", "bases": ["Alibaba (Qwen)"], "source": "https://huggingface.co/autotrust/AutoTrust-Decider-Mini-9B", "note": "Decision models fine-tuned from Qwen3.5-9B, Qwen3.8-27B and Qwen3.5-35B-A3B"}
```

**with:**

```json
    "autotrust-jev": {"developer": "AutoTrust", "bases": ["Alibaba (Qwen)"], "source": "https://huggingface.co/autotrust/AutoTrust-Decider-Mini-9B", "note": "Decision models fine-tuned from Qwen3.5-9B, Qwen3.8-27B and Qwen3.5-35B-A3B"},
    "embeddinggemma-2": {"developer": "Google", "bases": ["Google"], "source": "https://huggingface.co/google/embeddinggemma-2", "note": "Embedding model built on the Gemma 4 architecture, by its model card"},
    "nomic-embed-text-v1.5": {"developer": "Nomic AI", "source": "https://huggingface.co/nomic-ai/nomic-embed-text-v1.5", "note": "Embedding model; its Hugging Face page names no base model"},
    "granite-embedding-311m-multilingual-r2": {"developer": "IBM", "source": "https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2", "note": "Embedding model; an encoder of the ModernBERT architecture that IBM pretrained, by its model card. The card does not name the models that taught it in distillation; those would not count under the rule"},
    "lfm2.5-embedding-350m": {"developer": "Liquid AI", "bases": ["Liquid AI"], "source": "https://huggingface.co/LiquidAI/LFM2.5-Embedding-350M", "note": "Embedding model built on LFM2.5-350M-Base"},
    "llama-nemotron-embed-1b-v2": {"developer": "NVIDIA", "bases": ["Meta"], "source": "https://huggingface.co/nvidia/llama-nemotron-embed-1b-v2", "note": "Embedding model fine-tuned from Llama 3.2 1B, by its model card"}
```

- [ ] **Step 4: Run the tests and see them pass**

Run:

```bash
python -m unittest tests.test_embedding_models
```

Expected: PASS. The output contains: `Ran 31 tests`; `OK`.

- [ ] **Step 5: Commit**

Run:

```bash
git add catalog/model-origins.json configs/examples/embedding-models experiments/embedding-models tests/test_embedding_models.py
git commit -m "Add embedding example cases, OS campaigns and model origins"
git status --short
```

Expected: PASS. The last command prints nothing: the working tree is clean.

### Task 10: Documentation

**Files:**
- Create: `experiments/embedding-models/README.md`
- Create: `configs/examples/embedding-models/README.md`
- Modify: `docs/TEST_DATA.md`
- Modify: `docs/PLATFORMS.md`
- Modify: `docs/MODEL_CANDIDATES.md`
- Modify: `docs/METHODOLOGY.md`
- Modify: `docs/VISUAL_GUIDE.md`
- Modify: `README.md`

**Interfaces:**
- Consumes: `python -m llm_eval index-results` (exists), which writes the experiment table of `README.md` from `recommend.EXPERIMENTS` (Task 7).
- Produces: the experiment guide, the copy-and-run instructions for the examples, and a row or section in each document that lists the experiments.

**What the documents must keep.** Every figure in the table "What the pinned servers do" was measured on 2026-12-04 with the server versions named there. Copy it as it is; do not round it again and do not add figures. The guide says in its third paragraph that the fixture measures no model. No document names a published result, because there is none.

- [ ] **Step 1: Write the experiment guide and the example instructions**

**Create** `experiments/embedding-models/README.md`:

````markdown
# Embedding models

Measure how well a local embedding model finds the right passage for a query, and how fast it embeds. A case evaluates one model through Ollama's `/api/embed` endpoint or an OpenAI-compatible `/v1/embeddings` endpoint such as LM Studio or KoboldCpp. The job embeds every passage of a frozen suite, embeds every query alone, ranks the passages by cosine similarity and scores each ranking against the suite's relevance judgments.

The plugin has one mode, `retrieval`. It records nDCG@10, Recall@1, @5 and @10, MRR@10, failed and missing queries, query latency, indexing throughput, vector checks and what happened to over-long input. The [original suite](workloads/original-v1.json) has 48 fictional passages and 24 queries, four in each of six categories: `lexical`, `paraphrase`, `hard-negative`, `numeric-detail`, `negation` and `multi-relevant`.

**The fixture case measures no model.** It replaces the server with a hashed bag-of-words stand-in that runs inside the process. Its scores show that the software ranks and scores; they say nothing about a model, a GPU or a server. The original suite is a small contract check, not a representative or held-out benchmark.

## Test data

[48 fictional passages and 24 queries](workloads/original-v1.json) under CC0, with graded judgments: 2 for a passage that answers the query, 1 for a partly relevant one.

Add a public retrieval set with published scores, so that a local score can be checked against its publisher's, then a set from the domain of interest. Keep each set outside the repository and freeze it with the [conversion helper](#public-datasets). Publish the passages and queries cut, the queries scored and planned, and the published score of the same model beside every result. [Test-data reporting guide](../../docs/TEST_DATA.md).

## Run the fixture campaign

From the repository root, on Windows, Ubuntu, or WSL:

```bash
python -m pip install -e ".[telemetry,reporting]"
python -m llm_eval plan --campaign campaigns/embedding-models-smoke.json
python -m llm_eval run --campaign campaigns/embedding-models-smoke.json
```

No model server is used when `synthetic` is `true`. The fixture campaign has one job with one warmup pass and two measured passes over the suite. Requests remain marked synthetic, and timing and token measurements remain `null`. The fixture inventory is an execution placeholder; it is not evidence that the named Raider hardware was tested. Automatic publication is disabled.

The printed campaign directory contains the normal planner, worker, scheduler, and report artifacts. To regenerate the experiment report:

```bash
python -m llm_eval report --input results/CAMPAIGN/experiments/embed-embedding-models-1
```

## Local model campaigns

| Host environment | Example campaign |
|---|---|
| Native Windows 11 | [raider-windows](../../configs/examples/embedding-models/raider-windows/campaign.json) |
| WSL2 / Ubuntu 26.04 | [raider-wsl](../../configs/examples/embedding-models/raider-wsl/campaign.json) |
| Native Ubuntu 26.04 | [raider-ubuntu](../../configs/examples/embedding-models/raider-ubuntu/campaign.json) |

Each campaign has seven jobs for five models. EmbeddingGemma 2, nomic-embed-text v1.5, Granite Embedding 311M multilingual R2, LFM2.5-Embedding-350M and llama-nemotron-embed-1b-v2 run through Ollama. nomic-embed-text v1.5 runs again through LM Studio and KoboldCpp, so that one model file is compared on all three servers. These are editable example identities. No model download, load, or successful run is implied by a candidate name, and validation has no publisher restriction. The prefixes and dimensions in the examples follow each model's card. So do the context lengths, with two exceptions: nomic-embed-text v1.5 uses 2,048, the length its GGUF file records (the card gives 8,192), and Granite Embedding 311M multilingual R2 uses 8,192, as the other long-context models here do (the card gives 32,768). Check them against the card of the exact file you load.

See the [copy-and-run instructions](../../configs/examples/embedding-models/README.md) to prepare a local case. `plan` accepts explicit `REPLACE_WITH_...` provenance placeholders so the examples can be inspected. Real execution refuses unresolved model revision, artifact hash, backend version, quantization, placement, or served-model placeholders before making a request.

Models are served externally. Start the selected server and load the exact model before running its job. The experiment sends requests to a literal loopback HTTP endpoint, with the shared deadline and response-size bounds. It never installs a model or starts a server.

## Case settings

| Setting | Meaning |
|---|---|
| `embedding.dimensions` | Length of the vector the server must return. A vector of any other length fails the request. |
| `embedding.output_dimensions` | Optional. Keep only the leading values of each vector and scale it to unit length again (Matryoshka truncation). The client does this, the same way for every server. |
| `embedding.query_prefix`, `embedding.document_prefix` | Text placed before every query and every passage, exactly as the model's card gives it. Use an empty string for a model that takes none. A measured case must state both, because a missing prefix lowers the score without an error. |
| `embedding.batch_size` | Passages per indexing request, 1 to 256, default 16. A query is always embedded alone. |
| `embedding.max_input_chars` | Optional. Cut every passage and query to this many characters before the prefix is added. The report counts the inputs that were cut. |
| `config.context_tokens` | The context length the model is loaded with. Ollama receives it as `num_ctx` and `num_batch` in every request. On LM Studio and KoboldCpp it records what the operator loaded. |
| `config.request_options` | Extra request fields, such as `keep_alive`. For Ollama, `options` may hold server options such as `num_gpu` (0 for a CPU run). The fields the benchmark sets itself are refused: `model`, `input`, `truncate`, `dimensions`, `encoding_format`, `prompt`, `stream`, and the Ollama options `num_ctx` and `num_batch`. |
| `published` | Optional. `ndcg_at_10` and `citation` of a published score for the same model and dataset. `embedding-models-summary.json` gives the difference. |
| `repeats`, `warmups` | Measured and warmup passes, defaults 3 and 1. A pass embeds every passage and then every query. |

A passage is sent as its title, one space and its text (the BEIR convention), after the document prefix. The gold judgments never reach the request code.

## Truncated input and the wrong model

An embedding server can drop part of an input, or answer with another model, without an error. Either one changes the score silently, so a job checks both before it measures anything.

- **No truncation requested.** Every request sends `truncate: false`.
- **First request.** Before the first pass the job embeds the longest input as it will be sent. If the server does not embed it, the job fails with `FirstRequestFailed` and writes none of its own files. The message names the error, such as the HTTP status. The usual causes are a server that is not running, a model name the server does not know, a wrong `embedding.dimensions`, and an input longer than the loaded context.
- **Input probe.** The job then embeds the same input with text of another passage added after it, and then with that text added before it. If a vector does not change, the server dropped the added text, so it does not read the longest input whole either. The job fails with `InputsTruncated` and writes none of its own files. A server that rejects the longer input with an error has a loud limit; the report shows `refused`.
- **Model name.** When the reply names a model and the name differs from `config.served_model`, the job fails with `WrongModel` and writes none of its own files. The message names the model the server reported.
- **Where the message is.** A campaign records only the type of the error in the job's result. The job also prints the type and the message to standard error, which the campaign keeps in `worker.log` in the job's attempt directory, under `experiments/RUN/jobs/JOB/` of the campaign. A failed batch or query after the checks does not stop the job, and it prints a line of its own that starts with the pass, counting the warmup passes first, and then names the positions of the batch's passages in the suite, counted from 1, or the query id. A query that fails only because its pass could not embed every passage prints nothing more. On Ollama and KoboldCpp, an input that does not fit fails at the same batch in every pass.
- **Character cap.** `embedding.max_input_chars` makes over-long inputs fit. It cuts the end of the text in the client, so every server receives the same input, and the report states how many passages and queries were cut. As a starting point, allow three characters for each token of context: about 6,000 characters for a 2,048-token context.

The probe covers the longest input by characters. A shorter input with unusually many tokens for its length can still exceed the context. Ollama and KoboldCpp fail such a request; LM Studio would cut it without an error. Run a model on Ollama or KoboldCpp with the same context length and cap before trusting an LM Studio result on a new dataset.

### What the pinned servers do

Measured on 2026-12-04 on native Windows 11 with one model file on all three servers: nomic-embed-text v1.5 at Q4_K_M, loaded with a 2,048-token context.

| Behaviour | Ollama 0.40.21, `/api/embed` | LM Studio 0.4.29+2, `/v1/embeddings` | KoboldCpp 1.125.1, `/v1/embeddings` |
|---|---|---|---|
| Over-long input with `truncate: false` | HTTP 400 | Embeds the first 2,048 tokens, no error | HTTP 200 with an empty vector, which the client refuses |
| Over-long input without that field | Embeds the first 2,048 tokens | Embeds the first 2,048 tokens | Embeds the last 2,047 tokens |
| Request that names another model | HTTP 404 | Answers with the loaded model | Answers with the loaded model |
| Model name in the reply | The requested name | The identifier given at load | The model's file name without `.gguf` |
| Token counts | Sum over the inputs of a request | Always 0, recorded as unavailable | Sum over the inputs of a request |
| `dimensions` request field | Shortens the vector | Ignored | Ignored |
| Vector length | 1 | 1 | 1, printed with six decimals |
| A batch of 16 against one input at a time | Same vectors | Same vectors | Same vectors |
| Sockets left in `TIME_WAIT` for each embedded input | About 3.3 | One for each request | One for each request |
| Passages embedded per second (about 40 tokens each, batches of 16) | 170 to 192 | 208 to 227 | 109 to 132 |
| nDCG@10 on the original suite | 0.9334 | 0.9334 | 0.9334 |

The same text gave the same vector on all three servers (cosine 1.000000 between any two), with and without a prefix, so no server adds a prefix of its own.

On the first run of Ollama and of KoboldCpp, three of the first 25 inputs took 4 to 20 seconds each; a second run of the same server showed none. The warmup pass absorbs such stalls: keep `warmups` at 1 or more.

Ollama on Windows opens about three loopback connections for each embedded input, and Windows keeps each one in the `TIME_WAIT` state after it closes. In a run of 20,732 inputs at 182 inputs a second, the count of such sockets rose within 27 seconds to about 16,400, the number of ports Windows hands out, and then stayed between 16,000 and 20,000 for the remaining 87 seconds. No request failed. [Ollama issue 18392](https://github.com/ollama/ollama/issues/18392) reports HTTP 400 errors that name `connectex` under such a load. The reason is in the body of the reply, which the client does not keep, and Ollama's log records a failed request only by its status. If passes fail at different batches on Windows with Ollama, count the sockets in `TIME_WAIT` while a pass runs, for example with `netstat -an | grep -c TIME_WAIT` in Git Bash: a count near the size of the dynamic port range points to this limit. KoboldCpp and LM Studio leave one socket for each request, which is the client's own connection.

## Scores and denominators

The scores follow `trec_eval`, the scorer behind BEIR and MTEB.

- **nDCG@10** divides the discounted gain of the first ten passages by that of the best possible ten. The gain of a passage is its relevance grade; the discount is log2(rank + 1).
- **Recall@k** is the share of a query's judged-relevant passages that appear in the first k.
- **MRR@10** is 1 divided by the rank of the first relevant passage, or 0 when none is in the first ten.
- **Top-1 rate** is the share of queries whose first passage is judged relevant.
- Passages with equal scores are ranked with the larger id first, as `trec_eval` does.

Quality uses the first measured repetition of every planned query. A failed or absent query scores zero and is never replaced by a later success, so every mean is over all planned queries. This differs from `pytrec_eval`, which leaves an unscored query out of the mean; the two agree for a complete run. When a pass fails to embed every passage, all of its queries fail. Warmups and superseded attempts remain in the raw data and do not affect a score.

A suite can set `ignore_identical_ids`. A query then never retrieves the passage that has its own id. BEIR does this by default, and MTEB does it for ArguAna, where each query is also a passage.

Query latency uses every successful measured request: the client wall time of one request that embeds one query. Indexing throughput uses only the measured passes that completed: passages, and tokens where the server counts them, divided by the summed wall time of their batches. A successful batch of a pass that failed later does not count. Ranking and scoring run after the timer stops. Unavailable observations remain `null`.

## Public datasets

The repository ships only the original suite. A public dataset stays outside the repository; the operator downloads it, states its licence and origin as the publisher gives them, and freezes it:

```bash
python -m llm_eval.experiments.embedding_models.prepare --beir PATH/scifact --id scifact-test \
  --license "CC BY 4.0 (claims), ODC-By 1.0 (abstracts), as the publisher states" \
  --origin "BEIR scifact.zip, fetched 2026-12-04" --output configs/local/embedding-models/scifact-test
```

The helper downloads nothing and grants no rights. It reads a directory in BEIR's layout (`corpus.jsonl`, `queries.jsonl`, and `qrels/test.tsv` or, as the `mteb` datasets on Hugging Face have it, `qrels/test.jsonl`), keeps every passage, keeps each query that the chosen split judges with at least one relevant passage, and writes `suite.json` with the SHA-256 of both files. It prints how many queries it left out. Add `--ignore-identical-ids` for a dataset whose queries are also passages. A suite holds at most 20,000 passages and 5,000 queries.

## Exported evidence

Each attempt writes `requests.jsonl`, `metadata.json`, and `telemetry.json`. A request row holds the query id, its category, the ten best passage ids with their scores, the per-query metrics, the request time, the token count where the server gives one, and hashes of the prompt, suite and measurement settings. Metadata holds the planned queries, every indexing pass with its batch times, the input probe, the cut counts, the vector checks (count, dimensions, smallest and largest norm as returned) and operator-provided model provenance. Query and passage text is absent from report exports.

The normal report bundle contains the manifest, resolved configuration, raw measurements, JSON/CSV generic summaries, a latency chart, and `embedding-models-summary.json`. The supplement gives the scores for all queries and for each category, the query latency, the indexing throughput, and a table of what was cut and what the probe found. The experiment opts out of the generic top-combinations ranking.

## Verification

```bash
python -m unittest discover -s tests -p test_embedding_models.py -v
python -m unittest discover -s tests
```

Tests cover the vector checks, the metric arithmetic against hand-computed values, suite validation and tampering, both request protocols against stub servers, malformed replies, a server that does not embed the longest input, a server that drops input silently, a server that refuses longer input, a server that answers as another model, failed passes, first-repetition selection, the report supplement, all three OS plans and the dataset helper. These are CPU-only software tests.
````

**Create** `configs/examples/embedding-models/README.md`:

````markdown
# Local embedding model campaigns

These examples measure retrieval quality and embedding speed on a frozen suite of passages and queries. Each OS campaign has seven jobs for five models: EmbeddingGemma 2, nomic-embed-text v1.5, Granite Embedding 311M multilingual R2, LFM2.5-Embedding-350M and llama-nemotron-embed-1b-v2 through Ollama, and nomic-embed-text v1.5 again through LM Studio and KoboldCpp. Candidate names are editable slots, and all model provenance is deliberately unresolved. The files plan as shipped; real execution refuses unresolved provenance before sending a request. No model or GPU measurements are included.

| Environment | Read-only planning command |
|---|---|
| Windows 11 | `python -m llm_eval plan --campaign configs/examples/embedding-models/raider-windows/campaign.json` |
| WSL2 / Ubuntu | `python -m llm_eval plan --campaign configs/examples/embedding-models/raider-wsl/campaign.json` |
| Native Ubuntu | `python -m llm_eval plan --campaign configs/examples/embedding-models/raider-ubuntu/campaign.json` |

Run from the repository root. The Python command and forward-slash paths also work in PowerShell. The inventory selects the repository's matching OS profile. All targets use the shared physical host identity `raider`, run one job at a time, and disable automatic publication.

## Prepare an operator-owned copy

1. Copy the selected OS campaign and inventory into `configs/local/embedding-models/`. Their relative `inventory.json` reference remains valid.
2. Copy the desired files from `experiments/embedding-models/cases/*.example.json` into that same directory. Set each copied case's `parameters.suite` to the absolute path of `experiments/embedding-models/workloads/original-v1.json`, or to a suite you froze with the [conversion helper](../../../experiments/embedding-models/README.md#public-datasets). Paths in a case resolve relative to that case.
3. In the copied campaign, replace the case aliases with the filenames of those copied cases, for example `"cases": ["ollama-nomic-embed-text.example.json"]`. Remove candidate slots that are not installed.
4. Complete each case's `config`: `served_model`, `model_revision`, `model_sha256`, `backend_version`, `quantization` and observed `placement_notes`. Record hardware observations in `hardware_attestation`. Keep `identity.model` and `config.model_id` as matching labels; `identity.harness` must match `config.platform`.
5. Check `embedding` against the card of the exact model file: `dimensions`, `query_prefix` and `document_prefix`. A wrong prefix lowers the score without an error.
6. Start the local server and load the exact model with the context length in `context_tokens`.
7. For WSL, fill `lock_root` with the shared Windows lock directory as described in the [WSL host reservation instructions](../../../docs/WSL_RAIDER_WALKTHROUGH.md#share-the-windows-physical-host-reservation). A Windows-host service must be reachable through the configured loopback endpoint from the WSL worker.

## Serve one model file on each server

To compare servers, serve the same GGUF file on each and record its SHA-256 in `model_sha256`.

| Server | Serve the file | `served_model` | Endpoint |
|---|---|---|---|
| Ollama | Write a Modelfile with the line `FROM /absolute/path/to/model.gguf`, then run `ollama create NAME -f Modelfile` | `NAME` | `http://127.0.0.1:11434/api/embed` |
| LM Studio | `lms import /absolute/path/to/model.gguf --user-repo local/NAME --hard-link --yes` (`--user-repo` names the folder it is filed under, `--yes` answers the questions, and without `--hard-link` or `--copy` the command moves the file), then `lms load MODEL_KEY --identifier NAME --context-length N --gpu max`, then `lms server start` | `NAME` | `http://127.0.0.1:1234/v1/embeddings` |
| KoboldCpp | `koboldcpp --embeddingsmodel /absolute/path/to/model.gguf --embeddingsgpu --embeddingsmaxctx N --host 127.0.0.1 --port 5001 --skiplauncher` | The file name without `.gguf` | `http://127.0.0.1:5001/v1/embeddings` |

`served_model` must be the name the server reports in its replies: a job fails with `WrongModel` when the two differ. Ollama receives the context length with every request. LM Studio and KoboldCpp take it when the model is loaded, so load with the same `N` as `context_tokens`. KoboldCpp runs the embedding model on the CPU unless `--embeddingsgpu` is given. Change a port if needed while preserving a literal loopback address.

A run fails before it measures when the server does not embed the longest input (`FirstRequestFailed`) or drops part of it without an error (`InputsTruncated`). The job's `worker.log` holds the message. Raise the context length, or set `embedding.max_input_chars`, as the [experiment guide](../../../experiments/embedding-models/README.md#truncated-input-and-the-wrong-model) describes.

Run the completed local copy:

```bash
python -m pip install -e ".[telemetry,reporting]"
python -m llm_eval plan --campaign configs/local/embedding-models/campaign.json
python -m llm_eval run --campaign configs/local/embedding-models/campaign.json
```

The default local campaign uses one warmup pass and three measured passes. The model remains externally served; campaign execution does not load or unload it. Ensure that each selected job's exact model is loaded and that other measurements do not compete for the host. To run models with manual server switching, use one selected case per campaign and retain each result directory.

Use the printed campaign directory for status, resume, or report regeneration:

```bash
python -m llm_eval status --campaign-dir results/CAMPAIGN
python -m llm_eval resume --campaign-dir results/CAMPAIGN --retry-failed
python -m llm_eval report --input results/CAMPAIGN/experiments/embed-embedding-models-1
```

The report includes `embedding-models-summary.json`, raw records, generic JSON/CSV summaries, and a manifest. Superseded attempts remain in raw data; only the latest attempt contributes to the supplement. Quality uses the first measured repetition of every planned query, while timing uses all successful measured requests.

For a software-only check without a model server, use [the fixture campaign](../../../campaigns/embedding-models-smoke.json). See the [experiment guide](../../../experiments/embedding-models/README.md) for the settings, the input checks, the metric definitions and the measured behaviour of each server.
````

- [ ] **Step 2: Add the experiment to the documents that list experiments**

**In** `docs/TEST_DATA.md`**, replace this text (it occurs once):**

```markdown
| [Transcription](../experiments/transcription/README.md) | The [checked-in protocol fixture](../experiments/transcription/workloads/protocol-smoke.json) is two silent clips with mock responses. The [published Windows audio](results/README.md#transcription-on-windows-of-2026-12-02) is eight LibriSpeech utterances from one speaker and one speech-address clip, about 97 s and 227 reference words. The measured suite was local. | Add rights-cleared, independently transcribed speakers, channels, accents, background noise, overlap, silence, names and numbers. Split by speaker and recording session. Pin audio and reference hashes, normalization and adjudicated reference variants. Report corpus WER, critical-word errors and failed audio minutes. |
```

**with:**

```markdown
| [Transcription](../experiments/transcription/README.md) | The [checked-in protocol fixture](../experiments/transcription/workloads/protocol-smoke.json) is two silent clips with mock responses. The [published Windows audio](results/README.md#transcription-on-windows-of-2026-12-02) is eight LibriSpeech utterances from one speaker and one speech-address clip, about 97 s and 227 reference words. The measured suite was local. | Add rights-cleared, independently transcribed speakers, channels, accents, background noise, overlap, silence, names and numbers. Split by speaker and recording session. Pin audio and reference hashes, normalization and adjudicated reference variants. Report corpus WER, critical-word errors and failed audio minutes. |
| [Embedding models](../experiments/embedding-models/README.md) | The [original suite](../experiments/embedding-models/workloads/original-v1.json) has 48 fictional passages and 24 queries, four in each of six categories (lexical, paraphrase, hard negative, numeric detail, negation, several relevant passages), with graded judgments. | Freeze a public retrieval set that has published scores (SciFact: 5,183 passages and 300 test queries) and a set from the target domain, both outside the repository. Use the prefixes of each model card. Compare one model file across servers before comparing models. Publish the inputs cut, the queries scored and planned, and the difference from the published nDCG@10 of the same model. |
```

**In** `docs/METHODOLOGY.md`**, replace this text (it occurs once):**

```markdown
| Transcription | Real-time factor and time to first transcript where streaming is required |
```

**with:**

```markdown
| Transcription | Real-time factor and time to first transcript where streaming is required |
| Embedding models | Passages indexed per second and p95 time to embed one query |
```

**In** `docs/VISUAL_GUIDE.md`**, replace this text (it occurs once):**

```markdown
| Transcription | Word-error rate versus real-time factor, with the real-time boundary at 1 and exact counts beside the plot. | Same audio, references and normalization, full coverage, and independent speakers for uncertainty. [Windows speech evidence](results/index/recommended/raider-windows/transcription.md) |
```

**with:**

```markdown
| Transcription | Word-error rate versus real-time factor, with the real-time boundary at 1 and exact counts beside the plot. | Same audio, references and normalization, full coverage, and independent speakers for uncertainty. [Windows speech evidence](results/index/recommended/raider-windows/transcription.md) |
| Embedding models | nDCG@10 versus passages indexed per second, one point for each model and server, with the published score of the same model marked. | Same frozen suite, prefixes as each model card gives them, inputs cut, and queries scored out of queries planned. |
```

**In** `docs/MODEL_CANDIDATES.md`**, replace this text (it occurs once):**

```markdown
## Too large for the Raider
```

**with:**

```markdown
## Embedding models

Review of 2026-12-04 for the [embedding models experiment](../experiments/embedding-models/README.md): text embedding models with open weights and a GGUF file. Nothing in this table has been measured for publication. A size is the size of the file that Hugging Face or the Ollama library lists. The first five rows have an [example case](../experiments/embedding-models/README.md#local-model-campaigns) and an entry in [`catalog/model-origins.json`](../catalog/model-origins.json).

| Model | Developer | Base model | Parameters | Dimensions | Context (tokens) | GGUF file and size | License | US model | Note |
|---|---|---|---|---|---|---|---|---|---|
| [EmbeddingGemma 2](https://huggingface.co/google/embeddinggemma-2) | Google | Gemma 4 architecture | 270M (text path) | 768 | 8,192 | [ggml-org](https://huggingface.co/ggml-org/embeddinggemma-2-GGUF) Q8_0, 0.310 GB | Apache 2.0 | yes | Ollama tag `embeddinggemma-2:270m-q8_0-text`. Its card says to run it in bfloat16 or float32, never float16. Architecture `gemma-embedding2`: support in KoboldCpp 1.125.1 and LM Studio 0.4.29 is unverified |
| [nomic-embed-text v1.5](https://huggingface.co/nomic-ai/nomic-embed-text-v1.5) | Nomic AI | none listed | 137M | 768 | 2,048 in the GGUF (8,192 on the card) | [official](https://huggingface.co/nomic-ai/nomic-embed-text-v1.5-GGUF) Q8_0, 0.146 GB | Apache 2.0 | yes | Example case on all three servers: the oldest and best supported encoder here |
| [Granite Embedding 311M multilingual R2](https://huggingface.co/ibm-granite/granite-embedding-311m-multilingual-r2) | IBM | none named; ModernBERT architecture | 312M | 768 | 32,768 | [community](https://huggingface.co/mykor/granite-embedding-311m-multilingual-r2-GGUF) Q8_0, 0.347 GB | Apache 2.0 | yes | No prefix. Its card says Ollama does not support ModernBERT models; untested on Ollama 0.40.21 |
| [LFM2.5-Embedding-350M](https://huggingface.co/LiquidAI/LFM2.5-Embedding-350M) | Liquid AI | LFM2.5-350M-Base | 354M | 1,024 | 512 | [official](https://huggingface.co/LiquidAI/LFM2.5-Embedding-350M-GGUF) Q8_0, 0.379 GB | LFM Open License v1.0 | yes | Commercial use only below a revenue of 10 million dollars a year. Not in the Ollama library |
| [llama-nemotron-embed-1b-v2](https://huggingface.co/nvidia/llama-nemotron-embed-1b-v2) | NVIDIA | Llama 3.2 1B (Meta) | 1.24B | 2,048 | 8,192 | [community](https://huggingface.co/mykor/llama-nemotron-embed-1b-v2-GGUF) Q8_0, 1.321 GB | NVIDIA Open Model License with the Llama 3.2 Community License | yes | Bidirectional attention with mean pooling; the community conversion is unverified |
| EmbeddingGemma 300m | Google | Gemma 3 | 303M | 768 | 2,048 | Ollama tag `embeddinggemma:300m-qat-q8_0`, 338 MB | Gemma terms | yes | Gated on Hugging Face; the Ollama tag is not. Predecessor of EmbeddingGemma 2 |
| [nomic-embed-text v2 MoE](https://huggingface.co/nomic-ai/nomic-embed-text-v2-moe) | Nomic AI | XLM-RoBERTa base (Meta) | 475M (305M active) | 768 | 512 | [official](https://huggingface.co/nomic-ai/nomic-embed-text-v2-moe-GGUF) Q8_0, 0.512 GB | Apache 2.0 | yes | Architecture `nomic-bert-moe`: KoboldCpp support unverified |
| [Granite Embedding English R2](https://huggingface.co/ibm-granite/granite-embedding-english-r2) | IBM | none named; ModernBERT architecture | 149M | 768 | 8,192 | [community](https://huggingface.co/mradermacher/granite-embedding-english-r2-GGUF) Q8_0, 0.160 GB | Apache 2.0 | yes | English only |
| [harrier-oss-v1-270m](https://huggingface.co/microsoft/harrier-oss-v1-270m) | Microsoft | Gemma 3 270M (Google), inferred from its configuration | 268M | 640 | 32,768 | community only, 0.292 to 0.300 GB at Q8_0 | MIT | yes, if the inferred base is right | Needs last-token pooling, which neither community GGUF records |
| [Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B) | Alibaba (Qwen) | Qwen3-0.6B-Base | 0.6B | 1,024 | 32K | [official](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B-GGUF) Q8_0, 0.639 GB | Apache 2.0 | no | Last-token pooling and an instruction on queries only. Also 4B and 8B |
| [voyage-4-nano](https://huggingface.co/MongoDB/voyage-4-nano-GGUF) | Voyage AI (MongoDB) | Qwen 3 (Alibaba) | 346M | 2,048 | 32,000 | official Q8_0, 0.374 GB | Apache 2.0 | no | Needs llama.cpp b11729 or newer and Ollama 0.40.7 or newer |
| Nemotron-3-Embed-1B | NVIDIA | Ministral 3 3B (Mistral AI) | 1.14B | 2,048 | 32,768 | community only, 1.220 GB at Q8_0 | OpenMDW-1.1 | no | NVIDIA lists PyTorch and vLLM as its runtimes |
| snowflake-arctic-embed-l-v2.0 | Snowflake | bge-m3-retromae (BAAI) | 568M | 1,024 | 8,192 | Ollama tag `snowflake-arctic-embed2`, 1.2 GB | Apache 2.0 | no | |
| bge-m3 | BAAI | XLM-RoBERTa large (Meta) | 567M | 1,024 | 8,192 | Ollama tag `bge-m3`, 1.2 GB | MIT | no | |

No open text embedding weights were found from OpenAI, Cohere (nothing after 2023), Meta, Salesforce (nothing after the noncommercial SFR-Embedding-2_R) or Mistral AI (its 2026 embedder is multimodal). LM Studio's web catalog lists no embedding model, so each one is loaded there from a GGUF file. Scores on the model cards use different benchmarks and versions and are not compared here.

## Too large for the Raider
```

**Append to** `docs/PLATFORMS.md`:

```markdown
## Embedding endpoints

The [embedding models experiment](../experiments/embedding-models/README.md) uses Ollama's `/api/embed` and the OpenAI-compatible `/v1/embeddings` of LM Studio and KoboldCpp. The three servers treat an over-long input and an unknown model name differently, and some of those differences raise no error. The experiment guide has the [table measured on 2026-12-04](../experiments/embedding-models/README.md#what-the-pinned-servers-do) for Ollama 0.40.21, LM Studio 0.4.29+2 and KoboldCpp 1.125.1, and the [commands that serve one GGUF file on each](../configs/examples/embedding-models/README.md#serve-one-model-file-on-each-server).

- **Ollama.** Use `/api/embed`. Its `/v1/embeddings` route forwards only `model`, `input` and `dimensions`, so `truncate` and the context length cannot be set there. The experiment sends `num_ctx` and `num_batch` with every request, and Ollama answers HTTP 400 to an input that does not fit.
- **LM Studio.** Load the model with `lms load KEY --identifier NAME --context-length N --gpu max`. LM Studio ignores `truncate`: it embeds the first tokens of an over-long input without an error. It reports zero tokens, which the experiment records as unavailable. It answers a request for any model name with the loaded model.
- **KoboldCpp.** Start it with `--embeddingsmodel FILE --embeddingsgpu --embeddingsmaxctx N`; no text model is needed. Without `--embeddingsgpu` the embedding model runs on the CPU. It ignores the `model` field and names the loaded file in its reply. With `truncate: false` it answers an over-long input with an empty vector and HTTP 200.
```

In the contents table of the root `README.md`, the new guide goes after the Transcription link:

**In** `README.md`**, replace this text (it occurs once):**

```markdown
[Transcription](experiments/transcription/README.md) · [Add a new experiment](docs/NEW_EXPERIMENT.md)
```

**with:**

```markdown
[Transcription](experiments/transcription/README.md) · [Embedding models](experiments/embedding-models/README.md) · [Add a new experiment](docs/NEW_EXPERIMENT.md)
```

- [ ] **Step 3: Regenerate the experiment table of the root README**

The command rewrites the generated blocks of `README.md` and the index under `docs/results/index/`. It also renders the summary charts under `diagrams/results/summary/` again, and a chart can get other bytes for the same picture. The charts are not part of this change, so the second command puts them back.

Run:

```bash
python -m llm_eval index-results
git checkout -- diagrams
git status --short
```

Expected: PASS. The last command lists the eight documents of this task and nothing else: no path under the results folder or the diagrams folder. The output contains: `M README.md`; `?? experiments/embedding-models/README.md`.

- [ ] **Step 4: Check the links of the two new documents and the structure tests**

`tests.test_quickstart` runs a fixture campaign and takes the host lock `raider`: run this step only while no measurement campaign is running on the machine.

Run:

```bash
python - <<'EOF'
from pathlib import Path
missing = []
for page in ('experiments/embedding-models/README.md', 'configs/examples/embedding-models/README.md'):
    for chunk in Path(page).read_text(encoding='utf-8').split('](')[1:]:
        target = chunk.split(')')[0].split('#')[0]
        if target and '://' not in target and not (Path(page).parent / target).exists():
            missing.append((page, target))
print(missing or 'every relative link resolves')
EOF
python -m unittest tests.test_embedding_models tests.test_project tests.test_results_index tests.test_quickstart
```

Expected: PASS. The output contains: `every relative link resolves`; `Ran 71 tests`; `OK`.

- [ ] **Step 5: Commit**

Run:

```bash
git add README.md docs/METHODOLOGY.md docs/MODEL_CANDIDATES.md docs/PLATFORMS.md docs/TEST_DATA.md docs/VISUAL_GUIDE.md experiments/embedding-models/README.md configs/examples/embedding-models/README.md
git commit -m "Document the embedding models experiment"
git status --short
```

Expected: PASS. The last command prints nothing: the working tree is clean.

### Task 11: Verify the whole repository and open the draft pull request

**Files:** none. This task changes nothing; it proves the result and hands it over.

**Before you start.** The whole suite and the fixture campaign take the host lock `raider`. Run this task only while no measurement campaign is running on the machine.

- [ ] **Step 1: Run the whole test suite**

Run:

```bash
python -m unittest discover -s tests
```

Expected: PASS. It takes about eight minutes. The output contains: `Ran 975 tests`; `OK`.

- [ ] **Step 2: Run the fixture campaign as the CI workflow runs it**

Run:

```bash
python -m llm_eval quickstart --preset embedding-models --run --output results/embedding-fixture
grep -h "all categories" results/embedding-fixture/campaign-*/experiments/embed-embedding-models-1/report/bundle/docs/results/embedding-models/*/README.md
```

Expected: PASS. The output contains: `Campaign status: succeeded`; `| all categories | 24 / 24 | 0.7005 | 0.5764 / 0.7083 / 0.8056 | 0.6713 |`.

These scores describe the hashed stand-in, not a model. They are fixed: a different number means the suite files or the scoring code differ from this plan.

- [ ] **Step 3: Check the branch**

Run:

```bash
git status --short
git diff --check origin/main...HEAD
git log --oneline origin/main..HEAD
git rev-parse "HEAD^{tree}"
```

Expected: PASS. The first two commands print nothing. The third lists the ten commits of Tasks 1 to 10, the newest first. The fourth prints the id of the committed file tree. The output contains: `Document the embedding models experiment`; `Add vector checks and exact cosine ranking for embedding retrieval`; `3c3b91c952a4c27b65298763f80e7d569925499d`.

The tree id depends only on the content of the files, not on the commits. It is the id above when the branch started from `main` at `67b4a1b` and every file matches this plan. If `main` had moved when you branched, the id differs for that reason alone: skip it. Otherwise another id means that a file differs from its block, most often by a line ending or a final line break.

- [ ] **Step 4: Push the branch and open a draft pull request**

Use the title `Add the embedding models experiment`. The body states what the experiment measures, that the fixture measures no model, the test counts of Steps 1 and 2 with the operating system and Python version they ran on, and that no model was downloaded or measured. Do not write `close`, `fix` or `resolve` before an issue number. Keep the pull request a draft until its checks pass on Linux and Windows for Python 3.11, 3.12 and 3.13 and an independent review of the diff is done. The owner merges.

Write the body into a file outside the checkout, so that it cannot be committed by accident. The command below reads `../embedding-pr-body.md`.

```bash
git push -u origin HEAD
gh pr create --draft --title "Add the embedding models experiment" --body-file ../embedding-pr-body.md
```

## Part B: the first measurement on the Raider

Part B is a runbook, not code. It starts only after Part A is merged into `main` and the owner has approved the downloads of Task 12. **Nothing in Part B has been run as written.** Each step says what the live check of 2026-12-04 covered. That check used the nomic-embed-text v1.5 file at Q4_K_M that LM Studio ships, on native Windows 11, and downloaded nothing.

Every local file of Part B lives under `configs/local/embedding-models/`, which git ignores. Run the campaigns from the main checkout at the merged commit: a campaign records the commit it runs from, and a measured job refuses a checkout whose tracked files have changes. Every command runs in Git Bash from the root of the main checkout, with `PYTHONPATH` and the long-path setting exported as [How to read a step](#how-to-read-a-step) says. Git Bash shows paths as `/c/Users/...`, which Windows programs do not read in a file: a path that is written into a file must have the form `C:/Users/...`, which `pwd -W` prints. The steps below are written for native Windows 11, the first target. The decisions the owner still has to make are listed under [Open decisions](#open-decisions).

### Task 12: Approvals and the state of the host

- [ ] **Step 1: Ask the owner to approve each download by name, source and size**

The five model files, each at `https://huggingface.co/REPOSITORY/resolve/REVISION/FILE`. Together they are 2,503,315,776 bytes (2.33 GiB). No repository asks for a login.

| Model | Repository at revision | File | Bytes | SHA-256 | Licence |
|---|---|---|---:|---|---|
| EmbeddingGemma 2 | `ggml-org/embeddinggemma-2-GGUF` at `6ea3e3a309d12a4779cfda98b8c19800d2d5da71` | `embeddinggemma-2-Q8_0.gguf` | 309,855,456 | `2188ac1deca4b77dffefd603c2776a9d76d9d74ec01841392982ebb840b09135` | Apache-2.0 |
| nomic-embed-text v1.5 | `nomic-ai/nomic-embed-text-v1.5-GGUF` at `0188c9bf409793f810680a5a431e7b899c46104c` | `nomic-embed-text-v1.5.Q8_0.gguf` | 146,146,432 | `3e24342164b3d94991ba9692fdc0dd08e3fd7362e0aacc396a9a5c54a544c3b7` | Apache-2.0 |
| Granite Embedding 311M multilingual R2 | `mykor/granite-embedding-311m-multilingual-r2-GGUF` at `4413a1d4c63ed0aeda030202ad982a613a91f9ea` | `granite-embedding-311M-multilingual-r2-Q8_0.gguf` | 347,018,080 | `960116d274ff796e65713a984c4d3de52999795512c64a02bb162e231fa1f3f8` | Apache-2.0 |
| LFM2.5-Embedding-350M | `LiquidAI/LFM2.5-Embedding-350M-GGUF` at `a80de9c5b941d429104f0038292a0ef5a860e486` | `LFM2.5-Embedding-350M-Q8_0.gguf` | 379,216,640 | `6ec5f8e8750dbc8a0e40c431fd1b7b07a13688136b2244c5a1364b54d9032599` | LFM Open License v1.0 |
| llama-nemotron-embed-1b-v2 | `mykor/llama-nemotron-embed-1b-v2-GGUF` at `bf7c9832b1d76f86777379e58b7b74805ee58006` | `llama-nemotron-embed-1B-v2-Q8_0.gguf` | 1,321,079,168 | `c152563d01ae4d06d55540753a82490466a47a119b7090540db21e3d77d67b1a` | NVIDIA Open Model License with the Llama 3.2 Community License |

The datasets:

| Dataset | Source | Files and bytes | Licence, as its publisher states it |
|---|---|---|---|
| SciFact (5,183 passages, 300 test queries) | `https://public.ukp.informatik.tu-darmstadt.de/thakur/BEIR/datasets/scifact.zip` | `scifact.zip`, 2,816,079 | CC BY 4.0 for the claims and ODC-By 1.0 for the abstracts; other listings of the same data name other licences |
| LegalSummarization (438 passages, 284 queries), if decision 2 chooses it | `https://huggingface.co/datasets/mteb/legal_summarization/resolve/3bb1a05c66872889662af04c5691c14489cebd72/` | `corpus.jsonl` 286,156 (SHA-256 `ab5214fe608960f0f4b88ec521a50c068942f380b0f133b5e8b0e19ae172d9bc`), `queries.jsonl` 37,542 (SHA-256 `b6750e55ee87a32e3ccd54f6c3684b823aec40578c0afc34bd667117f9ec9e47`), `qrels/test.jsonl` 26,779 | Apache-2.0 |

Only if the owner decides so (decisions 3 and 5):

| Purpose | Repository at revision | File | Bytes | SHA-256 |
|---|---|---|---:|---|
| Reference model that is not a US model (decision 3) | `Qwen/Qwen3-Embedding-0.6B-GGUF` at `370f27d7550e0def9b39c1f16d3fbaa13aa67728` | `Qwen3-Embedding-0.6B-Q8_0.gguf` | 639,150,592 | `06507c7b42688469c4e7298b0a1e16deff06caf291cf0a5b278c308249c3e439` |
| Backup (decision 5) | `nomic-ai/nomic-embed-text-v2-moe-GGUF` at `ffbcf4c99e5d617dda10ec8c0e9f75754b0cbb80` | `nomic-embed-text-v2-moe.Q8_0.gguf` | 512,225,120 | `06e7a7e594a26985523c18383aba4aad39fe6e14f08ffc6ab5b554e1ccdc3cff` |
| Backup (decision 5) | `mradermacher/granite-embedding-english-r2-GGUF` at `0b0294d75be1ecfaea0ed5464b7c1cd3e2c15538` | `granite-embedding-english-r2.Q8_0.gguf` | 160,208,704 | `373ac6269efc6d96993a482d0d8c739e66d28551e5e2d57e56810242f8ba1d6f` |
| Backup (decision 5) | Ollama library | tag `embeddinggemma:300m-qat-q8_0` | about 338 MB | the digest `ollama pull` prints |
| EmbeddingGemma 2 on Ollama, if Ollama cannot load its file (decision 5) | Ollama library | tag `embeddinggemma-2:270m-q8_0-text` | about 304 MB | the digest `ollama pull` prints |

These names, sizes, hashes and revisions were read from the Hugging Face API and the BEIR download server on 2026-12-04, without downloading a file. Read them again before you ask: a repository can change. Tell the owner two more things. First, the licences that are not Apache-2.0: the LFM Open License allows commercial use only below a revenue of 10 million dollars a year, and the Nemotron file falls under the NVIDIA Open Model License together with the Llama 3.2 Community License. Second, the Granite and Nemotron files are community conversions (`mykor`). Nobody has compared their vectors with those of the original weights, so a fault in a conversion would lower their scores without an error. The notes state this beside their results (Task 16).

- [ ] **Step 2: Record the state of the host before changing anything**

- No measurement campaign is running. Neither `~/.cache/llm-eval/locks/raider` nor `~/.cache/llm-eval/locks/coordinator/raider` exists: either one is a reservation of the host.
- The laptop runs on AC power. A measured job on battery is blocked, and the campaign stops there.
- `git status --short --untracked-files=no` in the main checkout prints nothing. A measured job refuses changes to tracked files; untracked files, such as those under `configs/local/`, do not count.
- The system drive has at least 15 GB free: the model files take 2.33 GiB, Ollama copies each file into its store, and each start of KoboldCpp unpacks about 1 GiB into the temporary directory (Task 14, Step 3).
- LM Studio: check whether it runs without starting it, with `tasklist | grep -i "LM Studio"`. An `lms` command that talks to LM Studio, such as `lms ps`, starts it when it is not running. So run `lms server status` and `lms ps` only when it already runs, and write down whether the server runs and which models are loaded. Task 17 restores exactly this state.
- The owner's own programs stay as they are: the Ollama tray application on port 11434 with its model store, and the models the owner downloaded in LM Studio. Do not stop, change or delete them. Part B starts a second Ollama on port 11435 with a store of its own.
- Write down the other programs that are running. Each case states them in `hardware_attestation`. Name what runs; never state that a program was closed while it runs.

### Task 13: Fetch, verify and freeze the files

- [ ] **Step 1: Download the approved model files and check their hashes**

```bash
mkdir -p configs/local/embedding-models/models
cd configs/local/embedding-models/models
curl -L --fail -O https://huggingface.co/ggml-org/embeddinggemma-2-GGUF/resolve/6ea3e3a309d12a4779cfda98b8c19800d2d5da71/embeddinggemma-2-Q8_0.gguf
curl -L --fail -O https://huggingface.co/nomic-ai/nomic-embed-text-v1.5-GGUF/resolve/0188c9bf409793f810680a5a431e7b899c46104c/nomic-embed-text-v1.5.Q8_0.gguf
curl -L --fail -O https://huggingface.co/mykor/granite-embedding-311m-multilingual-r2-GGUF/resolve/4413a1d4c63ed0aeda030202ad982a613a91f9ea/granite-embedding-311M-multilingual-r2-Q8_0.gguf
curl -L --fail -O https://huggingface.co/LiquidAI/LFM2.5-Embedding-350M-GGUF/resolve/a80de9c5b941d429104f0038292a0ef5a860e486/LFM2.5-Embedding-350M-Q8_0.gguf
curl -L --fail -O https://huggingface.co/mykor/llama-nemotron-embed-1b-v2-GGUF/resolve/bf7c9832b1d76f86777379e58b7b74805ee58006/llama-nemotron-embed-1B-v2-Q8_0.gguf
sha256sum *.gguf
cd -
```

Expected: the five SHA-256 values of the table in Task 12. Delete a file with another hash and report it; never load it. A file of the optional table that the owner approved is fetched into the same directory in the same way. Leave out the `curl` line of a file that the owner did not approve, and its name in the `sha256sum` line:

```bash
cd configs/local/embedding-models/models
curl -L --fail -O https://huggingface.co/Qwen/Qwen3-Embedding-0.6B-GGUF/resolve/370f27d7550e0def9b39c1f16d3fbaa13aa67728/Qwen3-Embedding-0.6B-Q8_0.gguf
curl -L --fail -O https://huggingface.co/nomic-ai/nomic-embed-text-v2-moe-GGUF/resolve/ffbcf4c99e5d617dda10ec8c0e9f75754b0cbb80/nomic-embed-text-v2-moe.Q8_0.gguf
curl -L --fail -O https://huggingface.co/mradermacher/granite-embedding-english-r2-GGUF/resolve/0b0294d75be1ecfaea0ed5464b7c1cd3e2c15538/granite-embedding-english-r2.Q8_0.gguf
sha256sum Qwen3-Embedding-0.6B-Q8_0.gguf nomic-embed-text-v2-moe.Q8_0.gguf granite-embedding-english-r2.Q8_0.gguf
cd -
```

Expected: the SHA-256 values of the optional table. Status: not yet run. The two Ollama tags of the optional table are fetched in Task 14, Step 2.

- [ ] **Step 2: Download SciFact and freeze it**

A downloaded archive is untrusted data. Keep it in a directory of its own, unpack it with the standard library and run nothing from it.

```bash
mkdir configs/local/embedding-models/scifact-download
curl -L --fail -o configs/local/embedding-models/scifact-download/scifact.zip https://public.ukp.informatik.tu-darmstadt.de/thakur/BEIR/datasets/scifact.zip
python -I -m zipfile -e configs/local/embedding-models/scifact-download/scifact.zip configs/local/embedding-models/scifact-raw
python -m llm_eval.experiments.embedding_models.prepare --beir configs/local/embedding-models/scifact-raw/scifact --split test \
  --id scifact-test \
  --license "CC BY 4.0 (claims) and ODC-By 1.0 (abstracts), as the publisher states; other listings name other licences" \
  --origin "BEIR scifact.zip from public.ukp.informatik.tu-darmstadt.de, fetched YYYY-MM-DD" \
  --output configs/local/embedding-models/scifact-test
```

Expected: the archive has 2,816,079 bytes, and the helper prints a line that ends with `suite.json: 5183 passages, 300 queries, 809 queries without a relevant passage left out` (the 809 are the training queries, which the test split does not judge). Replace `YYYY-MM-DD` with the date of the download. Status: not yet run. The helper is tested on small directories in both layouts; it has not read SciFact. The counts come from the dataset's description.

- [ ] **Step 3: Download the legal set and freeze it (if decision 2 chooses LegalSummarization)**

```bash
mkdir -p configs/local/embedding-models/legal-raw/qrels
curl -L --fail -o configs/local/embedding-models/legal-raw/corpus.jsonl https://huggingface.co/datasets/mteb/legal_summarization/resolve/3bb1a05c66872889662af04c5691c14489cebd72/corpus.jsonl
curl -L --fail -o configs/local/embedding-models/legal-raw/queries.jsonl https://huggingface.co/datasets/mteb/legal_summarization/resolve/3bb1a05c66872889662af04c5691c14489cebd72/queries.jsonl
curl -L --fail -o configs/local/embedding-models/legal-raw/qrels/test.jsonl https://huggingface.co/datasets/mteb/legal_summarization/resolve/3bb1a05c66872889662af04c5691c14489cebd72/qrels/test.jsonl
sha256sum configs/local/embedding-models/legal-raw/corpus.jsonl configs/local/embedding-models/legal-raw/queries.jsonl
python -m llm_eval.experiments.embedding_models.prepare --beir configs/local/embedding-models/legal-raw --split test \
  --id legal-summarization-test --license "Apache-2.0, as the dataset card states" \
  --origin "mteb/legal_summarization at 3bb1a05c on Hugging Face, fetched YYYY-MM-DD" \
  --output configs/local/embedding-models/legal-summarization-test
```

Expected: the two hashes of Task 12, and a line that ends with `suite.json: 438 passages, 284 queries, 0 queries without a relevant passage left out`. Status: not yet run. The judgments of this set are in JSON lines with scores such as `1.0`; Task 8 tests that form.

### Task 14: Serve one model file and complete its cases

- [ ] **Step 1: Copy the example campaign, inventory and cases**

```bash
cp configs/examples/embedding-models/raider-windows/campaign.json configs/examples/embedding-models/raider-windows/inventory.json configs/local/embedding-models/
cp experiments/embedding-models/cases/*.example.json configs/local/embedding-models/
```

A case names one suite, so a model that is measured on three suites needs three copies of its case. Give each copy its own `id` (for example `ollama-nomic-embed-text-scifact`) and set `parameters.suite` to the path of the suite relative to `configs/local/embedding-models/`, where the copies are: `../../../experiments/embedding-models/workloads/original-v1.json` for the original suite, or `scifact-test/suite.json` for the suite of Task 13. In the campaign, list the file names of the copies under `cases` in place of the aliases. The inventory sets `hardware_profile` and `os_id` of every job, so a case keeps the values it has.

The examples run nomic-embed-text v1.5 on all three servers and the other four models on Ollama only. For each other model that decision 4 runs on LM Studio or KoboldCpp, copy its Ollama case and change `id`, `identity.harness` and `config.platform` (both `lmstudio`, or both `koboldcpp`), `config.protocol` (`openai`), `config.endpoint`, `config.served_model`, `config.backend_version` and `config.placement_notes`, as Steps 3 and 4 give them. Nothing refuses a copy that still names Ollama in the last two. The nomic-embed-text v1.5 cases of those two servers show the result.

A model of the optional table that the owner approved needs a case of its own. Copy an Ollama case and set these values, checking each one against the model's card:

| Model | `identity.model` and `config.model_id` | `dimensions` | `query_prefix` | `document_prefix` | `context_tokens` |
|---|---|---:|---|---|---:|
| Qwen3-Embedding-0.6B | `qwen3-embedding-0.6b` | 1024 | `Instruct: TASK\nQuery:` | empty | 8192 |
| nomic-embed-text v2 MoE | `nomic-embed-text-v2-moe` | 768 | `search_query: ` | `search_document: ` | 512 |
| Granite Embedding English R2 | `granite-embedding-english-r2` | 768 | empty | empty | 8192 |
| EmbeddingGemma 300m, Ollama tag | `embeddinggemma-300m` | 768 | `task: search result \| query: ` | `title: none \| text: ` | 2048 |

In the Qwen3 prefix, `\n` is the JSON escape of a line break, and `TASK` is one sentence that describes the retrieval task, as the examples of the card show (for SciFact, for example, `Given a scientific claim, retrieve documents that support or refute the claim`). The Qwen3 card also ends every input with an end-of-text token, and the experiment has no setting for text after an input: find out whether the server adds that token, and state the answer beside the score. The EmbeddingGemma 300m case serves the Ollama tag, so its `served_model` is the tag and its `model_sha256` is the SHA-256 that `"$OLLAMA" show --modelfile TAG` names in its `FROM` line (Step 2). Status: none of these four models has been loaded on any server.

- [ ] **Step 2: Serve a file with the second Ollama**

Start the pinned Ollama (0.40.21, installed under `.platforms/windows-11-native/ollama/runtime/`) in a terminal of its own. It writes its log to `ollama-serve.log`, which Task 15 reads; Ctrl+C in this terminal stops it:

```bash
OLLAMA_HOST=127.0.0.1:11435 OLLAMA_MODELS="$PWD/configs/local/embedding-models/ollama-store" OLLAMA_NUM_PARALLEL=1 \
  OLLAMA_MAX_LOADED_MODELS=1 OLLAMA_NO_CLOUD=1 .platforms/windows-11-native/ollama/runtime/ollama.exe serve \
  > configs/local/embedding-models/ollama-serve.log 2>&1
```

Give every other command for this server in a second terminal, with its address and the pinned client. A bare `ollama` is the owner's tray installation, which talks to the owner's server on port 11434.

```bash
export OLLAMA_HOST=127.0.0.1:11435
OLLAMA=.platforms/windows-11-native/ollama/runtime/ollama.exe
curl -s http://127.0.0.1:11435/api/version
netstat -ano | grep -E '127.0.0.1:11435 .*LISTENING'
```

When the version answers, the last column of the `netstat` line is the Windows process id of the server: keep it for Task 17. Then create a model from each file. A Modelfile holds one line, `FROM` and the absolute path of the file in the `C:/...` form:

```bash
printf 'FROM %s\n' "$(pwd -W)/configs/local/embedding-models/models/nomic-embed-text-v1.5.Q8_0.gguf" > configs/local/embedding-models/Modelfile
"$OLLAMA" create nomic-embed-text-v1.5-q8 -f configs/local/embedding-models/Modelfile
```

Ollama loads a model at its first request. Send one with the context length of the case, as the job's own requests do (`num_ctx` and `num_batch` both equal `context_tokens`), and see where the model runs:

```bash
curl -s -o configs/local/embedding-models/first-reply.json -w '%{http_code}\n' http://127.0.0.1:11435/api/embed \
  -d '{"model": "nomic-embed-text-v1.5-q8", "input": ["probe"], "truncate": false, "options": {"num_ctx": 2048, "num_batch": 2048}}'
"$OLLAMA" ps
```

Expected: `curl` prints `200`. Another status means that the model did not load or did not embed: `configs/local/embedding-models/first-reply.json` holds Ollama's reason, which its log does not record, and `ollama-serve.log` holds the messages of the load.

In the case: `served_model` is the name given to `create`, `endpoint` is `http://127.0.0.1:11435/api/embed`, `backend_version` is `ollama 0.40.21`, and `placement_notes` states what `ps` showed (for example `100% GPU`) together with the context length. An Ollama tag of the optional table is fetched into the same store with `"$OLLAMA" pull TAG`. If `create` fails, first check that the path in the Modelfile exists. A model that this Ollama cannot load fails at `create` or at the first request: write down the error that `create` prints or that `first-reply.json` holds, and continue with Step 5 of Task 15. Status: the live check used these environment variables, `ollama create` from a Modelfile with a `C:/...` path and `/api/embed` for nomic-embed-text v1.5 at Q4_K_M, started from a script, with the server's output in a file. The shell forms above, `ps`, `pull` and the other models have not been run.

- [ ] **Step 3: Serve a file with KoboldCpp**

Start KoboldCpp in a terminal of its own. It writes its log to `koboldcpp-serve.log`:

```bash
.platforms/windows-11-native/koboldcpp/runtime/koboldcpp.exe --embeddingsmodel configs/local/embedding-models/models/nomic-embed-text-v1.5.Q8_0.gguf \
  --embeddingsgpu --embeddingsmaxctx 2048 --port 5011 --host 127.0.0.1 --skiplauncher --quiet > configs/local/embedding-models/koboldcpp-serve.log 2>&1
```

The server is ready when `curl -s http://127.0.0.1:5011/api/extra/version` answers. If it does not answer, or the process ends, `koboldcpp-serve.log` holds the messages of the load and the reason it failed. It serves one embedding model: stop it with Ctrl+C in its terminal, and start it again for the next file. `--embeddingsmaxctx` is the `context_tokens` of the case. In the case: `platform` is `koboldcpp`, `protocol` is `openai`, `endpoint` is `http://127.0.0.1:5011/v1/embeddings`, `served_model` is the file name without `.gguf`, `backend_version` is `koboldcpp` and the version that `/api/extra/version` reports (`koboldcpp 1.125.1`), and `placement_notes` states the request and what the log shows, which `grep offloaded configs/local/embedding-models/koboldcpp-serve.log` prints: for example `Requested the GPU for the embedding model (--embeddingsgpu), context 2048; the log shows offloaded 13/13 layers to GPU.` Without `--embeddingsgpu` the model runs on the CPU.

Each start unpacks KoboldCpp, about 1 GiB, into a folder `_MEI...` of the temporary directory, and a stop that is forced leaves the folder there. After each stop, list the folders that hold KoboldCpp:

```bash
for d in "$(cygpath -u "$LOCALAPPDATA")"/Temp/_MEI*; do [ -f "$d/koboldcpp.py" ] && ls -ld "$d"; done
```

Delete each one that was created after Part B started, by its full path, once no KoboldCpp runs. Status: the live check used these arguments for nomic-embed-text v1.5 at Q4_K_M with a context of 2,048, with the output in a file, and the log showed `offloaded 13/13 layers to GPU`. It left five such folders behind, 5.1 GiB, which were deleted afterwards. Other models have not been run.

- [ ] **Step 4: Serve a file with LM Studio**

Use the repository's LM Studio supervisor. It imports the file by hard link, waits until LM Studio lists it, loads it under the given identifier and starts the server on the loopback address. It refuses to start while an LM Studio server is running: if the owner's server runs, ask before stopping it.

```bash
python -m llm_eval.lmstudio serve --lms "$HOME/.lmstudio/bin/lms.exe" \
  --model-file "$PWD/configs/local/embedding-models/models/nomic-embed-text-v1.5.Q8_0.gguf" --artifact-id 3e24342164b3 \
  --identifier nomic-embed-text-v1.5-q8 --port 1234 --context-length 2048 --gpu max --import-mode hard-link \
  --expected-version 0.4.29+2 --state configs/local/embedding-models/lmstudio-state.json
```

The command keeps running until it is stopped. Afterwards release what it started:

```bash
python -m llm_eval.lmstudio cleanup --lms "$HOME/.lmstudio/bin/lms.exe" --state configs/local/embedding-models/lmstudio-state.json
```

In the case: `platform` is `lmstudio`, `protocol` is `openai`, `endpoint` is `http://127.0.0.1:1234/v1/embeddings`, `served_model` is the identifier, `backend_version` is `lmstudio 0.4.29+2`, and `placement_notes` states the request, for example `Requested every layer on the GPU (--gpu max), context 2048.` `--expected-version` is the version that `.platforms/windows-11-native/lmstudio/state.json` records: the supervisor refuses a running LM Studio of another version, as the launcher of the published runs does. `--artifact-id` is the first twelve characters of the file's SHA-256; the import goes to `~/.lmstudio/models/llm-eval/` under that id. Status: the supervisor is the launcher of the published LM Studio runs, which used chat models; it has not been run with an embedding model. The live check loaded the model LM Studio ships with `lms load KEY --identifier NAME --context-length 2048 --gpu max -y` and `lms server start --port 1234`. The supervisor adds `--parallel 1 --exact` to `lms load`.

If LM Studio refuses those for an embedding model, or lists the imported file as a chat model, run the steps by hand and write down what happened. Import into the folder the supervisor uses, with the first twelve characters of the SHA-256 as `ID`, and try the import with `--dry-run` first:

```bash
LMS="$HOME/.lmstudio/bin/lms.exe"
"$LMS" import "$PWD/configs/local/embedding-models/models/FILE.gguf" --user-repo llm-eval/ID --hard-link --yes --dry-run
"$LMS" import "$PWD/configs/local/embedding-models/models/FILE.gguf" --user-repo llm-eval/ID --hard-link --yes
"$LMS" ls
"$LMS" load KEY --identifier NAME --context-length 2048 --gpu max -y
"$LMS" server start --port 1234
```

Without `--user-repo` the command looks the file up on Hugging Face or asks where to file it, and without `--hard-link` or `--copy` it moves the file. Afterwards release by hand what these steps started: `"$LMS" unload NAME`, and `"$LMS" server stop` if the server was not running before.

- [ ] **Step 5: Complete every case**

- `model_sha256` is the SHA-256 of the GGUF file and `model_revision` the revision of its repository (Task 12). `quantization` is `Q8_0`.
- `embedding.dimensions`, `query_prefix` and `document_prefix` follow the card of the exact model: check them again.
- `hardware_attestation` states what Task 12 recorded.
- Where the MTEB results repository has a score for the same model and dataset, state it in the case before the run: `"published": {"ndcg_at_10": VALUE, "citation": "ADDRESS, read YYYY-MM-DD"}`. The file is `https://raw.githubusercontent.com/embeddings-benchmark/results/main/results/ORGANIZATION__MODEL/REVISION/TASK.json`, the task names are `SciFact` and `LegalSummarization`, and the value is `scores.test[0].ndcg_at_10`. Reading that page saves no file. Leave `published` out where no score exists; do not use the score of another model version.
- No `REPLACE_WITH_...` text may remain. `plan` accepts these placeholders: one in the six pinned fields fails the job only when it runs, and one in `hardware_attestation` is never refused. Delete the copied cases that no campaign lists, then check, and plan every campaign before running it:

```bash
grep -n 'REPLACE_WITH_' configs/local/embedding-models/*.json
python -m llm_eval plan --campaign configs/local/embedding-models/campaign.json
```

Expected: `grep` prints nothing, and the plan has one job for each case and `"status": "planned"`. Status: the example campaigns plan as shipped (Task 9 tests it); a completed local campaign has not been planned.

### Task 15: Measure

- [ ] **Step 1: Compare the three servers on the original suite**

Run nomic-embed-text v1.5 on Ollama, LM Studio and KoboldCpp against the original suite. Expected: the same nDCG@10 on all three, to four decimals. The live check found 0.9334 on each server for the Q4_K_M file; the Q8_0 file can differ from that, but not between servers. If the servers disagree, find the reason before measuring anything else.

- [ ] **Step 2: Find the input cap of each model and dataset on Ollama first**

Ollama answers an input that does not fit with an error, so it is the reference. Run the case without `embedding.max_input_chars`. If the job fails with `FirstRequestFailed`, read the last line of its `worker.log`, in the job's attempt directory under `results/CAMPAIGN/experiments/RUN/jobs/JOB/`. `Backend HTTP status 400` there means that the input does not fit the context: set the cap to three times `context_tokens` and run again. Another cause, such as status 404 for a model name that Ollama does not know, has to be fixed first.

The first request covers the longest input by characters, so a pass can still fail at a shorter input with many tokens. The job then goes on, and `worker.log` has a line such as `Pass 2 of 4, passages 161 to 176 of 5183: RuntimeError: Backend HTTP status 400; redirects are not followed`. An input that does not fit fails at the same batch in every pass: lower the cap by a tenth and run again. A failure at a different batch in each pass has another cause, such as the limit of Step 4; a lower cap does not fix it. Use the cap that works on the other servers too, and report it.

If Ollama cannot load the model, find the cap on KoboldCpp in the same way: it answers an input that does not fit with an empty vector, which the message names as `Returned vector length differs`, and its log has a line that starts with `embeddingstype_generate: number of tokens in an input`. LM Studio cuts such an input without an error. Publish an LM Studio score only for a model, context length and cap that passed on Ollama or KoboldCpp, and mark any other LM Studio score as unchecked for truncation.

The longest SciFact passage has 10,127 characters by the statistics of the dataset, which this plan did not check: a context of 8,192 tokens should need no cap, nomic-embed-text v1.5 (2,048 tokens) about 6,000 characters, and LFM2.5-Embedding-350M (512 tokens) about 1,500 characters, which cuts many passages. The report counts the cut passages. Status: three characters for each token held for the test passages of the live check (9,000 characters were 2,007 tokens); it has not been tried on SciFact.

- [ ] **Step 3: Run the campaigns**

```bash
python -m llm_eval run --campaign configs/local/embedding-models/campaign.json
python -m llm_eval status --campaign-dir results/CAMPAIGN
```

One campaign can hold every Ollama case, because Ollama loads each model on request. KoboldCpp and LM Studio serve one file at a time: use one campaign for each file there. Do not open the files of a running campaign; read them when it has ended. A job's `worker.log` has a line for each error: the check that stopped the job, each failed batch, and each failed query of a pass whose passages were all embedded. A job that the campaign blocks before it starts, for example on battery power or with changed tracked files, has no `worker.log`; Task 12, Step 2 checks both. Each job runs one warmup pass and three measured passes. Expect minutes for a SciFact job: the live check embedded 109 to 227 short passages a second, SciFact has 5,183 longer ones, and ranking adds 2 to 6 minutes outside the timers. Measure the first job before estimating the rest. Status: `execute` ran against all three live servers in the live check, called from a script; a campaign with a live server has not been run.

- [ ] **Step 4: Watch for the known Windows limit of Ollama**

Ollama on Windows leaves about three sockets in `TIME_WAIT` for each embedded input. No request failed in the live check (20,732 inputs), but [Ollama issue 18392](https://github.com/ollama/ollama/issues/18392) reports failures that name `connectex` under such a load. The reason is in the body of the reply, which the client does not keep, and Ollama's log records a failed request only by its status (`| 400 |`). If passes fail at different batches, run the job again and count the sockets in `TIME_WAIT` while its passes run:

```bash
netstat -an | grep -c TIME_WAIT
```

A count near 16,400, the size of the Windows dynamic port range on this machine, points to this limit: report it. Do not change the Windows port range without asking the owner.

- [ ] **Step 5: Keep at least five models**

A server that cannot load a model is a result: record the model, the server and the error line for the notes. If fewer than five models have a result on at least one server, measure a backup that the owner approved in Task 12: fetch it (Task 13, Step 1) and write its case from the table of Task 14, Step 1.

### Task 16: Publish

- [ ] **Step 1: Check every report without publishing**

Follow [docs/RESULTS.md](../../RESULTS.md). For each campaign:

```bash
python -m llm_eval publish-results --input results/CAMPAIGN/experiments/RUN/report --dry-run
```

- [ ] **Step 2: Publish one report and make its pull request a draft**

```bash
GH_TOKEN="$(gh auth token)" python -m llm_eval publish-results --input results/CAMPAIGN/experiments/RUN/report
gh pr ready NUMBER --undo
```

`publish-results` pushes the branch `results/embedding-models/PUBLICATION_ID` and opens the pull request itself. For a complete run the pull request is ready for review, so make it a draft at once: the other campaigns, the notes and the check of the figures are still to come.

- [ ] **Step 3: Add the other reports to the same branch**

The publisher works in a temporary worktree that it removes, so take the branch into a worktree of your own. `index-results` writes into the checkout that `--project-root` names; without it, it would rewrite the index of the main checkout.

```bash
git fetch origin results/embedding-models/PUBLICATION_ID
git worktree add -b embedding-results configs/local/wt/embedding-results origin/results/embedding-models/PUBLICATION_ID
cd configs/local/wt/embedding-results
cp -r ../../../../results/CAMPAIGN2/experiments/RUN2/report/bundle/. .
python -m llm_eval index-results --project-root .
git add README.md catalog diagrams docs
git commit -m "Add the other embedding campaigns to the results"
python -m llm_eval verify-results --project-root .
git push origin HEAD:refs/heads/results/embedding-models/PUBLICATION_ID
```

`verify-results` checks the bundles of the committed tree, so it runs after the commit and before the push. Copy the bundle of each other campaign in the same way before `index-results`. If a model of the optional table was measured, add its entry to `models` in `catalog/model-origins.json` of this worktree first, so that the index shows its origin instead of "not recorded":

```json
"qwen3-embedding-0.6b": {"developer": "Alibaba (Qwen)", "bases": ["Alibaba (Qwen)"], "source": "https://huggingface.co/Qwen/Qwen3-Embedding-0.6B", "note": "Embedding model built on Qwen3-0.6B-Base, by its model card"},
"nomic-embed-text-v2-moe": {"developer": "Nomic AI", "bases": ["Meta"], "source": "https://huggingface.co/nomic-ai/nomic-embed-text-v2-moe", "note": "Embedding model built on XLM-RoBERTa base, by its model card"},
"granite-embedding-english-r2": {"developer": "IBM", "source": "https://huggingface.co/ibm-granite/granite-embedding-english-r2", "note": "Embedding model; an encoder of the ModernBERT architecture that IBM pretrained, by its model card"},
"embeddinggemma-300m": {"developer": "Google", "bases": ["Google"], "source": "https://huggingface.co/google/embeddinggemma-300m", "note": "Embedding model built on Gemma 3, by its model card"}
```

The Qwen3 entry makes the index flag a model that is not a US model. Status: this sequence published the categorization results of 2026-12-02 with two bundles in one pull request; it has not been run for this experiment.

- [ ] **Step 4: Write the field notes**

In the worktree of Step 3, add a dated section to `docs/results/README.md`, under "Historical run notes by hardware configuration", as the earlier runs have: the servers and versions, the file and hash of each model, the datasets with their licences, the caps and the counts of cut passages, the queries scored out of the queries planned, the difference from each published score with the reasons a difference is expected (8-bit files, a character cap, other library versions), every model a server could not load, and the programs that ran beside the measurement. Beside the Granite and Nemotron results, state that the files are community conversions that nobody compared with the original weights, and mark each LM Studio score that Task 15, Step 2 could not check for truncation. State each speed with its request scope: indexing in batches of 16, queries alone. Commit and push as in Step 3.

- [ ] **Step 5: Have the figures recomputed independently, then mark the pull request ready**

A second reader recomputes every figure of the notes from the raw records of the bundles, without the notes' own arithmetic. Correct the notes, push, read the checks of the pull request once, and mark it ready when they pass. The owner merges.

### Task 17: Clean up

- [ ] **Step 1: Stop what Part B started, and only that**

Stop the second Ollama and KoboldCpp with Ctrl+C in their terminals. If one does not stop, end it by the Windows process id that `netstat -ano` shows for its port (11435 or 5011), never by its name: the owner's Ollama is also `ollama.exe`. Git Bash rewrites a switch such as `/PID` into a path, so double the slashes:

```bash
netstat -ano | grep -E '127.0.0.1:(11435|5011) .*LISTENING'
taskkill //PID N //T //F
```

Run the LM Studio cleanup command of Task 14, or the `unload` and `server stop` commands of its steps by hand. Never stop the Ollama tray application.

- [ ] **Step 2: Delete the downloads and the imports**

Delete `configs/local/embedding-models/models`, `configs/local/embedding-models/ollama-store`, the downloaded archives and unpacked datasets, and the KoboldCpp folders of Task 14, Step 3 that are still there. Delete the LM Studio imports of Part B: the folders `~/.lmstudio/models/llm-eval/ID`, one for each file served there, where `ID` is the first twelve characters of its SHA-256. List them before you delete them, and leave any other folder under `llm-eval/` alone: it belongs to another run. Remove the worktree of Task 16 once the owner has merged the pull request. Delete the server logs and `first-reply.json` of Task 14 once the notes are published. Keep the frozen suites only if the owner wants to repeat the run. Report what was deleted and how much space it freed.

- [ ] **Step 3: Restore LM Studio**

If LM Studio did not run at Task 12, quit it (its tray icon, Quit) and check with `tasklist | grep -i "LM Studio"` that it is gone; an `lms` command would start it again. If it ran, bring its server and its loaded models back to the state that Task 12 recorded, and check with `lms server status` and `lms ps`.

## Validation evidence

Checked on 2026-12-05 on Windows 11 (Git Bash) with Python 3.12.10, in the project's virtual environment. The pull request that adds this document holds documents only, so its checks do not run the code in the blocks above. The evidence for that code is this:

- **The prototype.** Part A was first written test first in a worktree of its own. Every file block of this plan is the text of that prototype. A script built the plan from it and checked that the instructions, applied to `main` at `67b4a1b`, give exactly the 45 files the prototype adds or changes.
- **The plan, executed.** A second script read this Markdown file, applied the 61 file instructions of Part A to a new worktree of `main` at `67b4a1b`, and ran the 35 `Run:` blocks in Git Bash, with `PYTHONPATH` and the long-path setting of "How to read a step" exported. Every command ended with the exit status of its Expected line, and every string after "The output contains" was in its output. The working tree was clean after each of the ten commits.
- **No task leaves the repository broken.** After each of the ten commits, the 30 other test modules passed, 736 tests each time. These are all modules except the experiment's own and the three slowest (`test_legal_publication`, `test_legal_workflow`, `test_legal_routing`), which ran with the whole suite.
- **The whole suite** (Task 11, Step 1) on the finished tree: `Ran 975 tests`, `OK (skipped=5)`, in 436 seconds. `main` at `67b4a1b` has 944 tests, and this plan adds 31.
- **The fixture campaign** (Task 11, Step 2) succeeded and printed the report row that the step states.
- **The result is the prototype.** The committed file tree after Task 10 has the git tree id `3c3b91c952a4c27b65298763f80e7d569925499d`, which is also the tree id of the prototype.
- **A temporary directory with a short name.** The Windows runners of CI have a temporary directory with an 8.3 name. With `TEMP` and `TMP` set to such a path, the four test modules of Task 10, Step 4 passed: `Ran 71 tests`, `OK`.
- **Linux.** A clone of the finished tree in Ubuntu 26.04 LTS under WSL2 with Python 3.12.16: the four test modules of Task 10, Step 4 passed, 71 tests in all. With Python 3.14.4 and none of the project's optional packages installed, 30 of the 31 tests of the experiment passed; the remaining one draws the report chart and needs `matplotlib`.

**Not checked:** Python 3.11 and 3.13; the whole test suite on Linux; the GitHub workflows, which run only when the code is pushed; everything in Part B. The checks of the pull request in Task 11 are the first run on Python 3.11 and 3.13 and the first whole test suite on Linux: read them before you mark it ready.

## Open decisions

Part A needs none of these. Part B needs the first. Decisions 2, 3 and 5 are downloads too, so each of them applies only after the owner approves its files by name, source and size. Decisions 4 and 6 have a recommendation that applies if the owner says nothing else. The spec gives the reasons.

1. **Downloads.** The five model files (2.33 GiB) and `scifact.zip` (2,816,079 bytes), as listed in Task 12. Nothing is downloaded before the owner approves it.
2. **Legal dataset.** Recommended: LegalSummarization (438 passages, 284 queries, Apache-2.0, about 0.35 MB).
3. **A reference model that is not a US model.** Recommended: measure Qwen3-Embedding-0.6B (639,150,592 bytes) as a reference point; its origin entry (Task 16, Step 3) makes the results index flag it.
4. **Servers for each model.** Recommended: every model on every server that loads it.
5. **Backups.** If a model loads on no server: nomic-embed-text v2 MoE, Granite Embedding English R2, or EmbeddingGemma 300m through its Ollama tag, so that at least five models have a result. If Ollama cannot load the EmbeddingGemma 2 file, its own Ollama build (tag `embeddinggemma-2:270m-q8_0-text`, about 304 MB) can stand in on Ollama, but its scores are not compared with those of the file on the other servers.
6. **Later arms.** A CPU arm (`num_gpu: 0`), WSL2 and native Ubuntu are left for later runs.
