# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-lmstudio-cat-laguna-xs-2.1-latest-20261220-151534`. Experiment run: `categorization-categorization-2`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-64e27b8cc59c | multi-label | 6 | 0.8333 | 0.8333 | 0.9524 | 5 | 1 | 0 / 0 / 0 |
| categorization-categorization-2-69cf4fede291 | multi-label | 6 | 0.8333 | 0.8333 | 0.9524 | 5 | 1 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-laguna-xs-2.1-latest | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | laguna-xs-2.1-latest | succeeded |
| lmstudio-laguna-xs-2.1-latest-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | laguna-xs-2.1-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | laguna-xs-2.1-latest | text | 6 | 0 | 3/6 | unavailable | 0.4323 | 32.7 | `69cf4fede291` |
| lmstudio | laguna-xs-2.1-latest | transcript | 9 | 0 | 9/9 | unavailable | 0.4666 | 38.58 | `69cf4fede291` |
| lmstudio | laguna-xs-2.1-latest | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.5265 | 34.19 | `69cf4fede291` |
| lmstudio | laguna-xs-2.1-latest-json | text | 6 | 0 | 3/6 | unavailable | 0.4126 | 36.92 | `64e27b8cc59c` |
| lmstudio | laguna-xs-2.1-latest-json | transcript | 9 | 0 | 9/9 | unavailable | 0.533 | 33.75 | `64e27b8cc59c` |
| lmstudio | laguna-xs-2.1-latest-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.5176 | 34.78 | `64e27b8cc59c` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
