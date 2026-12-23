# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-llama.cpp-ternary-bonsai-2.5-27b-20261220t171758z`. Experiment run: `categorization-categorization-1`. Measured code: `cd968b198643351eeb631baa357853f978e3c315`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-64f8b8374217 | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |
| categorization-categorization-1-d8f1e5557703 | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-ternary-bonsai-2.5-27b | raider-windows | windows-11-native | llama.cpp | ternary-bonsai-2.5-27b | succeeded |
| llama.cpp-ternary-bonsai-2.5-27b-json | raider-windows | windows-11-native | llama.cpp | ternary-bonsai-2.5-27b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | ternary-bonsai-2.5-27b | text | 9 | 0 | 9/9 | unavailable | 0.441 | 42.16 | `d8f1e5557703` |
| llama.cpp | ternary-bonsai-2.5-27b | transcript | 12 | 0 | 12/12 | unavailable | 0.5932 | 45.31 | `d8f1e5557703` |
| llama.cpp | ternary-bonsai-2.5-27b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.4512 | 59.85 | `d8f1e5557703` |
| llama.cpp | ternary-bonsai-2.5-27b-json | text | 9 | 0 | 9/9 | unavailable | 0.4213 | 37.36 | `64f8b8374217` |
| llama.cpp | ternary-bonsai-2.5-27b-json | transcript | 12 | 0 | 12/12 | unavailable | 0.5159 | 51.5 | `64f8b8374217` |
| llama.cpp | ternary-bonsai-2.5-27b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.6006 | 44.95 | `64f8b8374217` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T171812Z-f971f7fc-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
