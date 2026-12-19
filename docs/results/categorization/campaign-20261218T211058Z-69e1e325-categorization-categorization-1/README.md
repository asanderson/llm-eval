# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-wsl-cat-gemma4-31b-20261218-161011`. Experiment run: `categorization-categorization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-7e98cb478519 | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |
| categorization-categorization-1-94e6d3310ec5 | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-gemma4-31b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | gemma4-31b | succeeded |
| ollama-gemma4-31b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | gemma4-31b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | gemma4-31b | text | 9 | 0 | 9/9 | unavailable | 0.6086 | 21.36 | `94e6d3310ec5` |
| ollama | gemma4-31b | transcript | 12 | 0 | 12/12 | unavailable | 0.6591 | 21.89 | `94e6d3310ec5` |
| ollama | gemma4-31b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.6765 | 22.17 | `94e6d3310ec5` |
| ollama | gemma4-31b-json | text | 9 | 0 | 9/9 | unavailable | 0.6163 | 21.09 | `7e98cb478519` |
| ollama | gemma4-31b-json | transcript | 12 | 0 | 12/12 | unavailable | 0.67 | 21.45 | `7e98cb478519` |
| ollama | gemma4-31b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.6848 | 21.91 | `7e98cb478519` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
