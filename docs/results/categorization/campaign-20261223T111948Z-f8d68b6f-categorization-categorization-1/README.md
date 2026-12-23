# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-llama.cpp-mistral-small3.1-24b-20261223t111902z`. Experiment run: `categorization-categorization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-01820ba43de8 | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |
| categorization-categorization-1-92706ff4f1d1 | single-label | 8 | 0.625 | 0.7222 | 0.7692 | 5 | 0 | 3 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-mistral-small3.1-24b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | mistral-small3.1-24b | failed |
| llama.cpp-mistral-small3.1-24b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | mistral-small3.1-24b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | mistral-small3.1-24b | text | 9 | 6 | 3/9 | unavailable | 0.4116 | 43.73 | `92706ff4f1d1` |
| llama.cpp | mistral-small3.1-24b | transcript | 12 | 0 | 12/12 | unavailable | 0.3438 | 43.68 | `92706ff4f1d1` |
| llama.cpp | mistral-small3.1-24b | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `92706ff4f1d1` |
| llama.cpp | mistral-small3.1-24b-json | text | 9 | 0 | 9/9 | unavailable | 0.4135 | 43.65 | `01820ba43de8` |
| llama.cpp | mistral-small3.1-24b-json | transcript | 12 | 0 | 12/12 | unavailable | 0.3449 | 43.54 | `01820ba43de8` |
| llama.cpp | mistral-small3.1-24b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.5259 | 43.73 | `01820ba43de8` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
