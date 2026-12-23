# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-ik_llama.cpp-medgemma2-e4b-20261220t184032z`. Experiment run: `categorization-categorization-1`. Measured code: `cd968b198643351eeb631baa357853f978e3c315`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-119c1c22667c | single-label | 8 | 0.75 | 0.8889 | 0.8571 | 6 | 0 | 2 / 0 / 0 |
| categorization-categorization-1-586789f13094 | single-label | 8 | 0 | 0 | 0 | 0 | 0 | 8 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-medgemma2-e4b | raider-windows | windows-11-native | ik_llama.cpp | medgemma2-e4b | failed |
| ik_llama.cpp-medgemma2-e4b-json | raider-windows | windows-11-native | ik_llama.cpp | medgemma2-e4b-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | medgemma2-e4b | text | 9 | 3 | 6/9 | unavailable | 0.1547 | 84.05 | `119c1c22667c` |
| ik_llama.cpp | medgemma2-e4b | transcript | 12 | 0 | 12/12 | unavailable | 0.1657 | 83.48 | `119c1c22667c` |
| ik_llama.cpp | medgemma2-e4b | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `119c1c22667c` |
| ik_llama.cpp | medgemma2-e4b-json | text | 9 | 9 | 0/9 | unavailable | unavailable | unavailable | `586789f13094` |
| ik_llama.cpp | medgemma2-e4b-json | transcript | 12 | 12 | 0/12 | unavailable | unavailable | unavailable | `586789f13094` |
| ik_llama.cpp | medgemma2-e4b-json | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `586789f13094` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T184044Z-6920267e-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
