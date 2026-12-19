# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-koboldcpp-nemotron-3.5-lightning-latest-20261218t231651z`. Experiment run: `categorization-categorization-2`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-0916187a843d | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |
| categorization-categorization-2-4cdd0b094b8d | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| koboldcpp-nemotron-3.5-lightning-latest | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | nemotron-3.5-lightning-latest | succeeded |
| koboldcpp-nemotron-3.5-lightning-latest-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | nemotron-3.5-lightning-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | nemotron-3.5-lightning-latest | text | 6 | 0 | 6/6 | unavailable | 0.5234 | 38.18 | `4cdd0b094b8d` |
| koboldcpp | nemotron-3.5-lightning-latest | transcript | 9 | 0 | 9/9 | unavailable | 0.524 | 36.25 | `4cdd0b094b8d` |
| koboldcpp | nemotron-3.5-lightning-latest | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.5241 | 41.98 | `4cdd0b094b8d` |
| koboldcpp | nemotron-3.5-lightning-latest-json | text | 6 | 0 | 6/6 | unavailable | 0.5244 | 38.16 | `0916187a843d` |
| koboldcpp | nemotron-3.5-lightning-latest-json | transcript | 9 | 0 | 9/9 | unavailable | 0.5235 | 36.29 | `0916187a843d` |
| koboldcpp | nemotron-3.5-lightning-latest-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.5252 | 41.89 | `0916187a843d` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
