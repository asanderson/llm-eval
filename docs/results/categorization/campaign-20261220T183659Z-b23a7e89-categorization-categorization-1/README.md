# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-llama.cpp-medgemma2-e4b-20261220t183647z`. Experiment run: `categorization-categorization-1`. Measured code: `cd968b198643351eeb631baa357853f978e3c315`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-9a5cd540d01d | single-label | 8 | 0 | 0 | 0 | 0 | 0 | 8 / 0 / 0 |
| categorization-categorization-1-e83a72b645ea | single-label | 8 | 0.875 | 0.9444 | 0.9333 | 7 | 0 | 1 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-medgemma2-e4b | raider-windows | windows-11-native | llama.cpp | medgemma2-e4b | failed |
| llama.cpp-medgemma2-e4b-json | raider-windows | windows-11-native | llama.cpp | medgemma2-e4b-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | medgemma2-e4b | text | 9 | 3 | 6/9 | unavailable | 0.3343 | 38.9 | `e83a72b645ea` |
| llama.cpp | medgemma2-e4b | transcript | 12 | 0 | 12/12 | unavailable | 0.3565 | 39.34 | `e83a72b645ea` |
| llama.cpp | medgemma2-e4b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.2384 | 62.91 | `e83a72b645ea` |
| llama.cpp | medgemma2-e4b-json | text | 9 | 9 | 0/9 | unavailable | unavailable | unavailable | `9a5cd540d01d` |
| llama.cpp | medgemma2-e4b-json | transcript | 12 | 12 | 0/12 | unavailable | unavailable | unavailable | `9a5cd540d01d` |
| llama.cpp | medgemma2-e4b-json | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `9a5cd540d01d` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T183659Z-b23a7e89-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
