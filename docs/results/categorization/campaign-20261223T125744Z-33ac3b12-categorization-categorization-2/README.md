# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-ik_llama.cpp-qwen3.8-27b-20261223t125728z`. Experiment run: `categorization-categorization-2`. Measured code: `5c8c68d22e132bf2867f1eca803b9f1db6061709`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-733da82e0de1 | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |
| categorization-categorization-2-9cb48c53a6c2 | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-qwen3.8-27b | raider-windows | windows-11-native | ik_llama.cpp | qwen3.8-27b | succeeded |
| ik_llama.cpp-qwen3.8-27b-json | raider-windows | windows-11-native | ik_llama.cpp | qwen3.8-27b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | qwen3.8-27b | text | 6 | 0 | 6/6 | unavailable | 0.8724 | 33.09 | `9cb48c53a6c2` |
| ik_llama.cpp | qwen3.8-27b | transcript | 9 | 0 | 9/9 | unavailable | 0.9591 | 33.37 | `9cb48c53a6c2` |
| ik_llama.cpp | qwen3.8-27b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.9609 | 33.3 | `9cb48c53a6c2` |
| ik_llama.cpp | qwen3.8-27b-json | text | 6 | 0 | 6/6 | unavailable | 0.878 | 32.97 | `733da82e0de1` |
| ik_llama.cpp | qwen3.8-27b-json | transcript | 9 | 0 | 9/9 | unavailable | 0.9567 | 33.72 | `733da82e0de1` |
| ik_llama.cpp | qwen3.8-27b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.9729 | 32.89 | `733da82e0de1` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261223T125744Z-33ac3b12-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
