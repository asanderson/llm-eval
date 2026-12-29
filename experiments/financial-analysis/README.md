# Financial analysis

[Top 5 model and server combinations by hardware and OS](../../docs/RANKINGS.md#financial-analysis)

Which local model can you ask about the figures of a report, and trust to say so when the report does not hold the answer? This experiment asks a model questions about financial report excerpts and scores its answers against frozen gold answers. An excerpt is a table with the text before and after it, as in an annual report. The quality measure is accuracy over all questions. The independent unit is one question, and for conclusions beyond the test set one excerpt: the 24 questions of the original suite share four excerpts. Repeating a question shows how steady the timing is, not how good the model is.

A failure looks like this. The Harbor Lane excerpt lists research and development but no marketing. Asked for the marketing expense, a model that answers with the operating expenses gives a figure from the excerpt and is wrong; only `null` is right.

A case evaluates one model through Ollama's chat API or an OpenAI-compatible chat endpoint such as LM Studio, KoboldCpp, llama.cpp or ik_llama.cpp.

The plugin has one mode, `report-qa`. It records accuracy over all planned questions and apart for each answer type (number, yes or no, text, unanswerable) and each category, the token F1 of text answers, abstentions, invalid replies, failed requests, missing questions and inference telemetry. The [original suite](workloads/original-v1.json) has four fictional report excerpts and 24 questions, four in each of six categories: `lookup`, `difference`, `percentage`, `multi-step`, `comparison` and `unanswerable`.

**The fixture case measures no model.** Its canned responses are software fixtures, and four of them are wrong on purpose so that the report shows a wrong number, an abstention, a partial text answer and an answered unanswerable question. Its scores say nothing about a model, a GPU or a server. The original suite is a small contract check, not a representative or held-out benchmark.

## Test data

The [original suite](workloads/original-v1.json) has 14 number answers, four yes-or-no answers, two text answers and four questions that the excerpt cannot answer. Companies and figures are made up, and a match with a real name is a coincidence; the suite is CC0.

Freeze the FinQA test set and the TAT-QA test set with its gold answers outside the repository, with their licences, using the [dataset helper](#public-datasets). Report numeric, yes-or-no, text and unanswerable accuracy apart, and the questions scored out of questions planned. [Test-data reporting guide](../../docs/TEST_DATA.md).

## Run the fixture campaign

From the repository root, on Windows, Ubuntu or WSL:

```bash
python -m pip install -e ".[telemetry,reporting]"
python -m llm_eval plan --campaign campaigns/financial-analysis-smoke.json
python -m llm_eval run --campaign campaigns/financial-analysis-smoke.json
```

No model server is used when `synthetic` is `true`. The fixture campaign has one job with one warmup and two measured responses per question. Requests stay marked synthetic, time and token measurements stay `null`, and no outputs are kept. Automatic publication is off. The report's table then shows 24 questions with accuracy 0.8333, 12 of 14 numbers, 4 of 4 yes-or-no answers, 1 of 2 text answers and 3 of 4 unanswerable questions declined: the scores of the canned replies. To build the report of a campaign again:

```bash
python -m llm_eval report --input results/CAMPAIGN/experiments/analyze-financial-analysis-1
```

## Local model campaigns

| Host environment | Example campaign |
|---|---|
| Native Windows 11 | [raider-windows](../../configs/examples/financial-analysis/raider-windows/campaign.json) |
| WSL2 / Ubuntu 26.04 | [raider-wsl](../../configs/examples/financial-analysis/raider-wsl/campaign.json) |
| Native Ubuntu 26.04 | [raider-ubuntu](../../configs/examples/financial-analysis/raider-ubuntu/campaign.json) |

Each campaign has six jobs, five models in six setups: Gemma 4 31B, Llama 3.1 8B, gpt-oss 20B, Nemotron 3 33B and Muse Glimmer 30B through Ollama, and Gemma 4 31B through LM Studio. These are editable example identities; no download, load or successful run is implied by a name. See the [copy-and-run instructions](../../configs/examples/financial-analysis/README.md).

The Ollama examples send `request_options` `{"think": false, "format": "json"}`, and gpt-oss 20B `{"think": "low", "format": "json"}`: a thinking model otherwise spends the output cap on hidden reasoning, and `format: json` keeps Markdown fences out of the reply. Their model labels end in `-json` to say so. The LM Studio example sends no option. JSON output is the [default lane](../../docs/RESULTS.md#default-lane-and-exclusion-counts) of this experiment in the top five: a case without such an option, as the LM Studio example, is a plain-output case, and a model file on a server that also has a JSON-lane run is ranked by that run alone. Hidden reasoning tokens count against `max_output_tokens`, which is 2,048 in every example. A reply cut at the cap is usually invalid JSON. Send one unmeasured request to each model before a campaign. When a model needs a higher cap, raise it for all of them: the top five compares only runs with the same cap.

The examples set `sampling: greedy` (temperature zero only): each request also carries the platform's penalty fields at their neutral values. A repeat penalty works against copying a figure from the report, and LM Studio 0.4.30+2 applies one of 1.1 by default. The [model offloading guide](../model-offloading/README.md#sampling) names the fields of each server; `request_options` may not set any of them. The examples also record `speculative_decoding: disabled`. On Ollama this switches a package's draft model off in every request; on LM Studio load the model with speculative decoding off ([Ollama](../../docs/PLATFORMS.md#ollama), [LM Studio](../../docs/PLATFORMS.md#lm-studio)). A reply that reports drafts all the same fails its request.

Six more cases, `ladder-*`, run the rungs of the two [precision ladders](../../docs/METHODOLOGY.md#precision-ladders) through llama.cpp: Gemma 4 31B at Q4_K_M, Q6_K and Q8_0, and Gemma 4 E4B at Q4_K_M, Q8_0 and BF16. The file hash, the precision and the repository commit of each rung are filled in, and the rungs of a ladder differ in nothing else. They have [campaigns of their own](../../configs/examples/precision-ladder/README.md); no rung has run.

Models are served externally. Start the server and load the exact model before its job. The experiment sends streamed chat requests to literal loopback endpoints, defaults to temperature zero, refuses model tool calls and uses the shared deadline and response-size bounds. It never installs models or starts another job's server. Every real case records the model revision and artifact SHA-256, the template SHA-256, the backend build, the quantization, the context and output limits, the placement and the hardware and OS. These are operator declarations, not proof of what the server loaded.

Windows and WSL on the same laptop must share the host reservation described in the [WSL walkthrough](../../docs/WSL_RAIDER_WALKTHROUGH.md#share-the-windows-physical-host-reservation).

## Frozen suite contract

A suite is a JSON file with `schema_version: 1`, an `id`, `origin` and `license` notes, and two record files, each named by a relative path and its SHA-256:

```json
{"schema_version": 1, "id": "original-v1", "origin": "...", "license": "CC0-1.0",
 "documents": {"file": "original-v1/documents.jsonl", "sha256": "..."},
 "questions": {"file": "original-v1/questions.jsonl", "sha256": "..."}}
```

Each line of `documents.jsonl` is one excerpt: `id`, `text_before` (a list of lines), `table` (a list of rows; the first row is the header) and `text_after`. The prompt shows the table as a Markdown table between the two texts. Each line of `questions.jsonl` has `id`, `document`, `category`, `question`, `answer` and, for fixture runs, `fixture_response`. The gold `answer` is one of:

| Type | Fields | Correct when the reply's answer is |
|---|---|---|
| `number` | `values`: one to eight accepted numbers | a JSON number within 1 % of one accepted value (within 0.005 of a value of 0) |
| `boolean` | `value`: `true` or `false` | the same JSON boolean |
| `span` | `values`: one to twenty text spans | a string or list whose normalized spans are the same set |
| `none` | nothing else | `null`: the excerpt does not contain the information |

Record files must stay under the suite's directory, without symbolic links, at most 64 MiB each, with unique ids, no duplicate JSON keys and no `NaN` or `Infinity`. An identifier has 1 to 128 characters from `A-Z a-z 0-9 . _ : -` and starts with a letter or digit; a category is a lowercase identifier. The planner pins the suite and both record files; the job checks the same bytes. A changed gold answer or fixture changes the suite hash.

The original suite accepts, for an amount, the value in the excerpt's unit and the same amount in dollars, and for a percentage, the percentage and the same value as a ratio, also when the question asks for percent. A question that names a currency unit, such as US dollars or thousands of US dollars, accepts that unit only.

## Response contract

The only accepted reply is one JSON object with the key `answer` and, optionally, the key `steps`, a string or `null`:

```json
{"answer": 19.06, "steps": "(48200 / 34000) ** 0.5 - 1"}
```

A number is a JSON number without currency symbols, units, percent signs or thousands separators: `12.5` for 12.5 %. A yes-or-no answer is `true` or `false`, text is a string or a list of strings, and a question the excerpt cannot answer gets `null`. Prose, Markdown fences, other keys, duplicate keys, `NaN` and `steps` of another type are invalid output, and an invalid reply fails the job's attempt as in the other content experiments. A number written as a string, such as `"48,200"`, is a valid but wrong answer. The scorer never searches free text for a number.

Text spans are compared after lowercasing, removing the articles a, an and the, the punctuation around words, and the thousands separators, currency signs and percent signs of numbers, and writing numbers in one form. A minus sign directly before a number counts. A number that the source prints in parentheses, as accounts print a loss, is right as -2088 and as 2088 for `(2,088)`, because the question often names the direction already. Neither the order nor a repetition of the spans counts. A unit other than a currency or a percent sign is part of the text: `25 days` needs the word. A text answer is correct only when the predicted spans are the same set as the gold spans; the token F1 of the best pairing of predicted and gold spans, searched exhaustively up to seven spans and greedily beyond, gives partial credit in a separate column.

## Scores and denominators

The grader is [answers.py](../../src/llm_eval/experiments/financial_analysis/answers.py), pure functions without a model.

The primary score uses the first measured reply to each planned question; a later correct repetition cannot hide an earlier error. Warmups and superseded attempts stay in raw data but do not count. The metadata records the planned questions before the first request, so a question with no reply after an interruption counts as missing.

- **Accuracy** is correct questions out of all planned questions. Invalid replies, failed requests and missing questions count as wrong.
- **By answer type and category**: the same ratio inside each group.
- **Abstentions** count `null` answers to questions that have an answer. **Unanswerable declined** counts `null` answers to questions without one; a failed request is never a declined question.
- **Text F1** is the mean token F1 over the text questions; a question without a valid reply scores 0.

**Truncated answers** are the invalid replies that the server cut for length: the request ended with finish reason `length`, as when a reply reaches the output cap `max_output_tokens`. The report table shows their count in parentheses after the invalid count, and `financial-analysis-summary.json` records it as `truncated_answers`. A truncated answer stays invalid in every score. The count separates a cap that the model exhausted, for example on hidden reasoning, from a complete reply in the wrong format. It does not show that a higher cap would have given a valid or a correct answer.

Latency and token distributions use every successful measured repetition, including a valid wrong answer. Warmups, failed or invalid requests and fixtures are excluded. Repeated identical prompts can hit a server's prompt cache, so request times describe repeated prompts.

## Public datasets

`python -m llm_eval.experiments.financial_analysis.prepare` freezes a local copy of a public test set into a suite. It downloads nothing and prints only counts:

```bash
python -m llm_eval.experiments.financial_analysis.prepare --finqa PATH/test.json --output configs/local/financial-analysis/suites --id finqa-test --origin "FinQA test.json, <source URL and commit>, <date>" --license "<licence as the source states it>"
python -m llm_eval.experiments.financial_analysis.prepare --tatqa PATH/tatqa_dataset_test_gold.json --output configs/local/financial-analysis/suites --id tatqa-test --origin "..." --license "..."
```

- **FinQA** (`test.json`): one excerpt for each record from `pre_text`, `table_ori` and `post_text`. A `yes` or `no` executed answer becomes a yes-or-no question in the `comparison` category; otherwise the accepted values are the executed answer `exe_ans`, the number of the published `answer` and, for a percentage, `exe_ans` times 100: when the published percentage is that product within 1 % or within half a unit of its last digit (`14%` for 14.46), and also when no figure is published and the question says percent. In some records the two published figures disagree; both are accepted then, and the summary line counts these records. The category is `one-step`, `two-step` or `multi-step` by the number of operations in the program.
- **TAT-QA** (the test file with gold answers): one excerpt for each table with its paragraphs in order after it. `span` and `multi-span` answers become text answers, except a single amount with its unit word: `$1.9 million` (also `£59.1m`) becomes the number 1.9, accepted also as 1,900,000, because the prompt asks for numbers without units. In a list, an amount keeps its unit word, and the prompt asks for each item as the excerpt writes it; `arithmetic` and `count` answers become numbers, accepted also multiplied by their scale (thousand, million, billion) or divided by 100 for a percent. The category is TAT-QA's answer type.

A record that cannot be converted is skipped and counted by error type in the printed summary. `--origin` and `--license` appear in the published report, so write no local path or private name into them. Check the licence on the source page before you download, keep the copy and the suite outside the repository (under `configs/local/`, which git ignores) and set the case's `suite` to the absolute path of the written suite.

`--sample 200` keeps 200 questions, for a set that is too large to run in full on many models. A hash of `--seed` (default 1) and the id decides, so the sample is the same on every system, and the suite's origin names its size and seed. A score on a sample is an estimate: give the number of questions with it, and compare models only on the same sample.

## Exported evidence

Each attempt writes `requests.jsonl`, `metadata.json` and `telemetry.json`. A request row holds the question id, category, answer type, document id and document hash, the answer kind, correctness, abstention, text F1, the status and the prompt and output hashes. It never holds the question, the excerpt or the gold answer, and it holds the reply only when `save_outputs` is set. The report bundle holds the usual manifest, raw measurements, JSON and CSV summaries and `financial-analysis-summary.json`, one entry per job with the origin and the licence of its test set, as the suite states them. The experiment opts out of the generic top-combinations table. A measured run in which every request succeeded enters the [top five](../../docs/RANKINGS.md#financial-analysis). Each suite has a table of its own there, and only runs with the same context, output cap and number of repetitions share it.

## Verification

```bash
python -m unittest tests.test_financial_analysis -v
python -m unittest discover -s tests
```

The tests cover the reply contract, number tolerance, text normalization and F1, gold checks, gold and fixture isolation from prompts, metric denominators, missing questions, suite tampering, the dataset helper, the plans of all three OS examples and the exported fixture report. They are CPU-only; this change includes no measured model or GPU result.
