# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-s7-nospec-cat-qwen3.8-27b-20261218-122242`. Experiment run: `categorization-categorization-1`. Measured code: `26c4f2b3459801cdd3f26d063d9f2f572e8de18e`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-d1686175bf7f | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |
| categorization-categorization-1-dc561203263f | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-qwen3.8-27b | raider-windows | windows-11-native | ollama | qwen3.8-27b | succeeded |
| ollama-qwen3.8-27b-json | raider-windows | windows-11-native | ollama | qwen3.8-27b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | qwen3.8-27b | text | 9 | 0 | 9/9 | unavailable | 0.744 | 34.05 | `dc561203263f` |
| ollama | qwen3.8-27b | transcript | 12 | 0 | 12/12 | unavailable | 0.7832 | 34.47 | `dc561203263f` |
| ollama | qwen3.8-27b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.7876 | 34.28 | `dc561203263f` |
| ollama | qwen3.8-27b-json | text | 9 | 0 | 9/9 | unavailable | 0.745 | 34.49 | `d1686175bf7f` |
| ollama | qwen3.8-27b-json | transcript | 12 | 0 | 12/12 | unavailable | 0.786 | 34.31 | `d1686175bf7f` |
| ollama | qwen3.8-27b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.79 | 34.18 | `d1686175bf7f` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261218T172259Z-9f9c2524-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
