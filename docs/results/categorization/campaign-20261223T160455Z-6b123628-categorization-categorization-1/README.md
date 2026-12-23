# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-s7-cat-deepseek-r1-32b-20261223-110332`. Experiment run: `categorization-categorization-1`. Measured code: `e5fc66944760d696916c91e8fe11e617b89e1e1f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-465b0ba4de1a | single-label | 8 | 0 | 0 | 0 | 0 | 0 | 8 / 0 / 0 |
| categorization-categorization-1-a768d0b77bd6 | single-label | 8 | 0 | 0 | 0 | 0 | 0 | 8 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-deepseek-r1-32b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | deepseek-r1-32b | failed |
| ollama-deepseek-r1-32b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | deepseek-r1-32b-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | deepseek-r1-32b | text | 9 | 9 | 0/9 | unavailable | unavailable | unavailable | `465b0ba4de1a` |
| ollama | deepseek-r1-32b | transcript | 12 | 12 | 0/12 | unavailable | unavailable | unavailable | `465b0ba4de1a` |
| ollama | deepseek-r1-32b | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `465b0ba4de1a` |
| ollama | deepseek-r1-32b-json | text | 9 | 9 | 0/9 | unavailable | unavailable | unavailable | `a768d0b77bd6` |
| ollama | deepseek-r1-32b-json | transcript | 12 | 12 | 0/12 | unavailable | unavailable | unavailable | `a768d0b77bd6` |
| ollama | deepseek-r1-32b-json | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `a768d0b77bd6` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
