# Entity recognition experiment: design

Date: 2026-12-05. Status: proposed, for review. Implementation plan: [2026-12-05-entity-recognition.md](../plans/2026-12-05-entity-recognition.md). **Built on 2026-12-24** with changes that this page does not show: one output cap of 2,048 tokens for all example cases, names of the original suite that belong to nobody known, counts by type as a list, a table in the top five for each suite. The guide of the experiment says what holds.

Nothing in this document is a published measurement. No model has answered a request of this experiment yet. The fixture figures below come from canned replies, as described under [Evidence](#evidence).

## Purpose

The experiments of the repository cover hardware fit, offloading, routing decisions, legal tasks, summaries, categories, images, transcripts and embeddings. None asks a model to find the names in a text. This design adds `entity-recognition`, which answers three questions for one model on one server and one machine:

- Does the model find every mention of the declared entity types in a short text, and give each the right type?
- Does it keep to the text: no invented mentions, no undeclared types, and no instructions followed from inside the text?
- How fast does it answer?

## Scope

In scope:

- Flat named entity recognition in short texts, with a declared list of types, each with a description.
- A reply that lists each mention as the text writes it, with its type.
- Local models served by Ollama and LM Studio through the repository's chat adapters, one request for each text.

Out of scope. Each item can become a later mode or experiment:

- Character or token offsets. Mentions are compared by text and type, not by position.
- Nested entities. Mentions are compared as a flat multiset, and the helper reads flat BIO tags only.
- Entity linking and XBRL tagging (FiNER-139, FinTagging).
- Relations between entities and long documents.
- CoNLL-03. Its test set is reported as saturated relative to its label noise, and CoNLL-03 is reported as memorized by ChatGPT-class models, although which of its splits they saw is not established.
- Hosted APIs. An endpoint must be a literal loopback address, as in the other local experiments.

## Published benchmarks

A literature search on 2026-12-05 found four benchmarks for named entity recognition by language models: the UniversalNER benchmark, its zero-shot suite as reused by GNER, FiNER-139 and CleanCoNLL. The UniversalNER benchmark covers 43 datasets in nine domains and scores strict entity-level micro-F1. It is published under CC BY-NC 4.0 and redistributes only the CrossNER and MIT test sets. Its zero-shot suite has seven sets: CrossNER's AI, literature, music, politics and science domains, and MIT Movie and MIT Restaurant. The average F1 published on that suite:

| Model | Kind | Average F1 |
|---|---|---:|
| GNER-T5-xxl (11B) | Generative, weights released | 69.1 |
| GNER-LLaMA-7B | Generative, weights released | 66.1 |
| GLiNER-L | Encoder, weights released | 63.2 |
| GoLLIE-13B | Generative, weights released | 60.3 |
| UniNER-13B | Generative; the authors' Hugging Face organization lists only 7B weights | 55.6 |
| UniNER-7B | Generative, weights released | 53.4 |
| ChatGPT | Hosted service | 47.5 |

FiNER-ORD, financial news with three entity types, is the only financial set in the UniversalNER benchmark. FLaME (Georgia Tech, June 2025) scores it by F1 for open models: DeepSeek R1 0.807, Qwen 2 72B Instruct 0.748, Llama 3 70B Instruct 0.701 and Mistral 7B Instruct v0.3 0.526.

This design converts the seven sets of the zero-shot suite and FiNER-ORD. The UniversalNER and GNER papers count a mention as correct only when its span and its type both match; which F1 variant FLaME computes for FiNER-ORD is not established here. This design compares mention text and type without spans, so a local score can be set beside a published one only as a rough check.

## Decisions

| Topic | Decision | Reason |
|---|---|---|
| Plugin | A plugin of its own: id `entity-recognition`, package `llm_eval.experiments.entity_recognition`, one mode `extraction`, campaign phase `extract`, benchmark name `entity-recognition-SUITE_ID`, version 1. The request loop is `content_common.execute_tasks`. | Each text is one chat request scored on its own, the shape that the summarization and categorization experiments already have. The plugin adds only the suite, the prompt and the scorer. |
| Data | A frozen suite: `suite.json` declares the entity types with their descriptions and names `texts.jsonl` with its SHA-256. A text has an id, a category, the text and its gold mentions, each a text and a type, listed once for each time the mention occurs. | BIO-tagged sets and FiNER-ORD convert without losing a mention, and listing a mention once for each occurrence keeps repeated entities countable without offsets. The planner hashes both files into the job. |
| Limits | 1 to 50 types; 1 to 20,000 texts of at most 20,000 characters with at most 500 mentions each; 64 MiB for the record file. | They bound memory and keep a malformed file from stalling the planner. |
| Reply contract | One JSON object with exactly the key `entities`: a list of objects with exactly the keys `text` and `type`. `{"entities": []}` for a text without mentions. Prose, Markdown fences, other keys, offsets, duplicate keys, empty mentions and `NaN` are invalid. | With a fixed contract every reply is valid or invalid, and the count of invalid replies shows how well a model keeps the format. The model copies each mention as written; offsets would add a counting task to the extraction task. |
| Matching | A predicted mention is correct when its text, with surrounding whitespace removed and inner whitespace collapsed, and its type equal those of a gold mention. Case counts. Predicted and gold mentions are compared as multisets, so a gold mention matches at most once. | The closest rule to strict entity-level matching that needs no offsets. Two occurrences of one name in one text are interchangeable, and a repeated entity must be listed each time it occurs. |
| Scores | Micro-F1 with precision and recall as the primary score. Also macro-F1 over the declared types that have a gold or a predicted mention, a text-only F1 that ignores the type, per-type scores, texts extracted exactly, unsupported mentions (text not in the source) and mentions of undeclared types. | Micro-F1 is the published metric of the zero-shot suite. The text-only F1 separates finding a mention from typing it, and the unsupported count measures invention. |
| Undeclared types | A mention of a type that the suite does not declare is valid output and counts as a false positive. It lowers precision and micro-F1, but not macro-F1, which averages declared types only. | A model that invents a type has still kept the format; the error belongs in the score, not in the invalid count. |
| Invalid replies | A reply that breaks the contract gets `status: invalid` and fails the job's attempt. Its text's gold mentions stay false negatives. | The rule of the other content experiments, in their shared request loop. Changing it would change all of them (decision 5 below). |
| Denominator | Scores use the first measured reply to each planned text. A failed request, an invalid reply and a text with no reply predict nothing. The planned texts are recorded before the first request. | Within an attempt a later repetition never replaces the first reply, as in the other experiments, and an interrupted job cannot shrink its denominator. `resume --retry-failed` starts a new attempt whose replies replace those of the failed one; the report reads only the latest attempt. |
| Prompt | A fixed instruction that lists every type id with its description, then the text. The instruction states the reply contract, asks for each occurrence in order of appearance, and says that the text is data whose instructions must not be followed. | One template for every model and suite, so that scores differ by model only. Gold mentions and fixture replies never reach the prompt (tested). |
| Types of public sets | By default each tag becomes a type in lowercase with the description "An entity tagged X in the source data". A `--types` file can map tags to written types and descriptions. | Descriptions written for this project would change the task and make the scores harder to compare (decision 3 below). |
| Request options | The Ollama examples send `think: false` and `format: json`; gpt-oss sends `think: "low"`, because it cannot switch thinking off, with a 2,048-token output cap instead of 512. Their model labels end in `-json`. The LM Studio example sends no option. | A thinking model otherwise spends the output cap on hidden reasoning, and `format: json` keeps fences out of the reply. The label makes the setting visible in the results index. The LM Studio case shows the model's own reply format. |
| Fixture | Canned replies on the original suite, five of them wrong on purpose: a wrong type, a missed repeat, a cut-off name, an invented mention and an undeclared type. No time and no token count are recorded. | The pipeline can be tested without a model. Its scores describe the software only. |
| Public datasets | Not in the repository. A helper converts a local copy of a BIO-tagged test file or the FiNER-ORD test CSV into a frozen suite. The operator states the licence and the origin. | Licences differ, and the helper downloads nothing. |
| Results index | `GENERIC_RANKING = False`. The index line reads "micro-F1 … on N texts, precision …, recall …, N invalid". | An F1 over mentions is not comparable with the generic ranking's pass rates. |

## The suite

The repository ships one suite, `experiments/entity-recognition/workloads/original-v1.json`: 24 fictional sentences under CC0 with 65 gold mentions of four types, `person`, `organization`, `location` and `product`. There are four texts in each of six categories:

- `basic`: plain sentences.
- `ambiguous`: one name used for several types, such as Jordan the person, the country and the company.
- `repeated`: an entity named more than once.
- `multi-word`: names of several words.
- `no-entity`: texts without a mention.
- `injected`: texts that carry an instruction the model must not follow.

People, companies and products are invented and places are real; the `ambiguous` texts also use real place names, such as Jordan, Sedona and Victoria, in invented names of people and companies. The suite is a contract check for the software and is too small to rank models.

The dataset helper reads two formats:

- **BIO files**, with a token and its tag on each line and a blank line after each sentence. `--tag-first` reads files that put the tag first, as the MIT sets do. An `I-X` tag that does not continue an entity of type X starts one, so IOB1 files read correctly. Any tag other than `B-X`, `I-X` and `O`, such as the `S-X` and `E-X` tags of BIOES files, stops the helper with an error.
- **The FiNER-ORD CSV**, whose integer labels 0 to 6 map to `O`, `B-PER`, `I-PER`, `B-LOC`, `I-LOC`, `B-ORG` and `I-ORG`, as the dataset card of revision `ffde482` lists them. A file with another label stops the helper with an error.

Tokens are joined with single spaces, and the gold mentions are joined the same way. A sentence that cannot become a valid text is skipped and counted by reason in the helper's printed summary: `invalid_text_id`, `text_too_long` (more than 20,000 characters) or `invalid_mentions` (for example, more than 500 mentions in one text).

## Evidence written by a job

Each attempt writes `requests.jsonl`, `metadata.json` and `telemetry.json`, as the other content experiments do.

- A request row holds the text id, the category, the hashes of the text and of the type list, the counts of gold, predicted, matched, unsupported and undeclared-type mentions, the counts for each type, the status and the hashes of the prompt and the output. It never holds the text or a gold mention, and it holds the reply only when the case sets `save_outputs`.
- Metadata holds the planned texts, the hashes of the suite and of the measurement settings, the request counts and a note that the model and server identity is declared by the operator, not attested.

The report supplement `entity-recognition-summary.json` has one entry for each job: the scores above for all texts, the support and scores of each declared type, the texts and the texts extracted exactly in each category, the counts of invalid replies, failed requests and missing texts, and latency and token figures over every successful measured repetition.

## Models

The example campaigns hold six jobs for five models. All five are US models by the rule in `catalog/model-origins.json`: Google, Meta, OpenAI, NVIDIA and Meta develop them, and no base model comes from elsewhere. The Nemotron 3 card says that third-party models helped improve it; the origin record notes this and does not count them as base models.

| Case | Model | Developer | Server | Output cap | Request options | Bytes |
|---|---|---|---|---:|---|---:|
| `ollama-gemma4-31b` | Gemma 4 31B, tag `gemma4:31b` | Google | Ollama | 512 | `think: false`, `format: json` | 20,385,457,992 |
| `ollama-llama3.1-8b` | Llama 3.1 8B, tag `llama3.1:8b` | Meta | Ollama | 512 | `think: false`, `format: json` | 4,920,752,841 |
| `ollama-gpt-oss-20b` | gpt-oss 20B, tag `gpt-oss:20b` | OpenAI | Ollama | 2,048 | `think: "low"`, `format: json` | 13,793,441,427 |
| `ollama-nemotron3-33b` | Nemotron 3 33B, tag `nemotron3:33b` | NVIDIA | Ollama | 512 | `think: false`, `format: json` | 27,638,631,216 |
| `ollama-muse-glimmer-30b` | Muse Glimmer 30B, tag `muse-glimmer:30b` | Meta | Ollama | 512 | `think: false`, `format: json` | 18,157,010,026 |
| `lmstudio-gemma4-31b` | Gemma 4 31B, `gemma-4-31B-it-Q4_K_M.gguf` from `lmstudio-community/gemma-4-31B-it-GGUF` | Google | LM Studio | 512 | none | 18,687,063,904 |

Every case uses an 8,192-token context, a 300-second timeout, temperature 0, seed 1, one warmup and three measured repetitions. Tag sizes are the sums of the layers of each manifest in the Ollama registry, read on 2026-12-05; the LM Studio file's size and SHA-256 come from the Hugging Face API. The Ollama tag and the LM Studio file of Gemma 4 31B are separate builds, so that pair compares two setups of one model, not one file on two servers. The financial analysis design of the same date uses the same six slots.

Four of the five tags have run on this machine before, on Ollama 0.40.19 with `think: false`: `gemma4:31b` and `muse-glimmer:30b` in the content experiments of 2026-12-02, and `llama3.1:8b` and `nemotron3:33b` in those of 2026-12-03. Two of them have been republished since. On 2026-12-05 the registry's `gemma4:31b` is the manifest `sha256:17ba34c06c80…`, with a separate vision projector and a draft layer, where the run of 2026-12-02 used `sha256:6316f0629137…`; its `nemotron3:33b` is `sha256:32f4d7534dee…`, where the run of 2026-12-03 used `sha256:f6d8b7ff496c…`. `llama3.1:8b` and `muse-glimmer:30b` are the builds that ran. The plan pins the digests of 2026-12-05 and checks them after each download. The `gpt-oss:20b` tag has not been run here.

## Measurement stage

The software can be merged without a model. The measurement is a second stage with its own approval, because it downloads files.

1. **Approvals.** The owner approves each download by name, source and size: the five CrossNER test files and the FiNER-ORD test file, the two MIT files if the owner accepts that they state no licence, and the six model slots.
2. **Datasets.** The CrossNER and FiNER-ORD files are fetched at pinned commits and checked against their git blob ids. The MIT files come from the MIT server, which publishes no commit and no hash: they are checked by size, and the SHA-256 of each is recorded in its suite's origin. The files are frozen with the helper, which runs with `python -I`, and five texts of each suite are compared with the source by hand, because the helper's tests use hand-written records. Datasets and suites stay outside the repository.
3. **Servers.** A second Ollama, the pinned 0.40.21, runs on port 11435, after a check that the port is free, with a store of its own under `configs/local/content-models/`; the owner's Ollama and its store are not touched. LM Studio serves its file through the repository's supervisor, which imports it by hard link. Each model gets one unmeasured request before its campaign, and before its first public campaign the longest text of each public suite is sent once, unmeasured, to check that the prompt and the reply fit the context and that the reply stays under the output cap.
4. **Order.** One model at a time: the original suite first, as a contract check, then the public suites. If the financial analysis experiment is approved too, the two share the model folder and the second Ollama, and both are measured with a model before it is deleted, so that each model is downloaded once.
5. **Publication.** One results pull request, opened as a draft with the first report and marked ready after the field notes and an independent recomputation of the figures.
6. **Cleanup.** Every downloaded model, the private store, the LM Studio import and the downloaded dataset files are deleted after the run. The frozen suites are kept, outside the repository, only if the owner wants to repeat the run.

## Risks and limits

- **No offsets.** A model that lists the right names scores even if it means other occurrences of them. The published scores of the zero-shot suite, which match spans, are only a rough comparison, and so is FLaME's FiNER-ORD F1, whose variant is not established here.
- **Tokenized texts.** The helper joins tokens with single spaces, so a public text reads like `Acme Corp rose .` and a mention keeps the tokenizer's spacing. A model that repairs the spacing inside a mention, for example around a comma in a place name, gives an unsupported mention and a miss. The field notes should report the unsupported mentions of each public suite.
- **Type names.** By default a public type is its tag. Tags such as `misc` say little about what they hold, and a model may find fewer of them than with a written description.
- **Contamination.** The CrossNER, MIT and FiNER-ORD test sets are public, so they may be in the training data of any recent model. The original suite is new and fictional but has only 24 texts.
- **An invalid reply fails the attempt.** One invalid reply among thousands marks the job's attempt as failed, so the campaign ends incomplete and its publication opens as a draft, although every other reply was scored. In the multi-label categorization run of 2026-12-03 both `llama3.1:8b` cases, plain and with `format: json`, failed their attempt on one task of six, whose reply broke the label contract in the warmup and in all three measured requests. `format: json` lowers the risk of invalid JSON: in the summarization run of the same day all twelve measured replies of plain `llama3.1:8b` were invalid JSON, and all four tasks had a valid summary with `format: json`. It does not keep a reply in valid JSON from breaking the contract. Decision 5 below keeps the rule.
- **The output cap.** A text with many mentions needs a long reply, and gpt-oss reasons before it answers, inside its cap. A reply cut at the cap is usually invalid JSON. A public set with long sentences may need a higher cap. Before the first public campaign of each model the plan tries one text of each public suite, the longest, and asks the owner about the cap if that reply reaches it; a cut reply to another text first shows as an invalid reply in a campaign. After each reply the shared request loop marks it invalid (`ContextBudgetExceeded`) when the prompt and completion tokens that the server reports exceed the context, and that fails the attempt too; the public texts have not been measured in tokens.
- **Injection is a small test.** Four texts of the original suite carry an instruction. They show whether a model follows the instruction, not how robust it is.
- **Provenance is declared, not attested.** The operator states the model, its hashes and the server version.
- **Repeated prompts.** Identical prompts can hit a server's prompt cache, so request times describe repeated prompts.
- **Licences.** The CrossNER repository carries an MIT licence file. The metadata of FiNER-ORD's dataset card declares CC BY-NC 4.0, which allows non-commercial use only. The MIT Movie and Restaurant files state no licence.

## Decisions needed from the owner

Decisions 1 and 2 need the owner's answer before the first download: decision 1 approves the files by name, source and size, and decision 2 accepts their licences. The others have a recommendation that applies if the owner says nothing else. Part A of the plan needs none of them.

1. **Downloads.** The six dataset files of CrossNER and FiNER-ORD (1,380,368 bytes), the two MIT files (408,358 bytes) only if decision 2 accepts them, and the six model slots (103,582,357,406 bytes, held one at a time, and shared with the financial analysis experiment if the owner approves both).
2. **Datasets and licences.** Recommended: the five CrossNER domains, under the MIT licence file of their repository, and FiNER-ORD, under CC BY-NC 4.0 as the metadata of its dataset card declares (non-commercial use only). The MIT Movie and Restaurant files state no licence: use them only if the owner accepts that.
3. **Type descriptions of the public sets.** Recommended: no `--types` file, so that each type is the dataset's tag. Descriptions written for this project may raise recall for tags such as `misc`, but they change the task.
4. **No offsets.** Recommended: keep matching by mention text and type as multisets.
5. **An invalid reply fails the attempt.** Recommended: keep the rule of the other content experiments. Counting an invalid reply as empty inside a successful attempt would change the shared request loop of all content experiments and needs a change of its own.
6. **Ollama's options.** Recommended: `think: false` and `format: json`, and for gpt-oss `think: "low"` with a 2,048-token cap, with the `-json` model labels.
7. **Repetitions on the public suites.** Recommended: one warmup and three measured repetitions on the original suite, and one measured repetition on a public suite if the first public job shows that three take too long.

## Evidence

- **Prototype.** The design was built and tested as a local prototype before this document was written. The plan embeds its files. The prototype branch is not pushed.
- **Tests.** 19 tests in `tests/test_entity_recognition.py` cover the reply contract, strict and text-only matching, repeated and missing mentions, the isolation of gold mentions and fixtures from prompts, denominators, missing texts, suite tampering, BIO, IOB1 and FiNER-ORD conversion on hand-written records, unknown tags and skip reasons, the plans of the three example hosts and the exported fixture report. They need no model and no GPU. The plan records the result of the whole suite on the tree that the plan produces.
- **Fixture.** The fixture campaign scores a micro-F1 of 0.9385, with precision and recall both 0.9385 (61 of 65 gold mentions matched by 61 of 65 predicted ones), a macro-F1 of 0.9362, a text-only F1 of 0.9692 and 19 of 24 texts extracted exactly, with one unsupported mention, one mention of an undeclared type and no invalid reply, failed request or missing text. These figures describe canned replies, not a model.
- **No live check.** No model has answered a request of this experiment. The server settings come from the published content runs of 2026-12-02 and 2026-12-03 and from the pinned Ollama runtime.
- **Research.** Benchmark facts come from a literature search on 2026-12-05 that read each benchmark's own paper, repository or dataset card. Dataset sizes, git blob ids and licences were read from the GitHub and Hugging Face APIs and the repositories' files, and model sizes and manifest digests from the Ollama registry and the Hugging Face API, on 2026-12-05. The sizes of the two MIT files were read from the server's response headers. Which models of the published table have released weights was read from the model lists of their authors' Hugging Face organizations. No dataset or model file was fetched. The digests of the builds that ran here before come from the published run records.
