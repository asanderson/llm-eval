# Entity recognition

[Top 5 model and server combinations by hardware and OS](../../docs/RANKINGS.md#entity-recognition)

Which local model finds the names in your texts, for example to index contracts or to black out people in support tickets? This experiment asks a model for the named entities of declared types in short texts and scores its mentions against frozen gold mentions. The quality measure is strict micro-F1, and the independent unit is one text: repeating a text shows how steady the timing is, not how good the model is.

A failure looks like this. In "Jordan visited Jordan with two engineers from Jordan Gearworks." the first Jordan is a person, the second a country. A reply that calls both a person has one false positive and one missed location, although it copied every name correctly.

A case evaluates one model through Ollama's chat API or an OpenAI-compatible chat endpoint such as LM Studio, KoboldCpp, llama.cpp or ik_llama.cpp.

The plugin has one mode, `extraction`. It records strict entity-level micro-F1, precision and recall, macro-F1 over types, a text-only F1 that ignores the type, per-type scores, texts extracted exactly, unsupported mentions, mentions of undeclared types, invalid replies, failed requests, missing texts and inference telemetry. The [original suite](workloads/original-v1.json) has 24 fictional texts of one or two sentences, four in each of six categories: `basic`, `ambiguous`, `repeated`, `multi-word`, `no-entity` and `injected`, with 65 gold mentions of four types: `person`, `organization`, `location` and `product`.

**The fixture case measures no model.** Its canned responses are software fixtures, and five of them are wrong on purpose: a wrong type, a missed repeat, a cut-off name, an invented mention and an undeclared type. Its scores say nothing about a model, a GPU or a server. The original suite is a small contract check, not a representative or held-out benchmark.

## Test data

In the [original suite](workloads/original-v1.json), people, companies and products are made up and places are real; a match with a real name is a coincidence. The `ambiguous` texts use one name for several types, so some made-up people and companies carry real place names (Jordan the person, the country and the company). The `repeated` texts name an entity more than once, the `no-entity` texts have none, and the `injected` texts carry an instruction that the model must not follow. The suite is CC0.

Freeze public test sets outside the repository with the [dataset helper](#public-datasets): the five CrossNER domains and the MIT Movie and Restaurant sets, which the UniversalNER and GNER papers score by strict entity-level micro-F1, where a mention's span and type must both match, and FiNER-ORD as a financial set. This experiment compares mention text and type, not spans, so compare a model with a published figure only as a rough check. Report micro-F1 with precision and recall, the types and their support, and the texts scored out of texts planned. [Test-data reporting guide](../../docs/TEST_DATA.md).

## Run the fixture campaign

From the repository root, on Windows, Ubuntu or WSL:

```bash
python -m pip install -e ".[telemetry,reporting]"
python -m llm_eval plan --campaign campaigns/entity-recognition-smoke.json
python -m llm_eval run --campaign campaigns/entity-recognition-smoke.json
```

No model server is used when `synthetic` is `true`. The fixture campaign has one job with one warmup and two measured responses per text. Requests stay marked synthetic, time and token measurements stay `null`, and no outputs are kept. Automatic publication is off. The report's table then shows 24 texts with micro-F1 0.9385, macro-F1 0.9362, text-only F1 0.9692 and 19 of 24 texts exact: the scores of the canned replies. To build the report of a campaign again:

```bash
python -m llm_eval report --input results/CAMPAIGN/experiments/extract-entity-recognition-1
```

## Local model campaigns

| Host environment | Example campaign |
|---|---|
| Native Windows 11 | [raider-windows](../../configs/examples/entity-recognition/raider-windows/campaign.json) |
| WSL2 / Ubuntu 26.04 | [raider-wsl](../../configs/examples/entity-recognition/raider-wsl/campaign.json) |
| Native Ubuntu 26.04 | [raider-ubuntu](../../configs/examples/entity-recognition/raider-ubuntu/campaign.json) |

Each campaign has six jobs, five models in six setups: Gemma 4 31B, Llama 3.1 8B, gpt-oss 20B, Nemotron 3 33B and Muse Glimmer 30B through Ollama, and Gemma 4 31B through LM Studio. These are editable example identities; no download, load or successful run is implied by a name. See the [copy-and-run instructions](../../configs/examples/entity-recognition/README.md).

The Ollama examples send `request_options` `{"think": false, "format": "json"}`, and gpt-oss 20B `{"think": "low", "format": "json"}`: a thinking model otherwise spends the output cap on hidden reasoning, and `format: json` keeps Markdown fences out of the reply. Their model labels end in `-json` to say so. The LM Studio example sends no option. JSON output is the [default lane](../../docs/RESULTS.md#default-lane-and-exclusion-counts) of this experiment in the top five: a case without such an option, as the LM Studio example, is a plain-output case, and a model file on a server that also has a JSON-lane run is ranked by that run alone. Hidden reasoning tokens count against `max_output_tokens`, which is 2,048 in every example, because the top five compares only runs with the same cap. A reply cut at the cap is usually invalid JSON, and a public set with long sentences may need a higher cap. Send one unmeasured request to each model before a campaign.

The examples set `sampling: greedy` (temperature zero only): each request also carries the platform's penalty fields at their neutral values. A repeat penalty works against writing the same name again, and LM Studio 0.4.30+2 applies one of 1.1 by default. The [model offloading guide](../model-offloading/README.md#sampling) names the fields of each server; `request_options` may not set any of them. The examples also record `speculative_decoding: disabled`. On Ollama this switches a package's draft model off in every request; on LM Studio load the model with speculative decoding off ([Ollama](../../docs/PLATFORMS.md#ollama), [LM Studio](../../docs/PLATFORMS.md#lm-studio)). A reply that reports drafts all the same fails its request.

Six more cases, `ladder-*`, run the rungs of the two [precision ladders](../../docs/METHODOLOGY.md#precision-ladders) through llama.cpp: Gemma 4 31B at Q4_K_M, Q6_K and Q8_0, and Gemma 4 E4B at Q4_K_M, Q8_0 and BF16. The file hash, the precision and the repository commit of each rung are filled in, and the rungs of a ladder differ in nothing else. They have [campaigns of their own](../../configs/examples/precision-ladder/README.md); no rung has run.

Models are served externally. Start the server and load the exact model before its job. The experiment sends streamed chat requests to literal loopback endpoints, defaults to temperature zero, refuses model tool calls and uses the shared deadline and response-size bounds. It never installs models or starts another job's server. Every real case records the model revision and artifact SHA-256, the template SHA-256, the backend build, the quantization, the context and output limits, the placement and the hardware and OS. These are operator declarations, not proof of what the server loaded.

Windows and WSL on the same laptop must share the host reservation described in the [WSL walkthrough](../../docs/WSL_RAIDER_WALKTHROUGH.md#share-the-windows-physical-host-reservation).

## Frozen suite contract

A suite is a JSON file with `schema_version: 1`, an `id`, `origin` and `license` notes, the declared entity types and one record file named by a relative path and its SHA-256:

```json
{"schema_version": 1, "id": "original-v1", "origin": "...", "license": "CC0-1.0",
 "entity_types": [{"id": "person", "description": "The name of a person, ..."}],
 "texts": {"file": "original-v1/texts.jsonl", "sha256": "..."}}
```

The prompt lists every type id with its description. Each line of `texts.jsonl` has `id`, `category`, `text`, `entities` and, for fixture runs, `fixture_response`. `entities` lists the gold mentions as `{"text": ..., "type": ...}`, once for each time a mention occurs; each names a declared type and occurs in the text at least as often as it is listed. A text may have no mention.

A suite has 1 to 50 types and 1 to 20,000 texts of at most 20,000 characters, with at most 500 mentions each. The record file must stay under the suite's directory, without symbolic links, at most 64 MiB, with unique ids, no duplicate JSON keys and no `NaN` or `Infinity`. A text id has 1 to 128 characters from `A-Z a-z 0-9 . _ : -`; a type id and a category are lowercase identifiers. The planner pins the suite and its record file; the job checks the same bytes.

## Response contract

The only accepted reply is one JSON object with exactly the key `entities`, a list of objects with exactly the keys `text` and `type`:

```json
{"entities": [{"text": "Mara Quill", "type": "person"}, {"text": "Lisbon", "type": "location"}]}
```

`text` is the mention as the text writes it and `type` is a string. A text without mentions gets `{"entities": []}`. Prose, Markdown fences, other keys, offsets, duplicate keys, empty mentions and `NaN` are invalid output, and an invalid reply fails the job's attempt as in the other content experiments. A mention of an undeclared type is valid but counts as a false positive.

## Scores and denominators

The grader is [entities.py](../../src/llm_eval/experiments/entity_recognition/entities.py), pure functions without a model.

A predicted mention is correct only when its text, with surrounding whitespace removed and inner whitespace collapsed, and its type equal a gold mention's. Case counts. Predicted and gold mentions are compared as multisets, so each gold mention matches at most once and a repeated entity must be listed each time it occurs. Offsets are not compared: two occurrences of the same name in one text are interchangeable.

The primary scores use the first measured reply to each planned text; a later correct repetition cannot hide an earlier error. Warmups and superseded attempts stay in raw data but do not count. A failed request, an invalid reply and a text with no reply predict nothing, so their gold mentions stay false negatives.

- **Micro-F1, precision and recall** pool true positives, false positives and false negatives over all texts.
- **Macro-F1** averages the F1 of the declared types that have a gold or a predicted mention. A mention of an undeclared type lowers micro-F1 and precision, but not macro-F1.
- **Text-only F1** compares mention texts and ignores the type: it shows how much of the error is typing.
- **Exact texts** count texts whose predicted mentions equal the gold mentions, a text without entities included.
- **Unsupported mentions** count predicted mentions whose text does not occur in the source; **unknown type** counts mentions of an undeclared type.

**Truncated replies** are the invalid replies that the server cut for length: the request ended with finish reason `length`, as when a reply reaches the output cap `max_output_tokens`. The report table shows their count in parentheses after the invalid count, and `entity-recognition-summary.json` records it as `truncated_replies`. A truncated reply stays invalid in every score. The count separates a cap that the model exhausted, for example on hidden reasoning, from a complete reply in the wrong format. It does not show that a higher cap would have given a valid or a correct reply.

Latency and token distributions use every successful measured repetition. Warmups, failed or invalid requests and fixtures are excluded. Repeated identical prompts can hit a server's prompt cache, so request times describe repeated prompts.

## Public datasets

`python -m llm_eval.experiments.entity_recognition.prepare` freezes a local copy of a tagged test set into a suite. It downloads nothing and prints counts and type names, never a text:

```bash
python -m llm_eval.experiments.entity_recognition.prepare --bio PATH/test.txt --output configs/local/entity-recognition/suites --id crossner-ai-test --origin "CrossNER ai test.txt, <source URL and commit>, <date>" --license "<licence as the source states it>"
python -m llm_eval.experiments.entity_recognition.prepare --bio PATH/engtest.bio --tag-first --output configs/local/entity-recognition/suites --id mit-movie-test --origin "..." --license "..."
python -m llm_eval.experiments.entity_recognition.prepare --finer-ord PATH/test.csv --output configs/local/entity-recognition/suites --id finer-ord-test --origin "..." --license "..."
```

- **BIO files** have a token and its tag on each line, separated by a tab or spaces, and a blank line after each sentence; `-DOCSTART-` lines are skipped. `--tag-first` reads files that put the tag first, as the MIT sets do. Tags are `B-X`, `I-X` and `O`; an `I-X` that does not continue an entity of type X starts one, so IOB1 files read correctly. Any other tag, such as the `S-X` and `E-X` of BIOES files, stops the helper with an error.
- **FiNER-ORD** CSV files have the columns `gold_label`, `gold_token`, `doc_idx` and `sent_idx`; rows are grouped into sentences by document and sentence index in file order. The helper maps the integer labels 0 to 6 to `O`, `B-PER`, `I-PER`, `B-LOC`, `I-LOC`, `B-ORG` and `I-ORG`, as the dataset card of revision `ffde482` lists them; a file with another label stops with an error.

Tokens are joined with single spaces, so a text reads `Acme Corp rose .`; the gold mentions are joined the same way. Every type becomes the tag in lowercase with the description "An entity tagged X in the source data", unless `--types` names a JSON file that maps a tag to `{"id": ..., "description": ...}`; several tags may share one type, and the summary line names the tags of that file which the source does not have. `--category` sets the category of every text (default: the suite id). A sentence that cannot become a suite text is skipped, and the summary line counts the skips by reason: `invalid_text_id`, `empty_text`, `text_too_long` (more than 20,000 characters) or `invalid_mentions` (for example, more than 500 mentions in one text). `--origin` and `--license` appear in the published report, so write no local path or private name into them. Check the licence on the source page before you download, keep the copy and the suite outside the repository (under `configs/local/`, which git ignores) and set the case's `suite` to the absolute path of the written suite.

`--sample 200` keeps 200 texts, for a set that is too large to run in full on many models. A hash of `--seed` (default 1) and the id decides, so the sample is the same on every system, and the suite's origin names its size and seed. A score on a sample is an estimate: give the number of texts with it, and compare models only on the same sample.

## Exported evidence

Each attempt writes `requests.jsonl`, `metadata.json` and `telemetry.json`. A request row holds the text id, category, the text and type-list hashes, the counts of gold, predicted, matched, unsupported and undeclared-type mentions, per-type counts, the status and the prompt and output hashes. It never holds the text or a gold mention, and it holds the reply only when `save_outputs` is set. The report bundle holds the usual manifest, raw measurements, JSON and CSV summaries and `entity-recognition-summary.json`, one entry per job with the origin and the licence of its test set, as the suite states them. The experiment opts out of the generic top-combinations table. A measured run in which every request succeeded enters the [top five](../../docs/RANKINGS.md#entity-recognition). Each suite has a table of its own there, and only runs with the same context, output cap and number of repetitions share it.

## Verification

```bash
python -m unittest tests.test_entity_recognition -v
python -m unittest discover -s tests
```

The tests cover the reply contract, strict and text-only matching, repeated and missing mentions, gold and fixture isolation from prompts, metric denominators, missing texts, suite tampering, BIO, IOB1 and FiNER-ORD conversion, the plans of all three OS examples and the exported fixture report. They are CPU-only; this change includes no measured model or GPU result.
