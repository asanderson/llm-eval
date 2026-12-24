# Financial analysis experiment: design

Date: 2026-12-05. Status: proposed, for review. Implementation plan: [2026-12-05-financial-analysis.md](../plans/2026-12-05-financial-analysis.md). **Built on 2026-12-24** with changes that this page does not show: one output cap of 2,048 tokens for all example cases, a prompt that asks for three significant digits, exact percentages for FinQA, single TAT-QA amounts as numbers, signs in text answers, a table in the top five for each suite. The guide of the experiment says what holds.

Nothing in this document is a published measurement. No model has answered a question of this experiment yet. The fixture figures below come from canned replies, as described under [Evidence](#evidence).

## Purpose

The experiments of the repository cover hardware fit, offloading, routing decisions, legal tasks, summaries, categories, images, transcripts and embeddings. None asks a model about the figures of a financial report. This design adds `financial-analysis`, which answers three questions for one model on one server and one machine:

- Does the model find the right figure in a report table and the text around it, and does it compute a difference, a percentage or a multi-step result from it correctly?
- Does it say so when the excerpt does not hold the answer, instead of inventing a figure?
- How fast does it answer?

## Scope

In scope:

- Questions about one excerpt of a financial report: a table with the text before and after it, the shape of FinQA and TAT-QA.
- Four kinds of answer: a number, yes or no, text from the excerpt, and "the excerpt does not say".
- Local models served by Ollama and LM Studio through the repository's chat adapters, one request for each question.

Out of scope. Each item can become a later mode or experiment:

- Whole filings and retrieval over them, as in FinanceBench. Its full set of 10,231 questions is available only on request; 150 are public, tagged CC BY-NC 4.0 on Hugging Face.
- Conversations in which a question depends on earlier turns (ConvFinQA).
- XBRL tagging and concept linking (FinTagging, FiNER-139).
- FinQA's program accuracy. Its official scorer runs a predicted program written in FinQA's own grammar; a chat model's answer would have to be converted first.
- Tools. The model computes in its reply; no calculator or code runs. The optional `steps` string of a reply is not scored.
- Hosted APIs. An endpoint must be a literal loopback address, as in the other local experiments.

## Published benchmarks

A literature search on 2026-12-05 found five benchmarks for financial analysis by language models: FinQA, FinanceBench, FLaME, the Open FinLLM Leaderboard and FinTagging. FinQA, ConvFinQA and TAT-QA are the report-and-table question sets that FLaME and the leaderboard share. This design converts FinQA and TAT-QA, whose test gold answers are public (FinQA's `test.json`, and the `dataset_raw/tatqa_dataset_test_gold.json` of TAT-QA's repository), and leaves out ConvFinQA, whose questions depend on earlier turns (see Scope).

The published scores use different matching rules, so a local score can be set beside them only as a rough check:

- FLaME (Georgia Tech, June 2025) reports zero-shot accuracy. Llama 3 70B Instruct scores 0.809 on FinQA and 0.772 on TAT-QA, Mistral 7B Instruct v0.3 0.655 and 0.553, and DeepSeek R1 0.836 and 0.858.
- The Open FinLLM Leaderboard uses exact-match accuracy, with F1 added for TAT-QA.
- FinQA's own scorer reports execution and program accuracy. Its corrected FinQANet-RoBERTa-large baseline reaches 61.24 execution accuracy.

## Decisions

| Topic | Decision | Reason |
|---|---|---|
| Plugin | A plugin of its own: id `financial-analysis`, package `llm_eval.experiments.financial_analysis`, one mode `report-qa`, campaign phase `analyze`, benchmark name `financial-analysis-SUITE_ID`, version 1. The request loop is `content_common.execute_tasks`. | Each question is one chat request scored on its own, the shape that the summarization and categorization experiments already have. The plugin adds only the suite, the prompt and the scorer. |
| Data | A frozen suite: `suite.json` names `documents.jsonl` and `questions.jsonl` with their SHA-256. An excerpt has `text_before`, `table` and `text_after`. A question names its excerpt and carries a typed gold answer. | FinQA (`pre_text`, `table_ori`, `post_text`) and TAT-QA (a table and its paragraphs) convert without loss, and the questions about one excerpt share it. The planner hashes all three files into the job. |
| Limits | 20,000 excerpts and 10,000 questions, 64 MiB for each record file, 100,000 characters for an excerpt and 4,000 for a question. | They bound memory and keep a malformed file from stalling the planner. |
| Reply contract | One JSON object with the key `answer` and, optionally, a `steps` string. Prose, Markdown fences, other keys, duplicate keys and `NaN` are invalid. | A scorer that searches prose for a number guesses which number the model meant. With a fixed contract every reply is valid or invalid, and the count of invalid replies shows how well a model keeps the format. |
| Answer types | `number` (one to eight accepted values), `boolean`, `span` (one to twenty text spans) and `none`. | Together they cover FinQA (numbers, yes or no) and TAT-QA (span, multi-span, arithmetic and count answers). `none` tests whether a model invents a figure. |
| Numbers | Correct within 1 % of an accepted value, or within 0.005 of a gold value of 0. A number written as a string, such as `"48,200"`, is valid but wrong. | Executed gold answers carry many decimals and models round them. 1 % accepts rounding to three significant figures; an amount in another unit is wrong unless the suite lists that unit as an accepted value. |
| Text | Correct when the normalized predicted spans are the same set as the gold spans. The token F1 of the best pairing of predicted and gold spans, searched exhaustively up to seven spans and greedily beyond, gives partial credit in a column of its own. | Normalization (case, thousands separators, punctuation around words, the articles a, an and the, one form for numbers) removes differences of form. Set equality keeps correctness strict, and F1 shows near misses. |
| Unanswerable | For a gold answer `none`, `null` is correct. `null` for a question that has an answer is an abstention: wrong, and counted apart. | Without such questions a model that never declines loses nothing for inventing a figure. The dataset helper makes none from FinQA or TAT-QA, so only the original suite tests this. |
| Invalid replies | A reply that breaks the contract gets `status: invalid` and fails the job's attempt. The report counts it as wrong. | The rule of the other content experiments, in their shared request loop. Changing it would change all of them (decision 4 below). |
| Denominator | Scores use the first measured reply to each planned question. Invalid replies, failed requests and missing questions count as wrong. The planned questions are recorded before the first request. | Within an attempt a later repetition never replaces the first reply, as in the other experiments, and an interrupted job cannot shrink its denominator. `resume --retry-failed` starts a new attempt whose replies replace those of the failed one; the report reads only the latest attempt. |
| Prompt | A fixed instruction as the system message, then `Report excerpt:`, the excerpt (the text before, the table in Markdown, the text after) and `Question:`. The instruction states the reply contract and that the excerpt is data whose instructions must not be followed. | One template for every model and suite, so that scores differ by model only. Gold answers and fixture replies never reach the prompt (tested). |
| Request options | The Ollama examples send `think: false` and `format: json`; gpt-oss sends `think: "low"`, because it cannot switch thinking off, with a 2,048-token output cap instead of 512. Their model labels end in `-json`. The LM Studio example sends no option. | A thinking model otherwise spends the output cap on hidden reasoning, and `format: json` keeps fences out of the reply. The label makes the setting visible in the results index. The LM Studio case shows the model's own reply format. |
| Fixture | Canned replies on the original suite, four of them wrong on purpose. No time and no token count are recorded. | The pipeline can be tested without a model. Its scores describe the software only. |
| Public datasets | Not in the repository. A helper converts a local copy of FinQA's `test.json` or TAT-QA's test file with gold answers into a frozen suite. The operator states the licence and the origin. | Licences differ, and the helper downloads nothing. |
| Results index | `GENERIC_RANKING = False`. The index line reads "accuracy … on N questions, N invalid, unanswerable declined N/N". | Accuracy on report questions is not comparable with the generic ranking's pass rates. |

## The suite

The repository ships one suite, `experiments/financial-analysis/workloads/original-v1.json`: four fictional report excerpts and 24 questions under CC0. There are four questions in each of six categories: `lookup`, `difference`, `percentage`, `multi-step`, `comparison` and `unanswerable`. The gold answers are 14 numbers, four yes-or-no answers, two text answers and four questions that the excerpt cannot answer. For an amount the suite accepts the value in the excerpt's unit and the same amount in dollars, and for a percentage the percentage and the same value as a ratio, also when the question asks for percent. A question that names a currency unit, such as US dollars or thousands of US dollars, accepts that unit only. The suite is a contract check for the software and is too small to rank models.

The dataset helper converts the two public sets:

- **FinQA** (`test.json`): one excerpt for each record, from `pre_text`, `table_ori` and `post_text`. An executed answer of `yes` or `no` becomes a yes-or-no question in the `comparison` category. Otherwise the accepted values are the executed answer `exe_ans`, the number of the published `answer` and, when the published answer is a percentage within 1 % of `exe_ans` times 100, that product. The category is `one-step`, `two-step` or `multi-step` by the number of operations in the program.
- **TAT-QA** (the test file with gold answers): one excerpt for each table, with its paragraphs in order after it. `span` and `multi-span` answers become text answers. `arithmetic` and `count` answers become numbers, also accepted multiplied by their scale (thousand, million, billion) or divided by 100 for a percent. The category is TAT-QA's answer type.

A record that cannot be converted is skipped and counted by reason in the helper's printed summary.

## Evidence written by a job

Each attempt writes `requests.jsonl`, `metadata.json` and `telemetry.json`, as the other content experiments do.

- A request row holds the question id, category, answer type, excerpt id and excerpt hash, the kind of the answer given, its correctness, abstention, text F1, the status and the hashes of the prompt and the output. It never holds the question, the excerpt or the gold answer, and it holds the reply only when the case sets `save_outputs`.
- Metadata holds the planned questions, the hashes of the suite and of the measurement settings, the request counts and a note that the model and server identity is declared by the operator, not attested.

The report supplement `financial-analysis-summary.json` has one entry for each job: accuracy over all planned questions and for each answer type and category, the text F1, abstentions, declined unanswerable questions, invalid replies, failed requests, missing questions, and latency and token figures over every successful measured repetition.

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

Every case uses an 8,192-token context, a 300-second timeout, temperature 0, seed 1, one warmup and three measured repetitions. Tag sizes are the sums of the layers of each manifest in the Ollama registry, read on 2026-12-05; the LM Studio file's size and SHA-256 come from the Hugging Face API. The Ollama tag and the LM Studio file of Gemma 4 31B are separate builds, so that pair compares two setups of one model, not one file on two servers.

Four of the five tags have run on this machine before, on Ollama 0.40.19 with `think: false`: `gemma4:31b` and `muse-glimmer:30b` in the content experiments of 2026-12-02, and `llama3.1:8b` and `nemotron3:33b` in those of 2026-12-03. Two of them have been republished since. On 2026-12-05 the registry's `gemma4:31b` is the manifest `sha256:17ba34c06c80…`, with a separate vision projector and a draft layer, where the run of 2026-12-02 used `sha256:6316f0629137…`; its `nemotron3:33b` is `sha256:32f4d7534dee…`, where the run of 2026-12-03 used `sha256:f6d8b7ff496c…`. `llama3.1:8b` and `muse-glimmer:30b` are the builds that ran. The plan pins the digests of 2026-12-05 and checks them after each download. The `gpt-oss:20b` tag has not been run here.

## Measurement stage

The software can be merged without a model. The measurement is a second stage with its own approval, because it downloads files.

1. **Approvals.** The owner approves each download by name, source and size: the two dataset files and the six model slots.
2. **Datasets.** The files are fetched at pinned commits and checked against their git blob ids, then frozen with the helper, which runs with `python -I`. Five questions of each suite are compared with the source by hand, because the helper's tests use hand-written records. Datasets and suites stay outside the repository.
3. **Servers.** A second Ollama, the pinned 0.40.21, runs on port 11435, after a check that the port is free, with a store of its own under `configs/local/content-models/`; the owner's Ollama and its store are not touched. LM Studio serves its file through the repository's supervisor, which imports it by hard link. Each model gets one unmeasured request before its campaign.
4. **Order.** One model at a time: the original suite first, as a contract check, then FinQA and TAT-QA. If the entity recognition experiment is approved too, the two share the model folder and the second Ollama, and both are measured with a model before it is deleted, so that each model is downloaded once.
5. **Publication.** One results pull request, opened as a draft with the first report and marked ready after the field notes and an independent recomputation of the figures.
6. **Cleanup.** Every downloaded model, the private store, the LM Studio import and the downloaded dataset files are deleted after the run. The frozen suites are kept, outside the repository, only if the owner wants to repeat the run.

## Risks and limits

- **Contamination.** The gold answers of both public test sets are published, so they may be in the training data of any recent model. The original suite is new and fictional but has only 24 questions.
- **Matching differs from published scores.** A tolerance of 1 %, accepted alternative units and set equality for text are not the rules of FLaME, of the leaderboard or of FinQA's scorer.
- **Units.** An amount given in a unit that the suite does not list, for example thousands where the excerpt reports millions, is wrong even when the figure is right in that unit.
- **An invalid reply fails the attempt.** One invalid reply among thousands marks the job's attempt as failed, so the campaign ends incomplete and its publication opens as a draft, although every other reply was scored. In the multi-label categorization run of 2026-12-03 both `llama3.1:8b` cases, plain and with `format: json`, failed their attempt on one task of six, whose reply broke the label contract in the warmup and in all three measured requests. `format: json` lowers the risk of invalid JSON: in the summarization run of the same day all twelve measured replies of plain `llama3.1:8b` were invalid JSON, and all four tasks had a valid summary with `format: json`. It does not keep a reply in valid JSON from breaking the contract. Decision 4 below keeps the rule.
- **Hidden reasoning and the output cap.** gpt-oss reasons before it answers, inside the 2,048-token cap. A reply cut at the cap is usually invalid JSON. Multi-step FinQA questions may need a higher cap. Before the first public campaign of each model the plan tries one question of each public suite, the one with the longest prompt, and asks the owner about the cap if that reply reaches it; a cut reply to another question first shows as an invalid reply in a campaign.
- **Excerpt length.** An excerpt is not checked against the context before it is sent, and the public excerpts have not been measured in tokens. After each reply the shared request loop marks it invalid (`ContextBudgetExceeded`) when the prompt and completion tokens that the server reports exceed the context, and that fails the attempt, so one over-long public excerpt makes the campaign incomplete. A server that cut a long prompt silently and reported the cut count would pass this check; how each server treats a chat prompt longer than the context has not been checked. Before the first public campaign of each model, the plan sends the longest prompt of each public suite once, unmeasured, and compares the prompt and completion tokens with the context.
- **Provenance is declared, not attested.** The operator states the model, its hashes and the server version.
- **Repeated prompts.** Identical prompts can hit a server's prompt cache, so request times describe repeated prompts.
- **Licences.** FinQA's repository carries an MIT licence file and its README names no licence for the data, so FinQA's data licence is inferred. TAT-QA's README states CC BY 4.0 for the dataset.

## Decisions needed from the owner

Decisions 1 and 2 need the owner's answer before the first download: decision 1 approves the files by name, source and size, and decision 2 accepts their licences. The others have a recommendation that applies if the owner says nothing else. Part A of the plan needs none of them.

1. **Downloads.** The two dataset files (16,562,689 bytes) and the six model slots (103,582,357,406 bytes, held one at a time, and shared with the entity recognition experiment if the owner approves both).
2. **Datasets and licences.** Recommended: both FinQA, whose data licence is inferred from the licence file of its repository, and TAT-QA, under CC BY 4.0. Both stay outside the repository.
3. **The number tolerance.** Recommended: 1 % of the gold value (0.005 for a gold value of 0), with the two forms that the original suite accepts for an amount and a percentage.
4. **An invalid reply fails the attempt.** Recommended: keep the rule of the other content experiments. Counting an invalid reply as wrong inside a successful attempt would change the shared request loop of all content experiments and needs a change of its own.
5. **Ollama's options.** Recommended: `think: false` and `format: json`, and for gpt-oss `think: "low"` with a 2,048-token cap, with the `-json` model labels.
6. **Repetitions on the public suites.** Recommended: one warmup and three measured repetitions on the original suite, and one measured repetition on a public suite if the first public job shows that three take too long.

## Evidence

- **Prototype.** The design was built and tested as a local prototype before this document was written. The plan embeds its files. The prototype branch is not pushed.
- **Tests.** 20 tests in `tests/test_financial_analysis.py` cover the reply contract, number tolerance, text normalization and F1, gold checks, the isolation of gold answers and fixtures from prompts, denominators, missing questions, suite tampering, the dataset helper on hand-written records in the shape of each dataset, the plans of the three example hosts and the exported fixture report. They need no model and no GPU. The plan records the result of the whole suite on the tree that the plan produces.
- **Fixture.** The fixture campaign scores 20 of 24 questions: 12 of 14 numbers, 4 of 4 yes-or-no answers, 1 of 2 text answers with a text F1 of 0.75, and 3 of 4 unanswerable questions declined, with no invalid reply, failed request or missing question. These figures describe canned replies, not a model.
- **No live check.** No model has answered a question of this experiment. The server settings come from the published content runs of 2026-12-02 and 2026-12-03 and from the pinned Ollama runtime.
- **Research.** Benchmark facts come from a literature search on 2026-12-05 that read each benchmark's own paper, repository or announcement. Dataset sizes, git blob ids and licences were read from the GitHub API and the repositories' files, and model sizes and manifest digests from the Ollama registry and the Hugging Face API, on 2026-12-05; no dataset or model file was fetched. The digests of the builds that ran here before come from the published run records.
