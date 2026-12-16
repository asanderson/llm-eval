# decision-models results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `decision-step6-llama-cpp-1579b02-clef-flash`. Experiment run: `routing-decision-models-1`. Measured code: `7d72dc4f68ca469c3d977f0db4b722f9fa3751f7`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](decision-models-summary.json)

## Pooled decision scores

Scores use the first measured request per unique task. Timing includes all measured repetitions. [Confusion, per-class recall, calibration and coverage](decision-models-summary.json)

| Case | Unique tasks | Measured requests | Accuracy | Macro-F1 | Mean Brier | Probability-bearing tasks |
|---|---:|---:|---:|---:|---:|---:|
| llama-cpp-clef-flash | 2 | 6 | 1 | 1 | 0.0004105 | 2 |

## Router provenance

The serving platform and version each router recorded. Placement notes and host attestations, where recorded, are in the [resolved configuration](resolved-config.json).

| Case | Hardware | Platform | Version | Model |
|---|---|---|---|---|
| llama-cpp-clef-flash | raider-windows | llama.cpp | llama.cpp 1579b02545274244eb159d204218d8dfab37baf0 | llm-eval-clef-flash |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama-cpp-clef-flash | raider-windows | windows-11-native | llama.cpp | llm-eval-clef-flash | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | llm-eval-clef-flash | coding | 3 | 0 | unavailable | 1 | 0.05601 | unavailable | `2af5aa5fa59f` |
| llama.cpp | llm-eval-clef-flash | math | 3 | 0 | unavailable | 1 | 0.04004 | unavailable | `2af5aa5fa59f` |

![Request latency](../../../../diagrams/results/decision-models/campaign-20261215T200723Z-15510d63-routing-decision-models-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
