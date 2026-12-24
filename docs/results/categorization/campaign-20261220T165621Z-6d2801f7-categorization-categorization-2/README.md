# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-llama.cpp-wemm-ecom-9b-20261220t165609z`. Experiment run: `categorization-categorization-2`. Measured code: `cd968b198643351eeb631baa357853f978e3c315`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-492e162a7da7 | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |
| categorization-categorization-2-caaca0eef501 | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-wemm-ecom-9b | raider-windows | windows-11-native | llama.cpp | wemm-ecom-9b | succeeded |
| llama.cpp-wemm-ecom-9b-json | raider-windows | windows-11-native | llama.cpp | wemm-ecom-9b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | wemm-ecom-9b | text | 6 | 0 | 6/6 | unavailable | 0.34 | 53.44 | `caaca0eef501` |
| llama.cpp | wemm-ecom-9b | transcript | 9 | 0 | 9/9 | unavailable | 0.322 | 57.2 | `caaca0eef501` |
| llama.cpp | wemm-ecom-9b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.2703 | 66.59 | `caaca0eef501` |
| llama.cpp | wemm-ecom-9b-json | text | 6 | 0 | 6/6 | unavailable | 0.2065 | 71.29 | `492e162a7da7` |
| llama.cpp | wemm-ecom-9b-json | transcript | 9 | 0 | 9/9 | unavailable | 0.3476 | 51.52 | `492e162a7da7` |
| llama.cpp | wemm-ecom-9b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.3354 | 53.67 | `492e162a7da7` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T165621Z-6d2801f7-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
