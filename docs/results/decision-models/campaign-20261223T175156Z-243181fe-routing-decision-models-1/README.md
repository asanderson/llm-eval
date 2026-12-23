# decision-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `decision-wsl-llama-cpp-1579b02-pplx-decider`. Experiment run: `routing-decision-models-1`. Measured code: `e5fc66944760d696916c91e8fe11e617b89e1e1f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](decision-models-summary.json)

## Pooled decision scores

Scores use the first measured request per unique task. Timing includes all measured repetitions. [Confusion, per-class recall, calibration and coverage](decision-models-summary.json)

| Case | Unique tasks | Measured requests | Accuracy | Macro-F1 | Mean Brier | Probability-bearing tasks |
|---|---:|---:|---:|---:|---:|---:|
| llama-cpp-pplx-decider | 2 | 6 | 1 | 1 | 9.009e-06 | 2 |

## Router provenance

The serving platform and version each router recorded. Placement notes and host attestations, where recorded, are in the [resolved configuration](resolved-config.json).

| Case | Hardware | Platform | Version | Model |
|---|---|---|---|---|
| llama-cpp-pplx-decider | raider-wsl | llama.cpp | llama.cpp 1579b02545274244eb159d204218d8dfab37baf0 | llm-eval-pplx-decider |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama-cpp-pplx-decider | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | llm-eval-pplx-decider | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | llm-eval-pplx-decider | coding | 3 | 0 | unavailable | 1 | 0.08802 | unavailable | `93a5da8310ac` |
| llama.cpp | llm-eval-pplx-decider | math | 3 | 0 | unavailable | 1 | 0.108 | unavailable | `93a5da8310ac` |

![Request latency](../../../../diagrams/results/decision-models/campaign-20261223T175156Z-243181fe-routing-decision-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
