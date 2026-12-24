# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-ik_llama.cpp-muse-glimmer-1.5-30b-20261224t022726z`. Experiment run: `categorization-categorization-1`. Measured code: `e5fc66944760d696916c91e8fe11e617b89e1e1f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-2c0876a4b88e | single-label | 8 | 0.625 | 0.5556 | 0.7143 | 6 | 0 | 2 / 0 / 0 |
| categorization-categorization-1-7a8fcb170e70 | single-label | 8 | 0 | 0 | 0 | 0 | 0 | 8 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-muse-glimmer-1.5-30b | raider-windows | windows-11-native | ik_llama.cpp | muse-glimmer-1.5-30b | failed |
| ik_llama.cpp-muse-glimmer-1.5-30b-json | raider-windows | windows-11-native | ik_llama.cpp | muse-glimmer-1.5-30b-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | muse-glimmer-1.5-30b | text | 9 | 9 | 0/9 | unavailable | unavailable | unavailable | `7a8fcb170e70` |
| ik_llama.cpp | muse-glimmer-1.5-30b | transcript | 12 | 12 | 0/12 | unavailable | unavailable | unavailable | `7a8fcb170e70` |
| ik_llama.cpp | muse-glimmer-1.5-30b | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `7a8fcb170e70` |
| ik_llama.cpp | muse-glimmer-1.5-30b-json | text | 9 | 0 | 6/9 | unavailable | 0.871 | 31.74 | `2c0876a4b88e` |
| ik_llama.cpp | muse-glimmer-1.5-30b-json | transcript | 12 | 6 | 6/12 | unavailable | 0.7085 | 30.77 | `2c0876a4b88e` |
| ik_llama.cpp | muse-glimmer-1.5-30b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 1.307 | 28.3 | `2c0876a4b88e` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261224T022751Z-76a4a980-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
