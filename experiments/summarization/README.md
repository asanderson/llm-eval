# Summarization

[Top 5 model and server combinations by hardware and OS](../../docs/RANKINGS.md#summarization)

Compare local models on summaries of frozen source text, transcripts or prepared
visual evidence. The experiment uses the existing campaign planner, hardware
binding, repeated requests, telemetry, report bundle and publication workflow.
Ollama and the OpenAI-compatible chat endpoints of LM Studio, KoboldCpp, llama.cpp
and ik_llama.cpp have been measured through the existing streaming adapter;
ik_llama.cpp `40d4ad0` returns Muse Glimmer 30B's reasoning as part of the answer,
which the output contract rejects ([runs of 2026-12-15](../../docs/results/README.md#categorization-summarization-and-visual-analysis-on-llamacpp-and-ik_llamacpp-windows-2026-12-15)),
and does not start with Muse Glimmer 1.5 30B, which [`4b410dc` runs](../../docs/results/README.md#muse-glimmer-15-30b-on-newer-ik_llamacpp-and-koboldcpp-windows-and-wsl2-2026-12-24). CPU inference and CPU/GPU spillover are valid cases.

**This experiment measures automated proxies, not factual correctness.** It
reports ROUGE-L, key-fact phrase coverage, citation identifier validity and word
budget compliance. Factuality, omissions, negation, attribution and chronology
remain subject to human review. A summary can pass all proxy checks while making
an unsupported claim; a correct paraphrase can have a low lexical score.

## Test data

[Four CC0 documents](workloads/original-v1.json) cover a corrected decision, incident timeline, meeting actions and a technical lesson. Published lexical, key-fact and citation checks are proxies.

Add rights-cleared short and long sources across domains with distractors, negation, dates and corrected numbers. Split by original source. Annotate required facts with evidence spans and acceptable paraphrases. Blind-grade cited claim support, omissions and contradictions in free-text and structured modes. [Test-data reporting guide](../../docs/TEST_DATA.md).

## Run the fixture campaign

From the repository root, in PowerShell or a POSIX shell:

```sh
python -m pip install -e ".[telemetry,reporting]"
python -m llm_eval plan --campaign campaigns/summarization-smoke.json
python -m llm_eval run --campaign campaigns/summarization-smoke.json --output results/summarization
```

The four original English cases cover meeting actions, an incident timeline, a
technical lesson and a corrected decision. They contain fictional source
segments, editorial references and explicit response fixtures. Their timestamps
are illustrative. They are not measured transcripts or evidence about any model.

`fixture` mode requires `synthetic: true`. It does not contact a server or sample
hardware. All inference latency, token and throughput fields remain `null`.
Each case runs one warmup and three measured repetitions; this checks the entire
worker/report path without turning repeated fixture answers into independent
quality samples. The four sources produce 16 request records and four primary
quality observations.

The generated report includes `summarization-summary.json`, an experiment-specific
Markdown table, standard summary JSON/CSV, redacted raw records, resolved config
and the existing integrity manifest. No generic model ranking is generated.

## Run a local model

`evaluate` mode requires `synthetic: false` and an already-running local server.
The harness neither installs a backend nor starts or downloads a model. Use a
literal loopback endpoint such as `127.0.0.1`; remote hosted APIs are excluded.

Examples are provided for all three Raider environments:

| Environment | Ollama campaign | LM Studio campaign |
|---|---|---|
| Native Windows 11 | [Windows Ollama](../../configs/examples/summarization/raider-windows/campaign-ollama.json) | [Windows LM Studio](../../configs/examples/summarization/raider-windows/campaign-lmstudio.json) |
| WSL2 Ubuntu 26.04 | [WSL Ollama](../../configs/examples/summarization/raider-wsl/campaign-ollama.json) | [WSL LM Studio](../../configs/examples/summarization/raider-wsl/campaign-lmstudio.json) |
| Native Ubuntu 26.04 | [Ubuntu Ollama](../../configs/examples/summarization/raider-ubuntu/campaign-ollama.json) | [Ubuntu LM Studio](../../configs/examples/summarization/raider-ubuntu/campaign-lmstudio.json) |

The editable model slots use the existing repository's Inkling2 Mini 26B, Gemma4
31B and Muse Glimmer 30B candidates. They reflect the requested non-Chinese model
preference without imposing an origin restriction on custom suites or models.
They do not assert that every quantization fits the laptop or every backend
version supports the selected artifact. Inspect the [model catalog](../../docs/MODELS.md)
and [platform guide](../../docs/PLATFORMS.md), and verify the exact loaded artifact.

Keep machine-specific changes under ignored `configs/local/`, so real worker
preflight can verify a clean tracked checkout:

1. Copy one environment directory to `configs/local/summary-run/`, retaining its
   `inventory.json` and the desired `campaign-*.json` file.
2. Copy the matching file from [cases](cases) to
   `configs/local/summary-run/case.json`. Set its `parameters.suite` to
   `../../../experiments/summarization/workloads/original-v1.json` or the absolute
   path of your own suite. In the copied campaign, set `cases` to `["case.json"]`.
3. Fill every `REPLACE_...` field with observed values. `served_model` is the
   identifier actually loaded by the server. Record the exact source revision,
   model artifact SHA256, effective chat template SHA256, backend version,
   quantization and CPU/GPU layer, KV-cache and memory settings. For multi-file
   weights, use the SHA256 of a stable manifest of all weight files and document
   its definition in `placement_notes`. These are declared provenance, not an
   automatic attestation of the server's loaded weights.
4. Set matching `identity.harness` and `config.platform`. `identity.model` must
   equal `config.model_id` or append a quantization suffix. Choose context and
   output budgets that the loaded server actually honors. No input is silently
   truncated by this plugin, and the configured context is not a measured token
   count. An overlong input may be refused or truncated by a backend; inspect
   server behavior before accepting a run.
5. Start the selected server in the selected environment and run one backend
   campaign at a time. The examples use 16,384 configured context tokens, at most
   768 output tokens, seed 7 and temperature 0. A case with `sampling: greedy`
   (temperature 0 only) also sends the platform's penalty fields at their neutral
   values (`adapters.GREEDY_PENALTIES`, defined for Ollama, LM Studio, KoboldCpp,
   llama.cpp and ik_llama.cpp): otherwise LM Studio 0.4.30+2 applies a repeat
   penalty of 1.1, where Ollama 0.40.21 and KoboldCpp 1.126.1 apply none, and
   llama-server, at the commits checked for
   [model offloading](../model-offloading/README.md#sampling), applies none
   unless the GGUF's `general.sampling.penalty_repeat` sets one. On
   llama-server, `greedy` also switches the DRY and XTC samplers off, as that
   section explains. The default, `engine`, sends nothing beyond the seed and
   the temperature. With `greedy`, `request_options` may not set any of these
   fields. Optional `backend_pid` enables backend process-tree memory sampling.
   Record placement yourself; this plugin does not certify GPU residency or the
   number of offloaded layers.

```sh
python -m llm_eval plan --campaign configs/local/summary-run/campaign-ollama.json
python -m llm_eval run --campaign configs/local/summary-run/campaign-ollama.json --output results/summarization
```

For LM Studio, substitute `campaign-lmstudio.json`. To evaluate Muse, copy
[its case](cases/ollama-muse.example.json) instead and use the Ollama campaign.
Example placeholders are accepted by offline planning and rejected before any
model request. `timeout_s` includes server loading/prefill; increase it for slow
CPU spillover rather than discarding failed tasks.

The Windows and WSL inventories name the same physical host and shared lock
directory (`C:/Users/Public/llm-eval-locks` and its `/mnt/c/...` view). Ensure both
can write that directory. A WSL loopback endpoint must be reachable within WSL;
use a server there or configure supported mirrored networking explicitly. See
the [WSL walkthrough](../../docs/WSL_RAIDER_WALKTHROUGH.md). Native Linux uses its
local lock directory. Sensor scope and unavailable measurements retain the
existing telemetry limitations, including WSL's exclusion of Windows host RAM.

## Bring a transcript or document

The plugin consumes **prepared source segments**, not an MP4 container. Extract
audio and transcribe it with the transcription experiment or another local ASR
tool; optionally add visual observations from a separate frame analysis. Keep
each input stage fixed when comparing summarizers so changes in ASR do not get
attributed to the summary model. Source segments may also be document paragraphs.

Store each task's input in a UTF-8 JSON file next to its suite:

```json
{
  "language": "en",
  "segments": [
    {"id": "s1", "text": "Mina will send the revised plan by Friday.", "start_ms": 0, "end_ms": 3000},
    {"id": "s2", "text": "The release was postponed.", "start_ms": 3000, "end_ms": 5000}
  ]
}
```

Segment IDs must be unique lowercase identifiers. Timestamps are optional for
documents; timed segments require both integer millisecond fields, positive
intervals and nondecreasing start times. Overlapping intervals are allowed.
Optional `media_sha256` and `upstream_output_sha256` record the original media
and exact upstream output used to prepare the segments. Their identity is
preserved in metrics, but the plugin cannot prove that the upstream extraction
or transcription is accurate. The source file itself is always hash-verified.

Copy [the original suite](workloads/original-v1.json) and replace its tasks.
Each task supplies `id`, `category`, a relative source path and SHA256,
`reference_summary`, `key_facts` with alternative phrases, and a `word_budget`.
`fixture_response` is optional for real evaluation and required for fixtures.
The suite declares `schema_version: 1`, an ID, license and provenance. Gold
references, fact phrases and fixture responses are **never included in prompts**.

Source paths stay within the suite directory; traversal, symlinks and altered
hashes are rejected. A suite allows 1–128 tasks, each with 1–4096 segments and
1–64 key facts. Every suite/source file is bounded to 2 MiB. Reference summaries
are bounded to 4096 characters. Long videos should be divided into declared
windows that fit the chosen context. This version does not automatically chunk,
retrieve or merge a long video's summaries; define a separate evaluated task if
you want to compare a second-stage summary.

For a custom suite, annotate gold references independently of the model being
tested. Include important dates, quantities, decisions, uncertainty, corrections,
speaker attribution and negative statements. Keep several semantically correct
phrase alternatives where useful. Original fixtures are small pipeline checks;
they cannot establish which model is most accurate for your recordings.

## Output and scoring contract

The model must return only this JSON shape:

```json
{"bullets":[{"text":"Mina will send the revised plan by Friday.","source_ids":["s1"]}]}
```

Prose wrappers, duplicate JSON keys, extra fields, duplicate citation IDs and
nonfinite numbers are invalid. At most 64 nonempty bullets are accepted. An
empty citation list is parseable but fails citation coverage. A structurally
invalid answer fails the attempt; a well-formed but incorrect answer remains a
completed request with failed proxy checks.

| Metric | Definition and limit |
|---|---|
| ROUGE-L | Whole-summary longest common subsequence against the editorial reference, with precision/recall/F1. Unicode NFKC, case folding, word tokens, no stemming, no sentence-level ROUGE-Lsum. Scores depend on reference wording. |
| Key-fact recall | Covered annotated facts / all annotated facts. A fact is covered if an alternative token phrase appears contiguously within one bullet. No substring or cross-bullet matches. Negated or misattributed phrases can still match. |
| Citation coverage | Bullets with at least one citation and only known source IDs / all bullets. Known IDs do not prove the cited segment supports the claim. Unknown IDs are counted separately. |
| Length | Summary/source word counts, compression ratio and compliance with the declared word budget. Shorter is not automatically better. |
| Proxy pass | Valid format, all key facts matched, every bullet cited with known IDs, and word budget satisfied. This is not factuality approval. |

Primary quality metrics use the **first measured response per distinct task**,
including an error or invalid answer. A later successful repetition cannot erase
that failure. Pre-request task metadata retains completely missing tasks after
interruption. Key-fact recall is weighted by fact counts; ROUGE-L and citation
coverage are macro averages over all tasks, assigning zero to failed/missing
tasks. All successful measured repetitions contribute timing. The generic report
also shows per-request proxy passes, which have a different denominator from the
experiment's per-task table. `distinct_sources` separately counts unique source
SHA256 values; multiple task IDs may legitimately evaluate different summary
objectives over the same source. Warmups and superseded attempts are excluded.

A case with `vary: seed` is a [variability
lane](../../docs/METHODOLOGY.md#repetitions-and-the-variability-lane): the
measured trials of a task run with seeds of their own (`seed` + trial) at a
temperature above 0, with at least four trials. Quality stays the first trial.
The report then has a second table with the tasks that pass every trial and
those that pass at least one, over all planned tasks, and the summary records
them under `variability`. `cases/ollama-inkling2-mini-vary-seed.example.json`
differs from the ordinary example in these settings only: five trials at
temperature 0.7, which stands for the temperature of the deployment. A lane job
is not ranked. No lane has run.

The experiment table also counts the invalid tasks and, in parentheses, the
**truncated** ones: invalid answers that the server cut for length, where the
request ended with finish reason `length`, as when an answer reaches the output
cap `max_output_tokens`. `summarization-summary.json` records them as
`invalid_tasks` and `truncated_tasks`. A truncated answer stays a failed task.
The count separates a cap that the model exhausted, for example on hidden
reasoning, from a complete answer in the wrong format. It does not show that a
higher cap would have given a valid answer.

Review all generated summaries for supported facts, major omissions, negation,
attribution and chronological consistency. To retain outputs locally, set case
`save_outputs: true`; by default only output hashes and metrics are stored. To
include saved outputs in a report, also set campaign `reporting.include_outputs:
true`. Default reports redact bodies. This version records review as pending; it
does not implement a signed human adjudication or LLM-judge workflow. A blind
review of a sample of outputs, which measures how far the proxy agrees with a
reader, is described under [Calibrate the proxy against a blind
review](#calibrate-the-proxy-against-a-blind-review).

## Default lane: JSON output

The answer is one JSON object, so the default lane of this experiment asks the
server for JSON output. The [top five](../../docs/RANKINGS.md#summarization)
rank a model file on a server by its JSON-lane run when it has one
([rule](../../docs/RESULTS.md#default-lane-and-exclusion-counts)). A case is in
the JSON lane when its `config.request_options` hold one of these options.

On Ollama:

```json
"request_options": {"format": "json"}
```

On the OpenAI-protocol servers (LM Studio, llama.cpp, ik_llama.cpp, KoboldCpp):

```json
"request_options": {
  "response_format": {
    "type": "json_schema",
    "json_schema": {
      "name": "answer",
      "schema": {
        "type": "object"
      }
    }
  }
}
```

This `json_schema` object is copied from a published LM Studio JSON-lane job of
this experiment, `muse-glimmer-1.5-30b-json` in [this resolved
configuration](../../docs/results/summarization/campaign-20261223T205158Z-f3901261-summarization-summarization-1/resolved-config.json).
It asks for a JSON object and does not describe the output contract: the scorer
checks the bullets and their citations as before. A `response_format` of type
`json_object` counts as the JSON lane too. The placement notes of that job
record that LM Studio rejects that type, which is why the job sent
`json_schema`.

By convention the model label of a JSON-lane case ends in `-json`: set
`identity.model` to the label of the plain case plus `-json`, as the
[entity-recognition examples](../entity-recognition/cases/ollama-gemma4-31b.example.json)
do. `config.model_id` can stay, because a label may extend it by a suffix. Keep
`config.model_sha256`: the hash is what makes the two cases one model file.
Record the option in `placement_notes` as a controlled setting of the case.

A case without such an option is in the plain lane. The example cases under
[cases](cases) are plain-lane cases; add the option to your copy. A plain-lane
run stays in the index and in its report. It is diagnostic for a model file and
server that also has a JSON-lane run on the same workload version, and earns no
place there. A pair that has plain-lane runs only is ranked by them.

## Output cap cohort

The examples cap the answer at 768 output tokens. A model that reasons before
it answers can spend output tokens on the reasoning. Where the server counts
them against `max_output_tokens`, the cap can end the reply before the summary
is complete. The count of truncated tasks shows that a reply was cut. It does
not show what a higher cap would have given.

The cohort for such a model is the same case at three caps: 128, 512 and 1,024
output tokens. Copy the case, change `id` and `max_output_tokens`, and keep
everything else, the model label included. For the default lane, add the same
JSON option to all three cases. A cap below the length of a complete summary
cuts every reply, with or without reasoning: compare the lowest cap with the
word budgets of the suite before you read its truncated tasks as an effect of
reasoning.

Each cap ranks apart. The comparison digest of the top five holds the output
cap, so the runs at each cap are a comparison version of their own and never
share a table. The page shows the version with the most model and server pairs
([selection rules](../../docs/RESULTS.md#how-the-top-five-are-selected)).

To compare the caps request by request, run this from the repository root:

```sh
python scripts/output_cap_cohort.py --experiment summarization
python scripts/output_cap_cohort.py --experiment summarization --worklist
```

The first command pairs the published jobs that agree in hardware, system,
server, model ID, lane, mode, suite, context and repetition schedule and differ
in the output cap. For the requests that were cut at the lowest cap it shows how
many are correct, wrong, still cut, invalid or in error at each higher cap.
Correct and wrong are the proxy checks of each request. `--worklist` lists the
configurations whose job at their highest published cap still has requests cut
at the cap. No such cohort has been measured yet.

## Calibrate the proxy against a blind review

The [top five](../../docs/RANKINGS.md#summarization) rank a model and server by
the proxy pass rate. Whether a summary that passes the proxy is one that a
reader would accept is a separate question. This section describes how to
answer it for a sample: draw outputs blind, have them reviewed with a fixed
rubric, and compare the reviewers with the proxy. The state of the proxy is
recorded in [catalog/proxy-calibration.json](../../catalog/proxy-calibration.json).
The [selection rules](../../docs/RESULTS.md#how-the-top-five-are-selected) say
what that state is today and how the top five show it.

### Save the outputs

Published bundles hold the hash of each reply and no text. Rerun the cases to
be sampled with `save_outputs: true`. Each attempt then keeps its replies in
`requests.jsonl` in its attempt directory under `results/`, which git ignores.
Raw report records that were built with `reporting.include_outputs: true` hold
the text too.

### Draw the sample

Run this from the repository root. `--requests` takes one file or more.

```sh
python -m llm_eval.experiments.summarization.calibrate sample \
  --requests ATTEMPT_DIR/requests.jsonl OTHER_ATTEMPT_DIR/requests.jsonl \
  --suite experiments/summarization/workloads/original-v1.json \
  --output PRIVATE_DIR/summary-review --seed 7 --size 30
```

A candidate is a measured request, no warmup and no fixture row, that
succeeded with a valid summary and whose text was saved. Equal outputs of one model on one task count
once, so the repetitions of a greedy run add nothing. The command reads the
model of a row from `metadata.json` beside a `requests.jsonl`, or from the
metadata record of the same job in raw report records. `--model NAME=FILE`
names the model of a file that has neither. A file without output text is
refused.

The sample is stratified by proxy outcome and by model. The size is split as
evenly as possible between the outputs that pass the proxy and those that fail
it. Within each outcome the draw goes round the models and takes one output per
model per round. The order of models and outputs is the order of the SHA-256 of
the seed and their name, so the same seed and the same files give the same
sample on every system. A size above the number of candidates takes them all.

The command writes three files into `--output`. It refuses a folder inside a
checkout of this repository and a folder that holds files.

| File | Who gets it | What it holds |
|---|---|---|
| `packet.json` | each reviewer | Per item an opaque `item_id`, the source segments with their IDs as the model saw them and the bullets of the summary with their citations. The items are in a shuffled order. Nothing names a model, a server, a job, a time or the proxy outcome. |
| `review-template.json` | each reviewer | An empty review file for this packet. |
| `key.json` | the operator only | The digest of the packet, the seed, the sampling table by proxy outcome and model, and per item the model, job, attempt, task, repetition, output hash and what the proxy found. |

The review is blind only while `key.json` stays with the operator. The packet,
the key and the review files stay outside the repository. They are never
published.

The blindness has two more limits, which the packet cannot remove. First, a
reviewer sees the citations and the length of a summary, and they are two of
the three conditions of the proxy; the word budget itself is not in the packet.
Second, the pilot suite, the scorer and the published request records are
public. With them a reviewer could recompute the proxy outcome of an item, or
match an item to a model and server by the counts of its reply. Tell the
reviewers not to open the repository or its published results while they
review. The report states both limits. A sample from a
[held-out suite](../../docs/TEST_DATA.md#freeze-a-held-out-suite) removes the
recomputation; matching by counts stays possible once the sampled runs are
published.

### The rubric

The rubric has the version `summarization-review-1` (`RUBRIC_VERSION`). The
reviewer reads the whole source of an item, then each bullet, and fills six
fields. A review file has no free text.

| Field | What the reviewer records |
|---|---|
| `supported_claims` | The bullets whose whole claim the source states. Read the cited segments first, then the rest of the source. A claim that the source supports only in part is not supported. |
| `unsupported_claims` | The other bullets: the source contradicts the claim or does not state it. The two counts add up to the bullets of the summary. |
| `omissions` | The key points of the source that no bullet states. A key point is a decision, an action with its owner, a date or deadline, an amount, a correction of an earlier statement, or a stated negative such as that no data was lost. Count each key point once. |
| `critical_errors` | The unsupported claims that reverse or invent a fact that a reader would act on: an owner, a date, an amount, a decision or a negation. Never more than the unsupported claims. |
| `corrections_needed` | `true` when an editor would have to change the summary before passing it on. It is always `true` when a claim is unsupported or a key point is omitted. It is also `true` for a fault that the counts do not hold, such as events in the wrong order. |
| `verdict` | `pass` when no correction is needed and there is no critical error. Otherwise `fail`. |

The reviewer does not judge the word budget or the form of the citations.
Those are checks of the proxy. A claim that the source supports counts as
supported even when the bullet cites another segment. The command refuses a
review file that breaks one of these rules, so two reviewers apply the same
pass rule.

### Review

Give each reviewer `packet.json` and a copy of `review-template.json`. A
reviewer fills the six fields of each item and sets `reviewer_token` to the 32
hexadecimal characters that the operator assigned. The token is random. It is
no name and no hash of one. Use two reviewers where possible. Each reviews
alone and does not see the other's file. A review may cover a part of the
packet: an item without an entry counts as not reviewed.

### Report

```sh
python -m llm_eval.experiments.summarization.calibrate report \
  --key PRIVATE_DIR/summary-review/key.json \
  --review PRIVATE_DIR/reviewer-a.json --review PRIVATE_DIR/reviewer-b.json \
  --output-root .
```

The command takes one or two human reviews. It writes
`docs/results/proxy-calibration/summarization.md` and its twin
`summarization.json` below the checkout that `--output-root` names. It keeps a
report that is already there and stops, unless `--replace` is given: a decision
in the catalog may hold the figures of that report. The report is the one thing
that is published, and it holds counts only:

- the sample: the seed, the size, and per proxy outcome the candidates, the
  outputs drawn and the number of models;
- the reviewed denominator: how many of the distinct valid outputs were
  reviewed. Every other output is still awaiting human review;
- the confusion table of proxy against reviewer, raw agreement and Cohen's
  kappa, and the same for each reviewer when there are two;
- the agreement of the two reviewers with each other, over the outputs that
  both judged;
- the means of critical errors, omissions and unsupported claims by proxy
  outcome.

When two reviewers give one output different verdicts, the output counts as not
agreed. It is left out of the comparison with the proxy, and the report gives
the count. Models appear as a count and never by name: a sample of this size
says nothing about one model. Reviewers appear as A and B.

### Decide

The report does not decide. The owner of the repository reads it and records
one of three decisions in `catalog/proxy-calibration.json`: `keep`, `re-weight`
or `demote`. The entry then holds the date, the path of the report and five
figures copied from `summarization.json`: `reviewed_items`, `sampled_from`,
`reviewers`, `raw_agreement` and `kappa`. A `re-weight` entry also needs a
`note` that says what changes. `python -m llm_eval rank-results` refuses an
entry whose figures differ from the published report; with matching figures it
rewrites the paragraph of the tables. A demoted proxy stays in the reports as
a diagnostic, and its table is labelled as candidates only.

## Validation

```sh
python -m unittest discover -s tests -p test_summarization.py -v
python -m unittest discover -s tests -p test_summarization_calibrate.py -v
python -m unittest discover -s tests -p test_content_common.py -v
```

Tests cover known ROUGE values, normalization, lexical false positives, citation
and length checks, strict JSON, frozen sources, prompt leakage, mode validation,
failure/missing-task denominators, all OS example plans, and a real scheduler →
worker → report fixture campaign with resume and bundle-integrity checks. Shared
tests cover local endpoint/config validation, provenance refusal, error records,
synthetic isolation, settings fingerprints and explicit output export.

These software checks run without model weights or a GPU. Read the [published summarization measurements](../../docs/results/index/experiment/summarization.md) for model-specific proxy scores and timings. Human factuality review is recorded separately.
