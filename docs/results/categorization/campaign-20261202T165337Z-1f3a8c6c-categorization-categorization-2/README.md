# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-run4`. Experiment run: `categorization-categorization-2`. Measured code: `fbe3c87e1a6148f5f64f115afb4b114807cbc9b1`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-08b7edcefd94 | multi-label | 6 | 0.6667 | 0.6889 | 0.7778 | 4 | 0 | 2 / 0 / 0 |
| categorization-categorization-2-61f3f2e16b4a | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |
| categorization-categorization-2-ee57b8111787 | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-gemma4-31b | raider-windows | windows-11-native | ollama | gemma4-31b | failed |
| ollama-gemma4-31b-json | raider-windows | windows-11-native | ollama | gemma4-31b-json | succeeded |
| ollama-muse-glimmer-30b | raider-windows | windows-11-native | ollama | muse-glimmer-30b | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | gemma4-31b | text | 6 | 0 | 6/6 | unavailable | 0.6179 | 23.63 | `ee57b8111787` |
| ollama | gemma4-31b | transcript | 9 | 0 | 9/9 | unavailable | 0.7302 | 24.27 | `ee57b8111787` |
| ollama | gemma4-31b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.7546 | 23.86 | `ee57b8111787` |
| ollama | gemma4-31b-json | text | 6 | 0 | 6/6 | unavailable | 0.6244 | 22.89 | `61f3f2e16b4a` |
| ollama | gemma4-31b-json | transcript | 9 | 0 | 9/9 | unavailable | 0.7367 | 24.15 | `61f3f2e16b4a` |
| ollama | gemma4-31b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.7505 | 23.98 | `61f3f2e16b4a` |
| ollama | muse-glimmer-30b | text | 6 | 0 | 6/6 | unavailable | 2.865 | 37.99 | `08b7edcefd94` |
| ollama | muse-glimmer-30b | transcript | 9 | 3 | 6/9 | unavailable | 3.229 | 38.1 | `08b7edcefd94` |
| ollama | muse-glimmer-30b | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `08b7edcefd94` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261202T165337Z-1f3a8c6c-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
