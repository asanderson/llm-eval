# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-run4`. Experiment run: `categorization-categorization-1`. Measured code: `fbe3c87e1a6148f5f64f115afb4b114807cbc9b1`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-08b7edcefd94 | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |
| categorization-categorization-1-61f3f2e16b4a | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |
| categorization-categorization-1-ee57b8111787 | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-gemma4-31b | raider-windows | windows-11-native | ollama | gemma4-31b | succeeded |
| ollama-gemma4-31b-json | raider-windows | windows-11-native | ollama | gemma4-31b-json | succeeded |
| ollama-muse-glimmer-30b | raider-windows | windows-11-native | ollama | muse-glimmer-30b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | gemma4-31b | text | 9 | 0 | 9/9 | unavailable | 0.5766 | 22.54 | `ee57b8111787` |
| ollama | gemma4-31b | transcript | 12 | 0 | 12/12 | unavailable | 0.6334 | 22.75 | `ee57b8111787` |
| ollama | gemma4-31b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.6445 | 23.28 | `ee57b8111787` |
| ollama | gemma4-31b-json | text | 9 | 0 | 9/9 | unavailable | 0.5739 | 22.65 | `61f3f2e16b4a` |
| ollama | gemma4-31b-json | transcript | 12 | 0 | 12/12 | unavailable | 0.6148 | 22.94 | `61f3f2e16b4a` |
| ollama | gemma4-31b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.6458 | 23.23 | `61f3f2e16b4a` |
| ollama | muse-glimmer-30b | text | 9 | 0 | 9/9 | unavailable | 2.66 | 37.8 | `08b7edcefd94` |
| ollama | muse-glimmer-30b | transcript | 12 | 0 | 12/12 | unavailable | 2.522 | 37.81 | `08b7edcefd94` |
| ollama | muse-glimmer-30b | visual-evidence | 3 | 0 | 3/3 | unavailable | 1.984 | 37.8 | `08b7edcefd94` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
