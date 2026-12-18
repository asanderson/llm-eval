# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-koboldcpp-gemma4-31b-20261218t162734z`. Experiment run: `categorization-categorization-2`. Measured code: `26c4f2b3459801cdd3f26d063d9f2f572e8de18e`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-000a81f5339e | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |
| categorization-categorization-2-10c46ae4299c | multi-label | 6 | 0.8333 | 0.9111 | 0.9 | 5 | 0 | 1 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| koboldcpp-gemma4-31b | raider-windows | windows-11-native | koboldcpp | gemma4-31b | failed |
| koboldcpp-gemma4-31b-json | raider-windows | windows-11-native | koboldcpp | gemma4-31b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | gemma4-31b | text | 6 | 0 | 6/6 | unavailable | 0.7005 | 20.53 | `10c46ae4299c` |
| koboldcpp | gemma4-31b | transcript | 9 | 0 | 9/9 | unavailable | 0.8269 | 21.71 | `10c46ae4299c` |
| koboldcpp | gemma4-31b | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `10c46ae4299c` |
| koboldcpp | gemma4-31b-json | text | 6 | 0 | 6/6 | unavailable | 0.704 | 20.53 | `000a81f5339e` |
| koboldcpp | gemma4-31b-json | transcript | 9 | 0 | 9/9 | unavailable | 0.8472 | 20.96 | `000a81f5339e` |
| koboldcpp | gemma4-31b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.8324 | 21.63 | `000a81f5339e` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261218T162809Z-cef5d389-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
