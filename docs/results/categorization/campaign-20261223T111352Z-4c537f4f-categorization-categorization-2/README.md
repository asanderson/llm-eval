# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-ik_llama.cpp-mistral-small3.1-24b-20261223t111339z`. Experiment run: `categorization-categorization-2`. Measured code: `5c8c68d22e132bf2867f1eca803b9f1db6061709`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-93f5b8134089 | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |
| categorization-categorization-2-b25d303c6ab6 | multi-label | 6 | 0.8333 | 0.9111 | 0.9 | 5 | 0 | 1 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-mistral-small3.1-24b | raider-windows | windows-11-native | ik_llama.cpp | mistral-small3.1-24b | failed |
| ik_llama.cpp-mistral-small3.1-24b-json | raider-windows | windows-11-native | ik_llama.cpp | mistral-small3.1-24b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | mistral-small3.1-24b | text | 6 | 0 | 6/6 | unavailable | 0.4207 | 42.25 | `b25d303c6ab6` |
| ik_llama.cpp | mistral-small3.1-24b | transcript | 9 | 0 | 9/9 | unavailable | 0.5299 | 42.78 | `b25d303c6ab6` |
| ik_llama.cpp | mistral-small3.1-24b | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `b25d303c6ab6` |
| ik_llama.cpp | mistral-small3.1-24b-json | text | 6 | 0 | 6/6 | unavailable | 0.4282 | 42.19 | `93f5b8134089` |
| ik_llama.cpp | mistral-small3.1-24b-json | transcript | 9 | 0 | 9/9 | unavailable | 0.537 | 42.44 | `93f5b8134089` |
| ik_llama.cpp | mistral-small3.1-24b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.6129 | 42.42 | `93f5b8134089` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261223T111352Z-4c537f4f-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
