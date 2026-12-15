# Embedding models

[Top 5 model and server combinations by hardware and OS](../../docs/RANKINGS.md#embedding-models)

Measure how well a local embedding model finds the right passage for a query, and how fast it embeds. A case evaluates one model through Ollama's `/api/embed` endpoint or an OpenAI-compatible `/v1/embeddings` endpoint such as that of LM Studio, KoboldCpp, llama.cpp or ik_llama.cpp. The job embeds every passage of a frozen suite, embeds every query alone, ranks the passages by cosine similarity and scores each ranking against the suite's relevance judgments.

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
| `config.context_tokens` | The context length the model is loaded with. Ollama receives it as `num_ctx` and `num_batch` in every request. On the other servers it records what the operator loaded. |
| `config.request_options` | Extra request fields, such as `keep_alive`. For Ollama, `options` may hold server options such as `num_gpu` (0 for a CPU run). The fields the benchmark sets itself are refused: `model`, `input`, `truncate`, `dimensions`, `encoding_format`, `prompt`, `stream`, and the Ollama options `num_ctx` and `num_batch`. |
| `published` | Optional. `ndcg_at_10` and `citation` of a published score for the same model and dataset. `embedding-models-summary.json` gives the difference. |
| `repeats`, `warmups` | Measured and warmup passes, defaults 3 and 1. A pass embeds every passage and then every query. |

A passage is sent as its title, one space and its text (the BEIR convention), after the document prefix; a passage with a title and no text is sent as its title. The gold judgments never reach the request code.

## Truncated input and the wrong model

An embedding server can drop part of an input, or answer with another model, without an error. Either one changes the score silently, so a job checks both before it measures anything.

- **No truncation requested.** Every request sends `truncate: false`.
- **First request.** Before the first pass the job embeds the longest input as it will be sent. If the server does not embed it, the job fails with `FirstRequestFailed` and writes none of its own files. The message names the error, such as the HTTP status. The usual causes are a server that is not running, a model name the server does not know, a wrong `embedding.dimensions`, and an input longer than the loaded context.
- **Input probe.** The job then embeds the same input with text of another passage added after it, and then with that text added before it. If a vector does not change, the server dropped the added text, so it does not read the longest input whole either. The job fails with `InputsTruncated` and writes none of its own files. A server that rejects the longer input with an error has a loud limit; the report shows `refused`.
- **Model name.** When the reply names a model and the name differs from `config.served_model`, the job fails with `WrongModel` and writes none of its own files. The message names the model the server reported.
- **Where the message is.** A campaign records only the type of the error in the job's result. The job also prints the type and the message to standard error, which the campaign keeps in `worker.log` in the job's attempt directory, under `experiments/RUN/jobs/JOB/` of the campaign. A failed batch or query after the checks does not stop the job, and it prints a line of its own that starts with the pass, counting the warmup passes first, and then names the positions of the batch's passages in the suite, counted from 1, or the query id. A query that fails only because its pass could not embed every passage prints nothing more. On Ollama and KoboldCpp, an input that does not fit fails at the same batch in every pass.
- **Character cap.** `embedding.max_input_chars` makes over-long inputs fit. It cuts the end of the text in the client, so every server receives the same input, and the report states how many passages and queries were cut. As a starting point, allow three characters for each token of context: about 6,000 characters for a 2,048-token context.

The probe covers the longest input by characters. A shorter input with unusually many tokens for its length can still exceed the context. Ollama, KoboldCpp, llama.cpp and ik_llama.cpp fail such a request; LM Studio would cut it without an error. Run a model on one of those four with the same context length and cap before trusting an LM Studio result on a new dataset.

### What the pinned servers do

Ollama, LM Studio and KoboldCpp were measured on 2026-12-04 on native Windows 11 with one model file on all three servers: nomic-embed-text v1.5 at Q4_K_M, loaded with a 2,048-token context. KoboldCpp was measured that day at 1.125.1 and again on 2026-12-05 at 1.126, the pinned version, with the same file and the same checks. The two versions differ only in speed: every other row is the same, and they returned the same vectors (cosine 1.000000, no value more than 0.000001 apart).

llama.cpp and ik_llama.cpp were measured on 2026-12-15 with the Q8_0 file of the same model, also at a 2,048-token context, with `--embedding --pooling mean -b 2048 -ub 2048` (and `--attention non-causal` on ik_llama.cpp). Their last two rows come from that day's [published runs](../../docs/results/README.md#embedding-models-on-llamacpp-and-ik_llamacpp-windows-2026-12-15) and are not comparable with the Q4_K_M figures beside them; with the Q8_0 file the other three servers score 0.9271.

| Behaviour | Ollama 0.40.21, `/api/embed` | LM Studio 0.4.29+2, `/v1/embeddings` | KoboldCpp 1.126, `/v1/embeddings` | llama.cpp `1579b02`, `/v1/embeddings` | ik_llama.cpp `40d4ad0`, `/v1/embeddings` |
|---|---|---|---|---|---|
| Over-long input with `truncate: false` | HTTP 400 | Embeds the first 2,048 tokens, no error | HTTP 200 with an empty vector, which the client refuses | HTTP 500 | HTTP 500 |
| Over-long input without that field | Embeds the first 2,048 tokens | Embeds the first 2,048 tokens | Embeds the last 2,047 tokens | HTTP 500 | HTTP 500 |
| Request that names another model | HTTP 404 | Answers with the loaded model | Answers with the loaded model | Answers with the loaded model | Answers with the loaded model |
| Model name in the reply | The requested name | The identifier given at load | The model's file name without `.gguf` | The requested name | The requested name |
| Token counts | Sum over the inputs of a request | Always 0, recorded as unavailable | Sum over the inputs of a request | Sum over the inputs of a request | Sum over the inputs of a request |
| `dimensions` request field | Shortens the vector | Ignored | Ignored | Ignored | Ignored |
| Vector length | 1 | 1 | 1, printed with six decimals | 1 | 1 |
| A batch of 16 against one input at a time | Same vectors | Same vectors | Same vectors | Same vectors (batch of 4) | Same vectors (batch of 4) |
| Sockets left in `TIME_WAIT` for each embedded input | About 3.3 | One for each request | One for each request | Not measured | Not measured |
| Passages embedded per second (about 40 tokens each, batches of 16) | 170 to 192 | 208 to 227 | 133 to 144 (109 to 132 on 1.125.1) | 233 (Q8_0) | 191 (Q8_0) |
| nDCG@10 on the original suite | 0.9334 | 0.9334 | 0.9334 | 0.9271 (Q8_0) | 0.9132 (Q8_0) |

On 2026-12-04 the same text gave the same vector on Ollama, LM Studio and KoboldCpp (cosine 1.000000 between any two), with and without a prefix, so none of the three adds a prefix of its own.

Two settings matter on llama.cpp and ik_llama.cpp. Both embed an input in one physical batch and refuse one longer than `-ub`, so set `-b` and `-ub` to the context length. And both repeat the requested model name in the reply, so the `WrongModel` check cannot notice that another model is loaded: check the file the server was started with.

On the first run of Ollama and of each KoboldCpp version, three of the first eight requests (25 inputs in all) took 4 to 20 seconds each; a second run of the same server showed none. The warmup pass absorbs such stalls: keep `warmups` at 1 or more.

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
