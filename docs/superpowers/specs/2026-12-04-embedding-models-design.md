# Embedding models experiment: design

Date: 2026-12-04. Status: proposed, for review. Implementation plan: [2026-12-04-embedding-models.md](../plans/2026-12-04-embedding-models.md).

Nothing in this document is a published measurement. A figure marked "measured" comes from a local check on 2026-12-04, described under [Evidence](#evidence).

## Purpose

The repository has eight experiments. None measures an embedding model. This design adds a ninth, `embedding-models`, which answers two questions for one model on one server and one machine:

- Does the model rank a relevant passage first for a query?
- How fast does it embed passages and queries?

## Scope

In scope:

- Text embedding models served on the local machine by Ollama (`/api/embed`), LM Studio and KoboldCpp (`/v1/embeddings`).
- Retrieval quality on a frozen suite of passages, queries and relevance judgments.
- Indexing throughput and the time to embed one query.
- One model file compared across the three servers.

Out of scope. Each item can become a later mode or experiment:

- Rerankers, image or audio embeddings, sparse and multi-vector output.
- Vector databases, approximate search and chunking. Ranking is exact cosine similarity over every passage.
- The other MTEB task types (classification, clustering, semantic similarity).
- Servers other than the three pinned ones. The `openai` protocol can address any OpenAI-compatible `/v1/embeddings` endpoint, but no other server was checked.
- Hosted APIs. An endpoint must be a literal loopback address, as in the other local experiments.

## Decisions

| Topic | Decision | Reason |
|---|---|---|
| Plugin | A plugin of its own: id `embedding-models`, package `llm_eval.experiments.embedding_models`, one mode `retrieval`, benchmark name `embedding-retrieval-v1`, version 1. | The shared content runner is built for chat requests scored one answer at a time. Retrieval needs state across requests: every passage is embedded before a query can be ranked. |
| Data | A frozen suite: `suite.json` names `corpus.jsonl` and `queries.jsonl` with their SHA-256. A passage has `id`, optional `title`, `text`. A query has `id`, `category`, `text` and `relevant`, a map of passage id to a grade from 1 to 3. | The shape of BEIR and MTEB retrieval sets, so that public sets convert without loss. The planner hashes all three files into the job. |
| Limits | 2 to 20,000 passages, 1 to 5,000 queries, 64 MiB for each file, 100,000 characters for each text. | Vectors stay in memory and ranking is exact. The limits keep one job within minutes to hours on the reference machine. |
| Scores | nDCG@10 with the grade as gain and a log2(rank + 1) discount, Recall@1, @5 and @10, MRR@10, top-1 rate. Equal scores rank the larger passage id first. | These are `trec_eval`'s definitions, which BEIR and MTEB use, so a local nDCG@10 can be set beside a published one. |
| Denominator | Quality uses the first measured repetition of every planned query. A failed or absent query scores zero. | The rule of the other experiments: a later success never replaces a first failure. `pytrec_eval` leaves an unscored query out of the mean; the two agree for a complete run. |
| Protocols | `ollama` for `/api/embed`, `openai` for `/v1/embeddings`. Ollama is not addressed through its `/v1/embeddings` route. | That route forwards only `model`, `input` and `dimensions` (found in the server research, not measured), so the context length and `truncate` could not be set. |
| Truncation | Every request sends `truncate: false`. Ollama also receives `num_ctx` and `num_batch` equal to `config.context_tokens`. Over-long input is handled by the client: `embedding.max_input_chars` cuts the end of a passage or query before the prefix is added. | The three servers treat over-long input in three different ways, two of them silent (measured, see below). A cut made by the client is the same on every server and can be counted. |
| Checks before measuring | Three requests: the longest input alone, then with text added after it, then with text added before it. The job fails with `FirstRequestFailed`, `WrongModel` or `InputsTruncated` and writes none of its own files. The message goes to standard error, which a campaign keeps in the job's `worker.log`. | A server that cuts input, or answers with another model, changes the score without an error. LM Studio and KoboldCpp do both (measured). |
| Prefixes | A measured case must state `query_prefix` and `document_prefix`, even when empty. | A missing prefix lowers the score without an error. No pinned server adds one of its own (measured). |
| Vectors | The client scales every vector to unit length and records the smallest and largest length as returned. `embedding.output_dimensions` keeps the leading values (Matryoshka) in the client. | The `dimensions` request field shortens the vector on Ollama and is ignored by LM Studio and KoboldCpp (measured). |
| Arithmetic | Dot products use `math.fsum` in pure Python. | The same floating-point result on Python 3.11, 3.12 and 3.13, and no new dependency. `math.sumprod` is about twice as fast but gave a different result for 43 % of 5,183 products (measured), and Python 3.11 does not have it. |
| Timing | Client wall time of one request, from sending it to the parsed reply. Indexing sends batches of `embedding.batch_size` passages (default 16). A query is sent alone. Ranking and scoring run after the timer stops. | Query latency then means one query. Throughput is passages, and tokens where the server counts them, over the summed batch times of the completed measured passes. |
| Passes | A pass embeds every passage and then every query. Defaults: one warmup pass and three measured passes. | Each measured pass gives one throughput sample and one latency sample for each query. The warmup pass absorbs first-run stalls (measured on Ollama and KoboldCpp). |
| Fixture | A hashed bag-of-words embedder inside the process. It records no time and no token count. | The pipeline can be tested without a model. Its scores describe the software only. |
| Public datasets | Not in the repository. A helper converts a BEIR-layout directory, supplied by the operator, into a frozen suite. The operator states the licence and the origin. | Licences of public sets differ and some forbid redistribution. The helper downloads nothing. |
| Results index | `GENERIC_RANKING = False`. The index line reads "nDCG@10 … on N queries, recall@10 …, N passages/s indexed". | A retrieval score is not comparable with the generic ranking's pass rates. |

## The suite

The repository ships one suite, `experiments/embedding-models/workloads/original-v1.json`: 48 fictional passages and 24 queries under CC0. There are four queries in each of six categories: `lexical`, `paraphrase`, `hard-negative`, `numeric-detail`, `negation` and `multi-relevant`. Judgments are graded: 2 for a passage that answers the query, 1 for a partly relevant one. The suite is a contract check for the software. It is too small to rank models.

A passage is sent as its title, one space and its text (the BEIR convention), after the document prefix. Passage and query ids are 1 to 128 characters of letters, digits and `. _ : -`, and start with a letter or a digit. A dataset with other ids is refused when it is converted. A suite can set `ignore_identical_ids`, so that a query never retrieves the passage with its own id, as BEIR does by default and MTEB does for ArguAna.

The conversion helper reads `corpus.jsonl`, `queries.jsonl`, and `qrels/SPLIT.tsv` or `qrels/SPLIT.jsonl`. The second form is what the `mteb` datasets on Hugging Face ship; their scores are numbers such as `1.0`. It keeps every passage and each query with at least one relevant passage, and it reports the queries it left out.

## What the pinned servers do

Measured on 2026-12-04 on native Windows 11 with one model file on all three servers: nomic-embed-text v1.5 at Q4_K_M (84,106,624 bytes, SHA-256 `d4e38889…95ac`, the file Nomic AI publishes), loaded with a 2,048-token context.

| Behaviour | Ollama 0.40.21, `/api/embed` | LM Studio 0.4.29+2, `/v1/embeddings` | KoboldCpp 1.125.1, `/v1/embeddings` |
|---|---|---|---|
| Over-long input with `truncate: false` | HTTP 400 | Embeds the first 2,048 tokens, no error | HTTP 200 with an empty vector |
| Over-long input without that field | Embeds the first 2,048 tokens | Embeds the first 2,048 tokens | Embeds the last 2,047 tokens |
| Request that names another model | HTTP 404 | Answers with the loaded model | Answers with the loaded model |
| Model name in the reply | The requested name | The identifier given at load | The file name without `.gguf` |
| Token counts | Sum over the inputs | Always 0 | Sum over the inputs |
| `dimensions` request field | Shortens the vector | Ignored | Ignored |
| Vector length as returned | 1 | 1 | 1, printed with six decimals |
| Batch of 16 against single inputs | Same vectors | Same vectors | Same vectors |
| Passages a second (about 40 tokens each, batches of 16) | 170 to 192 | 208 to 227 | 109 to 132 |
| nDCG@10 on the original suite | 0.9334 | 0.9334 | 0.9334 |

The same text gave the same vector on all three servers: cosine 1.000000 between any two, with a largest difference in one value of 1.2e-7 between Ollama and LM Studio and 1.9e-5 for KoboldCpp, which prints six decimals.

The checks turn each silent behaviour into a failure before anything is written (measured on all three servers):

| Situation | Ollama | LM Studio | KoboldCpp |
|---|---|---|---|
| The case names a model the server does not serve | `FirstRequestFailed` (HTTP 404) | `WrongModel` | `WrongModel` |
| A passage of 12,000 characters, context of 2,048 tokens | `FirstRequestFailed` (HTTP 400) | `InputsTruncated` | `FirstRequestFailed` (empty vector) |
| The same with `max_input_chars: 6000` | Succeeds, one passage cut | Succeeds, one passage cut | Succeeds, one passage cut |

## Evidence written by a job

Each attempt writes `requests.jsonl`, `metadata.json` and `telemetry.json`.

- A request row holds the query id and category, the ten best passage ids with their scores, the scores of the query, the request time, the token count where the server gives one, and hashes of the prompt, the suite and the measurement settings.
- Metadata holds the planned queries, every indexing pass with its batch times, the three checks, the counts of cut passages and queries, the vector checks and the model provenance the operator declares.
- A failed batch or query records only the type of its error, and the job goes on. The job prints the type and the message of each failed batch, and of each failed query of a pass whose passages were all embedded, to standard error, which a campaign keeps in the job's `worker.log`, outside the exported evidence.
- Passage and query text is not exported. Gold judgments never reach the request code.

The report supplement `embedding-models-summary.json` gives the scores for all queries and for each category, the query latency (p50 and p95), the indexing throughput, the cut counts, the check results and, when a case states a published nDCG@10 with its citation, the difference from it.

## Models

The example campaigns hold seven jobs for five models. All five are US models by the rule in `catalog/model-origins.json`: the developer and the developer of every base model are headquartered in the United States.

| Model | Developer (base) | Dimensions | Context used | Query prefix / document prefix | GGUF file for the measurement | Bytes | SHA-256 (first 12) |
|---|---|---:|---:|---|---|---:|---|
| EmbeddingGemma 2 | Google (Gemma 4 architecture) | 768 | 8,192 | `task: search result \| query: ` / `title: none \| text: ` | `ggml-org/embeddinggemma-2-GGUF` at `6ea3e3a3`: `embeddinggemma-2-Q8_0.gguf` | 309,855,456 | `2188ac1deca4` |
| nomic-embed-text v1.5 | Nomic AI | 768 | 2,048 | `search_query: ` / `search_document: ` | `nomic-ai/nomic-embed-text-v1.5-GGUF` at `0188c9bf`: `nomic-embed-text-v1.5.Q8_0.gguf` | 146,146,432 | `3e24342164b3` |
| Granite Embedding 311M multilingual R2 | IBM | 768 | 8,192 | none / none | `mykor/granite-embedding-311m-multilingual-r2-GGUF` at `4413a1d4`: `granite-embedding-311M-multilingual-r2-Q8_0.gguf` | 347,018,080 | `960116d274ff` |
| LFM2.5-Embedding-350M | Liquid AI (LFM2.5-350M-Base) | 1,024 | 512 | `query: ` / `document: ` | `LiquidAI/LFM2.5-Embedding-350M-GGUF` at `a80de9c5`: `LFM2.5-Embedding-350M-Q8_0.gguf` | 379,216,640 | `6ec5f8e8750d` |
| llama-nemotron-embed-1b-v2 | NVIDIA (Llama 3.2 1B, Meta) | 2,048 | 8,192 | `query: ` / `passage: ` | `mykor/llama-nemotron-embed-1b-v2-GGUF` at `bf7c9832`: `llama-nemotron-embed-1B-v2-Q8_0.gguf` | 1,321,079,168 | `c152563d01ae` |

File names, sizes, hashes and revisions were read from the Hugging Face API on 2026-12-04. The five files total 2,503,315,776 bytes (2.33 GiB). No file has been downloaded. The Granite and Nemotron files are community conversions; nobody has compared their vectors with the original weights, and the field notes of a published run say so.

Dimensions, prefixes and context lengths follow each model's card, with two exceptions. nomic-embed-text v1.5 uses 2,048 tokens, the length its GGUF file records (the card gives 8,192). Granite Embedding 311M multilingual R2 uses 8,192, as the other long-context models here do (the card gives 32,768).

nomic-embed-text v1.5 runs on all three servers in the examples, because it is the oldest and best supported encoder here. The other architectures are new (`gemma-embedding2`, `lfm2`, ModernBERT, a bidirectional Llama), and whether each pinned server loads them is not known. [docs/MODEL_CANDIDATES.md](../../MODEL_CANDIDATES.md) will list the wider review, including the models that are not US models.

## Measurement stage

The software can be merged without a model. The measurement is a second stage with its own approval, because it downloads files.

1. **One file, three servers.** Each GGUF file is served by Ollama (through `ollama create` from the file, in a private store), LM Studio (`lms import --hard-link`, then `lms load` with an identifier and a context length) and KoboldCpp (`--embeddingsmodel`). The case records the SHA-256 of the file. A server that cannot load a file is reported as such for that model.
2. **Datasets.** The original suite first, as a cross-server check. Then SciFact (5,183 passages, 300 test queries), which has published scores, and one set from the legal domain. All stay outside the repository.
3. **Order.** For each dataset: nomic-embed-text v1.5 on Ollama first, because Ollama refuses over-long input with an error. The cap found there is used on the other servers and reported.
4. **Published scores.** Where the MTEB results repository has an nDCG@10 for the same model and dataset, the case states it and `embedding-models-summary.json` gives the difference. A difference is expected: the files are 8-bit quantizations, a character cap cuts more than a token limit would, and published runs use other library versions.
5. **Publication.** One results pull request, with field notes, after an independent recomputation of the figures.
6. **Cleanup.** Every downloaded file, private store and LM Studio import is deleted after the run.

## Risks and limits

- **The probe covers the longest input by characters.** A shorter input with many tokens for its length can still exceed the context. Ollama and KoboldCpp fail such a request. LM Studio would cut it without an error. Mitigation: run the same model, context and cap on Ollama or KoboldCpp first.
- **A character cap is cruder than a token limit.** Three characters for each token of context was safe for the test passages (9,000 characters were 2,007 tokens, measured). Dense text has more tokens for its length, and a cap that is safe for it cuts more of ordinary prose than the model requires.
- **Ollama on Windows leaves about 3.3 sockets in `TIME_WAIT` for each embedded input** (measured). In a run of 20,732 inputs at 182 inputs a second the count rose to about 16,400, the size of the Windows dynamic port range, and stayed between 16,000 and 20,000. No request failed. [Ollama issue 18392](https://github.com/ollama/ollama/issues/18392) reports failures that name `connectex` under such a load. If a pass fails, the remedies are WSL2 or Linux, another server, or a wider dynamic port range. The last one changes a system setting and is the owner's decision.
- **Ranking is pure Python.** One query over 5,183 passages took about 0.10 s at 768 dimensions and 0.27 s at 2,048 (measured). A SciFact job with four passes spends 2 to 6 minutes ranking, outside the timers. At the suite limits one pass would take about half an hour at 768 dimensions.
- **Provenance is declared, not attested.** The operator states the model file, its hash and the server version. The `WrongModel` check compares names only, and only when the server reports one.
- **Unverified pieces of the measurement stage.** `lms import` has run for chat models through the supervisor in earlier campaigns; it has not been run with an embedding model. `ollama create` from a GGUF file was run for nomic-embed-text v1.5 only. No model other than nomic-embed-text v1.5 has been loaded on any server.
- **Small suites give wide error bars.** The original suite has 24 queries. Sets with 50 queries only rank roughly. SciFact has 300.
- **LM Studio counts no tokens** for embeddings, so tokens a second is unavailable there.
- **Licences.** LFM2.5-Embedding-350M is under the LFM Open License, which limits commercial use above a revenue threshold. llama-nemotron-embed-1b-v2 is under the NVIDIA Open Model License with the Llama 3.2 Community License. SciFact's publisher states CC BY 4.0 for the claims and ODC-By 1.0 for the abstracts, while other listings of the same data name other licences. NFCorpus states academic use only.

## Decisions needed from the owner

Decisions 1, 2, 3 and 5 are downloads: each applies only after the owner approves its files by name, source and size. Decisions 4 and 6 have a recommendation that applies if the owner says nothing else.

1. **Downloads.** The five model files above (2.33 GiB) and `scifact.zip` (2,816,079 bytes) from the BEIR download server. Nothing is downloaded before this is approved.
2. **Legal dataset.** Recommended: LegalSummarization (438 passages, 284 queries, Apache-2.0, about 0.35 MB, published scores exist). Alternatives: LegalBenchCorporateLobbying (319 passages, 340 queries, CC BY 4.0; published scores are already near 0.9, so it separates models poorly) and AILAStatutes (82 passages, 50 queries, CC BY 4.0; too small to rank models).
3. **Reference models that are not US models.** Qwen3-Embedding-0.6B (official GGUF, Q8_0, 639,150,592 bytes) is the best known open embedding model. Measuring it gives the US models a reference point; the results index flags its origin. Recommended: include it.
4. **Servers for each model.** Recommended: every model on every server that loads it, which also records which server supports which architecture.
5. **Backups.** If a model loads on no server, measure a backup instead so that at least five models have results: nomic-embed-text v2 MoE (official, Q8_0, 512,225,120 bytes), Granite Embedding English R2 (community, Q8_0, 160,208,704 bytes), or EmbeddingGemma 300m through its Ollama tag (338 MB). If Ollama cannot load the EmbeddingGemma 2 file, its own Ollama build (tag `embeddinggemma-2:270m-q8_0-text`, about 304 MB) can stand in on Ollama, but its scores are not compared with those of the file on the other servers.
6. **Later arms.** A CPU arm (`num_gpu: 0`), WSL2 and native Ubuntu are left for later runs.

## Evidence

- **Prototype.** The design was built and tested as a local prototype before this document was written. The plan embeds its files. The prototype branch is not pushed.
- **Tests.** 31 tests in `tests/test_embedding_models.py`, with stub servers for both protocols. They need no model and no GPU. The plan records the result of the whole suite on the tree that the plan produces.
- **Live check.** A script started each pinned server with the nomic-embed-text v1.5 file that LM Studio ships: Ollama and KoboldCpp on private ports, LM Studio on its default port 1234. Nothing was downloaded. The script sent probe requests, ran the prototype and the guard cases, sent a load of 20,732 inputs to Ollama and 6,000 to each of the others, and then stopped the server it had started. The raw outputs are in a local scratch directory and are not part of the repository.
- **Arithmetic and ranking time.** A second script ranked 5,183 random unit vectors, the size of SciFact, against one random query, at 768 and at 2,048 dimensions, with the prototype's own functions on Python 3.12. `math.sumprod` and `math.fsum` gave different results for 43 % of the products at both sizes. One ranking took 0.10 s and 0.27 s, the median of five runs.
- **Research.** Server behaviour was first read from documentation and source, and then measured where this document says so. Model and dataset facts were read from model cards, the Hugging Face API and the publishers' pages on 2026-12-04; no dataset or model file was fetched.
