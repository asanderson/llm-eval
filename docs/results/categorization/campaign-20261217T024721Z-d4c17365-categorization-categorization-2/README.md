# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-ik_llama.cpp-gemma4-31b-swa-compress-20261217t024654z`. Experiment run: `categorization-categorization-2`. Measured code: `d1fb06ce39eb9cd82b22f2b906df0bd0b0680c30`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-0ea8a47d9e8c | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |
| categorization-categorization-2-724a66bd867d | multi-label | 6 | 0.8333 | 0.9111 | 0.9 | 5 | 0 | 1 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-gemma4-31b-swa-compress | raider-windows | windows-11-native | ik_llama.cpp | gemma4-31b-swa-compress | failed |
| ik_llama.cpp-gemma4-31b-swa-compress-json | raider-windows | windows-11-native | ik_llama.cpp | gemma4-31b-swa-compress-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | gemma4-31b-swa-compress | text | 6 | 0 | 6/6 | unavailable | 0.6294 | 23.22 | `724a66bd867d` |
| ik_llama.cpp | gemma4-31b-swa-compress | transcript | 9 | 0 | 9/9 | unavailable | 0.7456 | 23.96 | `724a66bd867d` |
| ik_llama.cpp | gemma4-31b-swa-compress | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `724a66bd867d` |
| ik_llama.cpp | gemma4-31b-swa-compress-json | text | 6 | 0 | 6/6 | unavailable | 0.8296 | 23.57 | `0ea8a47d9e8c` |
| ik_llama.cpp | gemma4-31b-swa-compress-json | transcript | 9 | 0 | 9/9 | unavailable | 0.9575 | 23.95 | `0ea8a47d9e8c` |
| ik_llama.cpp | gemma4-31b-swa-compress-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 1.437 | 25.75 | `0ea8a47d9e8c` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261217T024721Z-d4c17365-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
