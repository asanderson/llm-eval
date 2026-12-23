# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-ik_llama.cpp-laguna-xs-2.1-latest-20261220t200324z`. Experiment run: `categorization-categorization-2`. Measured code: `cd968b198643351eeb631baa357853f978e3c315`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-8ca1e9ad4cc2 | multi-label | 6 | 0.8333 | 0.8333 | 0.9524 | 5 | 1 | 0 / 0 / 0 |
| categorization-categorization-2-b15b0dc41080 | multi-label | 6 | 0.8333 | 0.8333 | 0.9524 | 5 | 1 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-laguna-xs-2.1-latest | raider-windows | windows-11-native | ik_llama.cpp | laguna-xs-2.1-latest | succeeded |
| ik_llama.cpp-laguna-xs-2.1-latest-json | raider-windows | windows-11-native | ik_llama.cpp | laguna-xs-2.1-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | laguna-xs-2.1-latest | text | 6 | 0 | 3/6 | unavailable | 0.09697 | 157.6 | `b15b0dc41080` |
| ik_llama.cpp | laguna-xs-2.1-latest | transcript | 9 | 0 | 9/9 | unavailable | 0.1126 | 162.5 | `b15b0dc41080` |
| ik_llama.cpp | laguna-xs-2.1-latest | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.1095 | 164.4 | `b15b0dc41080` |
| ik_llama.cpp | laguna-xs-2.1-latest-json | text | 6 | 0 | 3/6 | unavailable | 0.09387 | 154.6 | `8ca1e9ad4cc2` |
| ik_llama.cpp | laguna-xs-2.1-latest-json | transcript | 9 | 0 | 9/9 | unavailable | 0.1134 | 158.3 | `8ca1e9ad4cc2` |
| ik_llama.cpp | laguna-xs-2.1-latest-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.1054 | 170.7 | `8ca1e9ad4cc2` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T200339Z-f98aa29d-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
