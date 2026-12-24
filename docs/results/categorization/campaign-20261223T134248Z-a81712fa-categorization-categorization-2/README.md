# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-ik_llama.cpp-medgemma2-26b-20261223t134233z`. Experiment run: `categorization-categorization-2`. Measured code: `5c8c68d22e132bf2867f1eca803b9f1db6061709`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-3fb5a6e10953 | multi-label | 6 | 0.1667 | 0.1944 | 0.3077 | 1 | 1 | 4 / 0 / 0 |
| categorization-categorization-2-b52d7d976886 | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-medgemma2-26b | raider-windows | windows-11-native | ik_llama.cpp | medgemma2-26b | failed |
| ik_llama.cpp-medgemma2-26b-json | raider-windows | windows-11-native | ik_llama.cpp | medgemma2-26b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | medgemma2-26b | text | 6 | 3 | 0/6 | unavailable | 0.09255 | 118.9 | `3fb5a6e10953` |
| ik_llama.cpp | medgemma2-26b | transcript | 9 | 9 | 0/9 | unavailable | unavailable | unavailable | `3fb5a6e10953` |
| ik_llama.cpp | medgemma2-26b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.1435 | 125.4 | `3fb5a6e10953` |
| ik_llama.cpp | medgemma2-26b-json | text | 6 | 0 | 6/6 | unavailable | 0.2809 | 117.5 | `b52d7d976886` |
| ik_llama.cpp | medgemma2-26b-json | transcript | 9 | 0 | 9/9 | unavailable | 0.3028 | 121.5 | `b52d7d976886` |
| ik_llama.cpp | medgemma2-26b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.3178 | 116.4 | `b52d7d976886` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261223T134248Z-a81712fa-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
