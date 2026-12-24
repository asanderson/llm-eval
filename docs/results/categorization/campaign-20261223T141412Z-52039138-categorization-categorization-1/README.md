# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-ik_llama.cpp-gemma4-26b-20261223t141357z`. Experiment run: `categorization-categorization-1`. Measured code: `5c8c68d22e132bf2867f1eca803b9f1db6061709`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-1144be884187 | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |
| categorization-categorization-1-62c0bc580ff9 | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-gemma4-26b | raider-windows | windows-11-native | ik_llama.cpp | gemma4-26b | succeeded |
| ik_llama.cpp-gemma4-26b-json | raider-windows | windows-11-native | ik_llama.cpp | gemma4-26b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | gemma4-26b | text | 9 | 0 | 9/9 | unavailable | 0.09625 | 135.1 | `1144be884187` |
| ik_llama.cpp | gemma4-26b | transcript | 12 | 0 | 12/12 | unavailable | 0.09457 | 154.5 | `1144be884187` |
| ik_llama.cpp | gemma4-26b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.1094 | 137.1 | `1144be884187` |
| ik_llama.cpp | gemma4-26b-json | text | 9 | 0 | 9/9 | unavailable | 0.1542 | 116.7 | `62c0bc580ff9` |
| ik_llama.cpp | gemma4-26b-json | transcript | 12 | 0 | 12/12 | unavailable | 0.1668 | 112.5 | `62c0bc580ff9` |
| ik_llama.cpp | gemma4-26b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.1749 | 114.4 | `62c0bc580ff9` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261223T141412Z-52039138-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
