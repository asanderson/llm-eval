# Categorization

[Top 5 model and server combinations by hardware and OS](../../docs/RANKINGS.md#categorization)

Classify text, transcripts, or previously produced visual evidence under a fixed, explicit taxonomy. A case evaluates a local model through Ollama's chat API or an OpenAI-compatible chat endpoint such as LM Studio, llama.cpp or ik_llama.cpp ([first runs on the last two](../../docs/results/README.md#categorization-summarization-and-visual-analysis-on-llamacpp-and-ik_llamacpp-windows-2026-12-15)). The labels describe the content being evaluated; they do not select a generator or routing policy.

The plugin supports `single-label` and `multi-label` modes. It records exact accuracy, macro/micro F1, class precision and recall, abstentions, invalid outputs, failed requests, missing tasks, and inference telemetry. The [original fixture suite](workloads/original-v1/suite.json) contains eight single-label and six multi-label tasks. Its six classes are `billing`, `account-access`, `delivery`, `scheduling`, `product-support`, and `unknown`.

**The shipped responses are deterministic software fixtures. They do not measure model quality, GPU performance, or model compatibility.** The original fictional texts are a small contract check, not a representative or independently held-out benchmark. The two visual-evidence records are authored fictional observations, not results from a vision model. Real execution uses the same inputs but obtains responses from the configured local server.

## Test data

The [six-class service taxonomy](workloads/original-v1/suite.json) has eight single-label and six multi-label items, including unknowns.

Add rare classes, overlapping labels, ambiguous and out-of-taxonomy cases plus text, transcripts and visual descriptions. Partition by original source. Publish label support, abstentions and coverage. Freeze thresholds on development data, then compare macro-F1, critical-class recall and exact-set accuracy. [Test-data reporting guide](../../docs/TEST_DATA.md).

## Run the fixture campaign

From the repository root, on Windows, Ubuntu, or WSL:

```bash
python -m pip install -e ".[telemetry,reporting]"
python -m llm_eval plan --campaign campaigns/categorization-smoke.json
python -m llm_eval run --campaign campaigns/categorization-smoke.json
```

No model server is used when `synthetic` is `true`. The fixture campaign has two jobs, one per mode, with one warmup and two measured responses per task. Requests remain marked synthetic, inference and token measurements remain `null`, and no outputs are retained by default. The fixture inventory is an execution placeholder; it is not evidence that the named Raider hardware was tested. Automatic publication is disabled.

The printed campaign directory contains the normal planner, worker, scheduler, and report artifacts. To regenerate an experiment report:

```bash
python -m llm_eval report --input results/CAMPAIGN/experiments/categorize-categorization-1
```

## Local model campaigns

| Host environment | Example campaign |
|---|---|
| Native Windows 11 | [raider-windows](../../configs/examples/categorization/raider-windows/campaign.json) |
| WSL2 / Ubuntu 26.04 | [raider-wsl](../../configs/examples/categorization/raider-wsl/campaign.json) |
| Native Ubuntu 26.04 | [raider-ubuntu](../../configs/examples/categorization/raider-ubuntu/campaign.json) |

Each campaign defines both modes for three candidate slots: Inkling2 Mini through Ollama, Gemma4 through LM Studio, and Muse through Ollama. These are editable example identities. No model download, load, or successful run is implied by a candidate name. The experiment accepts other explicitly identified local models; there is no publisher restriction in validation.

See the [copy-and-run instructions](../../configs/examples/categorization/README.md) to prepare a local case. `plan` accepts explicit `REPLACE_WITH_...` provenance placeholders so the examples can be inspected. Real execution refuses unresolved model revision, artifact hash, chat-template hash, backend version, quantization, placement, or served-model placeholders before making a request.

Models are served externally. Start the selected server and load the exact model before running its job. The experiment sends streamed chat requests to literal loopback HTTP endpoints, defaults to temperature zero, refuses model tool calls, and uses the shared deadline and response-size bounds. A case with `sampling: greedy` (temperature zero only) also sends the platform's penalty fields at their neutral values (`adapters.GREEDY_PENALTIES`, defined for Ollama, LM Studio, KoboldCpp, llama.cpp and ik_llama.cpp): otherwise LM Studio 0.4.30+2 applies a repeat penalty of 1.1, where Ollama 0.40.21 and KoboldCpp 1.126.1 apply none, and llama-server, at the commits checked for [model offloading](../model-offloading/README.md#sampling), applies none unless the GGUF's `general.sampling.penalty_repeat` sets one. On llama-server, `greedy` also switches the DRY and XTC samplers off, as that section explains. The default, `engine`, sends nothing beyond the seed and the temperature. With `greedy`, `request_options` may not set any of these fields. It never installs models or starts another job's server. `setup` uses the existing runtime setup workflow; the fixture case requests no runtime setup.

Every real case records the reported model revision and artifact SHA256, active template SHA256, backend build, quantization, context/output limits, placement notes, and hardware/OS selection. These are operator declarations: a supplied hash does not independently prove the identity of a model loaded by an external server. Keep the server's model selection and context settings fixed throughout a job. Backend-reported usage can be absent; missing usage stays unknown.

Windows and WSL on the same laptop must use the shared host reservation described in the [WSL walkthrough](../../docs/WSL_RAIDER_WALKTHROUGH.md#share-the-windows-physical-host-reservation). All examples use `physical_host_id: raider`; the WSL inventory also names the shared-lock placeholder to complete on that host. WSL measurements do not substitute for Windows host memory observations.

## Frozen suite contract

The suite is versioned JSON with `schema_version: 1`, an identifier, origin/license notes, one taxonomy, and tasks. Each taxonomy class has a canonical `id` and a description; `unknown_label` names an existing class. Class identifiers and definitions are provided to the model, while gold labels and canned fixture responses are never included in the prompt.

Each task has these fields:

| Field | Meaning |
|---|---|
| `id` | Unique task identifier across the suite |
| `mode` | `single-label` or `multi-label` |
| `category` | Reporting cohort, such as `transcript`, `text`, or `visual-evidence` |
| `input.kind` | `text`, `transcript`, or `visual-evidence` |
| `input.file` | UTF-8 source file, relative to the suite using forward slashes |
| `input.sha256` | SHA256 of the exact source bytes, including line endings |
| `input.upstream_output_sha256` | Optional hash identifying the prior output from which evidence was frozen |
| `input.source_media_sha256` | Optional original-media hash for a transcript or visual observation |
| `expected_labels` | Nonempty array of distinct canonical ground-truth class IDs |
| `fixture_response` | Literal canned response, required only for synthetic execution |

Input files must remain within the suite directory, use no symlinks, and contain at most 2 MiB of nonempty UTF-8 text. Validation checks every referenced file, even when the job selects only one mode. The planner pins the suite and every referenced source. The worker and resume workflow check the same pinned bytes. Execution verifies the exact source bytes used to construct the prompt. Changes to the taxonomy, gold labels, or fixtures change the suite hash.

To evaluate a prior transcription or visual-analysis output, freeze its relevant text into an input file, calculate its SHA256, select the corresponding input kind, and optionally record the prior output and original media hashes. This is an explicit input snapshot; the categorization job does not choose an earlier attempt automatically. The optional upstream/media hashes are lineage declarations, not independent verification of files that are not provided to this job.

To define a new taxonomy, add it and a separately labeled corpus in a new suite. Do not tune descriptions against this suite and then interpret its score as held-out performance. Compare models only on the same suite, taxonomy hash, prompts, mode, and generation settings.

## Freeze a held-out suite

The original suite is a pilot: its 14 items are public, and most eligible pairs tie on it. A held-out suite is frozen outside the repository from a local file of labelled rows. The helper reads local files only and downloads nothing. The [suite cards](../../docs/TEST_DATA.md#suite-cards) list the suites that exist.

```bash
python -m llm_eval.experiments.categorization.prepare --input PATH/rows.jsonl --taxonomy PATH/taxonomy.json \
  --output PATH/held-out --id held-out-v1 --frozen-on 2027-01-15 \
  --license "The licence of the rows, as their owners state it" --origin "Where the rows came from" \
  --sample 200 --seed 1 --source-field source
```

`rows.jsonl` holds one JSON object per item. `taxonomy.json` holds the `taxonomy` object of the [suite contract](#frozen-suite-contract): `id`, `unknown_label` and `classes`.

| Field of a row | Meaning |
|---|---|
| `id` | Unique task identifier |
| `mode` | `single-label` or `multi-label` |
| `kind` | `text`, `transcript`, or `visual-evidence` |
| `text` | The content to classify; it becomes the input file of the task |
| `labels` | The gold class IDs |
| `source` | The original source of the item, such as a conversation or a document. `--source-field` names another field |
| `category` | Optional reporting cohort; the kind when absent |

The helper writes one file per item under `held-out-v1/inputs/` in the output folder, then `held-out-v1/sources.json`, then `held-out-v1/suite.json`, and loads the suite with the loader of this experiment. `sources.json` holds the SHA-256 of the suite file and the id and source of every item, in the order of the tasks. The suite file does not name that file, so no run reads or publishes it. Keep it with the suite: a [paired analysis](../../docs/TEST_DATA.md#run-a-paired-analysis) resamples whole sources and needs the source of each item. A suite that does not load is removed again. It refuses three things: an output folder inside a checkout of this repository, a suite folder that already holds files, and a row without a source or with a source that begins or ends with whitespace.

`--sample N` draws whole sources. The sources are put in the order of the SHA-256 of the seed and the source name, and are taken in that order until at least N rows are reached. All rows of a taken source stay in the suite, so it can hold more than N rows. Without `--sample` every row is kept. The same input and arguments give the same bytes. The freeze date comes from `--frozen-on` and never from the clock.

The helper prints a suite card as JSON: role `held-out`, location `outside`, the item count, the number of distinct sources, the split rule in one or two sentences, the freeze date, the licence, the origin and the SHA-256 of the suite file, which is the suite hash that request rows record. The card holds no text and no label. Add it to `catalog/suites.json` and run `python scripts/suite_cards.py` ([suite cards](../../docs/TEST_DATA.md#suite-cards)). `--source-unit` sets what the card calls one source; the default is `original sources`. Size the suite before you freeze it: see [Freeze a held-out suite](../../docs/TEST_DATA.md#freeze-a-held-out-suite) in the test-data guide.

A run on the new suite is a comparison version of its own and never shares a table with the pilot. It takes the tables of this experiment for both label modes at once: when five pairs are eligible on it in the combined table, with the same context and output limits in both modes ([selection rules](../../docs/RESULTS.md#how-the-top-five-are-selected)). Until then the new suite stands behind the pilot in both label modes: the pilot keeps the combined table and the first place among the tables by workload, and the runs on the new suite have tables of their own there.

## Response contract

The only accepted output is one JSON object containing exactly `labels` and `abstain`:

```json
{"labels":["billing"],"abstain":false}
```

In `single-label` mode, a non-abstaining response contains exactly one class. In `multi-label` mode it contains every applicable class, in any order. Labels are compared as a set; spelling and case must exactly match the canonical IDs. Duplicate labels, invented IDs, duplicate JSON object keys, nonboolean abstention values, prose, rationale fields, and Markdown fences are invalid output. The scorer does not search free text for a label.

`unknown` is a normal scored class for content outside the taxonomy. It must appear alone, including in multi-label mode. Abstention has a different meaning:

```json
{"labels":[],"abstain":true}
```

Abstention is structurally valid but is never a correct classification. Empty labels with `abstain: false` are invalid. Unknown predictions, abstentions, invalid predictions, request errors, and wholly missing planned tasks are reported separately.

## Default lane: JSON output

The reply is one JSON object, so the default lane of this experiment asks the server for JSON output. The [top five](../../docs/RANKINGS.md#categorization) rank a model file on a server by its JSON-lane run when it has one ([rule](../../docs/RESULTS.md#default-lane-and-exclusion-counts)). A case is in the JSON lane when its `config.request_options` hold one of these options.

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

This `json_schema` object is copied from a published LM Studio JSON-lane job of this experiment, `muse-glimmer-1.5-30b-json` in [this resolved configuration](../../docs/results/categorization/campaign-20261223T204442Z-68cae3a3-categorization-categorization-1/resolved-config.json). It asks for a JSON object and does not describe the response contract: the scorer checks the fields as before. A `response_format` of type `json_object` counts as the JSON lane too. The placement notes of that job record that LM Studio rejects that type, which is why the job sent `json_schema`.

By convention the model label of a JSON-lane case ends in `-json`: set `identity.model` to the label of the plain case plus `-json`, as the [entity-recognition examples](../entity-recognition/cases/ollama-gemma4-31b.example.json) do. `config.model_id` can stay, because a label may extend it by a suffix. Keep `config.model_sha256`: the hash is what makes the two cases one model file. Record the option in `placement_notes` as a controlled setting of the case.

A case without such an option is in the plain lane. The example cases under `cases/` are plain-lane cases; add the option to your copy. A plain-lane run stays in the index and in its report. It is diagnostic for a model file and server that also has a JSON-lane run on the same workload version, and earns no place there. A pair that has plain-lane runs only is ranked by them.

## Scores and denominators

The primary score uses the first measured response per task. A later correct repetition cannot hide an earlier error. Warmups and superseded attempts remain in raw data but do not affect primary scores. The metadata records planned tasks before requests begin, so a task with no measured response after interruption is still counted as missing.

- **Accuracy** is the fraction of all planned tasks whose accepted predicted label set exactly equals the gold label set. A partial multi-label match receives no exact-match credit.
- **Class precision/recall/F1** use task-level true positives, false positives, and false negatives. Failed, malformed, missing, and abstained responses predict no classes, leaving all their gold labels as false negatives.
- **Macro-F1** averages F1 over the entire fixed taxonomy, including `unknown`. A class with no true or predicted positives has F1 zero; the report includes the class count and support so this convention is visible.
- **Micro-F1** pools TP, FP, and FN across all classes. It gives partial credit for correctly predicted labels in multi-label tasks. With abstentions or failed requests it can differ from single-label accuracy, because an unaccepted response contributes false negatives without an invented positive class.
- **Accepted accuracy and coverage** describe valid non-abstaining responses. They supplement the score over all planned tasks; they do not replace its denominator.

Single-label confusion tables include `<abstain>`, `<invalid>`, `<error>`, and `<missing>` columns. Multi-label reports use the per-class TP/FP/FN counts instead of a multiclass confusion matrix. Counts of distinct tasks and distinct source hashes remain visible when several tasks reuse content.

**Truncated predictions** are the invalid predictions that the server cut for length: the request ended with finish reason `length`, as when a reply reaches the output cap `max_output_tokens`, and the reply did not meet the output contract. The report table shows their count in parentheses after the invalid count, and `categorization-summary.json` records it as `truncated_predictions`. A truncated prediction stays invalid in every score. The count separates a cap that the model exhausted, for example on hidden reasoning, from a complete reply in the wrong format. It does not show that a higher cap would have given a valid or a correct answer.

Latency and token distributions use all successful measured repetitions, including a well-formed incorrect response or abstention. Warmups, failed/invalid requests, and all synthetic responses are excluded. Available metrics include request wall time, first output, first visible output, backend decode/prefill rates, load duration, and token counts. Unavailable observations remain `null`; the number of measurements contributing to each median/p95 is explicit. The telemetry sampler records host and backend process observations when available.

## Output cap cohort

A model that reasons before it answers can spend output tokens on the reasoning. Where the server counts them against `max_output_tokens`, a cap of 128 tokens can end the reply before the answer. A reply that is cut at the cap says that the cap was exhausted. It does not say what the model would have answered. The cohort for such a model is the same case at three caps: 128, 512 and 1,024 output tokens.

| Output cap | Example case | Alias |
|---:|---|---|
| 128 | [ollama-inkling2-mini.example.json](cases/ollama-inkling2-mini.example.json) | `ollama-inkling2-mini` |
| 512 | [ollama-inkling2-mini-cap512.example.json](cases/ollama-inkling2-mini-cap512.example.json) | `ollama-inkling2-mini-cap512` |
| 1,024 | [ollama-inkling2-mini-cap1024.example.json](cases/ollama-inkling2-mini-cap1024.example.json) | `ollama-inkling2-mini-cap1024` |

The two new cases differ from the first in `id` and `max_output_tokens` only. Declare the cohort for another model in the same way: copy its case, change these two fields, and keep everything else, the model label included. For the [default lane](#default-lane-json-output), add the same JSON option to all three cases. Run each cap in both modes.

Each cap ranks apart. The comparison digest of the top five holds the output cap, so the runs at 512 tokens are a comparison version of their own, and so are the runs at 1,024. The expandable tables show each version; the combined ranking uses the version of each mode with the most pairs, and only when their limits match ([selection rules](../../docs/RESULTS.md#how-the-top-five-are-selected)).

To compare the caps request by request, run this from the repository root:

```bash
python scripts/output_cap_cohort.py --experiment categorization
python scripts/output_cap_cohort.py --experiment categorization --worklist
```

The first command pairs the published jobs that agree in hardware, system, server, model ID, lane, mode, suite, context and repetition schedule and differ in the output cap. For the requests that were cut at the lowest cap it shows how many are correct, wrong, still cut, invalid or in error at each higher cap. `--worklist` lists the configurations whose job at their highest published cap still has requests cut at the cap. No such cohort has been measured yet.

## Exported evidence

Each attempt writes `requests.jsonl`, `metadata.json`, and `telemetry.json`. Requests contain source, taxonomy, suite, prompt, output, and measurement-setting hashes, canonical gold/predicted IDs, status, repetition, and warmup/synthetic flags. Metadata includes the planned task denominator and operator-provided model provenance. Source text and generated output are absent from default report exports; `save_outputs` and the campaign's report-output setting are explicit controls for retaining them.

The normal report bundle contains the manifest, resolved configuration, raw measurements, JSON/CSV generic summaries, a latency chart, and `categorization-summary.json`. The categorization supplement supplies the accuracy/F1 table, per-class metrics, confusion, unknown/abstention/error/missing coverage, and timing distributions. Generic summary quality-pass rates count measured requests, while the supplement's accuracy counts distinct tasks. The experiment opts out of the generic top-combinations ranking.

## Verification

```bash
python -m unittest discover -s tests -p test_categorization.py -v
python -m unittest discover -s tests
```

Tests cover strict output parsing, taxonomy validation, source-byte tampering, gold/fixture isolation from prompts, single/multi-label metric arithmetic, abstentions, errors, missing planned tasks, first-repetition selection, all three OS plans, and deterministic report/manifest exports. Shared adapter tests exercise local streaming protocols; content-runner tests cover failure accounting and provenance guards. These are CPU-only software tests; this change includes no measured model or GPU result.
