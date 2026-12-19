# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-koboldcpp-nemotron3-33b-20261218t232102z`. Experiment run: `categorization-categorization-2`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-312dc4a0d22c | multi-label | 6 | 0.8333 | 0.8333 | 0.9524 | 5 | 1 | 0 / 0 / 0 |
| categorization-categorization-2-3d09aaf966f5 | multi-label | 6 | 0 | 0 | 0 | 0 | 0 | 6 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| koboldcpp-nemotron3-33b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | nemotron3-33b | failed |
| koboldcpp-nemotron3-33b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | nemotron3-33b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | nemotron3-33b | text | 6 | 6 | 0/6 | unavailable | unavailable | unavailable | `3d09aaf966f5` |
| koboldcpp | nemotron3-33b | transcript | 9 | 9 | 0/9 | unavailable | unavailable | unavailable | `3d09aaf966f5` |
| koboldcpp | nemotron3-33b | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `3d09aaf966f5` |
| koboldcpp | nemotron3-33b-json | text | 6 | 0 | 3/6 | unavailable | 0.5239 | 36.27 | `312dc4a0d22c` |
| koboldcpp | nemotron3-33b-json | transcript | 9 | 0 | 9/9 | unavailable | 0.5236 | 43.9 | `312dc4a0d22c` |
| koboldcpp | nemotron3-33b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.5243 | 41.96 | `312dc4a0d22c` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
