# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-koboldcpp-llama3.1-8b-20261218t231303z`. Experiment run: `categorization-categorization-2`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-71af6035335e | multi-label | 6 | 0.8333 | 0.8333 | 0.9524 | 5 | 0 | 1 / 0 / 0 |
| categorization-categorization-2-8526e91d7b2c | multi-label | 6 | 0.8333 | 0.8333 | 0.9524 | 5 | 0 | 1 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| koboldcpp-llama3.1-8b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | llama3.1-8b | failed |
| koboldcpp-llama3.1-8b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | llama3.1-8b-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | llama3.1-8b | text | 6 | 3 | 3/6 | unavailable | 0.5235 | 42.03 | `8526e91d7b2c` |
| koboldcpp | llama3.1-8b | transcript | 9 | 0 | 9/9 | unavailable | 0.5235 | 36.24 | `8526e91d7b2c` |
| koboldcpp | llama3.1-8b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.5235 | 42.03 | `8526e91d7b2c` |
| koboldcpp | llama3.1-8b-json | text | 6 | 3 | 3/6 | unavailable | 0.5235 | 42.02 | `71af6035335e` |
| koboldcpp | llama3.1-8b-json | transcript | 9 | 0 | 9/9 | unavailable | 0.5239 | 36.27 | `71af6035335e` |
| koboldcpp | llama3.1-8b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.524 | 41.98 | `71af6035335e` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
