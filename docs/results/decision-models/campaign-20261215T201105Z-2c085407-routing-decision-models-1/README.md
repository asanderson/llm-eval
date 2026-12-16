# decision-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `decision-step6-ik-llama-cpp-40d4ad0-nimble-v3`. Experiment run: `routing-decision-models-1`. Measured code: `7d72dc4f68ca469c3d977f0db4b722f9fa3751f7`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](decision-models-summary.json)

## Pooled decision scores

Scores use the first measured request per unique task. Timing includes all measured repetitions. [Confusion, per-class recall, calibration and coverage](decision-models-summary.json)

| Case | Unique tasks | Measured requests | Accuracy | Macro-F1 | Mean Brier | Probability-bearing tasks |
|---|---:|---:|---:|---:|---:|---:|
| ik-llama-cpp-nimble-v3 | 2 | 6 | 1 | 1 | 9.107e-09 | 2 |

## Router provenance

The serving platform and version each router recorded. Placement notes and host attestations, where recorded, are in the [resolved configuration](resolved-config.json).

| Case | Hardware | Platform | Version | Model |
|---|---|---|---|---|
| ik-llama-cpp-nimble-v3 | raider-windows | ik_llama.cpp | ik_llama.cpp 40d4ad0bf0febae50bf9893b9ea82cbe8799402d | llm-eval-nimble-v3 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik-llama-cpp-nimble-v3 | raider-windows | windows-11-native | ik_llama.cpp | llm-eval-nimble-v3 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | llm-eval-nimble-v3 | coding | 3 | 0 | unavailable | 1 | 0.05157 | unavailable | `ad4c187debcb` |
| ik_llama.cpp | llm-eval-nimble-v3 | math | 3 | 0 | unavailable | 1 | 0.06438 | unavailable | `ad4c187debcb` |

![Request latency](../../../../diagrams/results/decision-models/campaign-20261215T201105Z-2c085407-routing-decision-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
