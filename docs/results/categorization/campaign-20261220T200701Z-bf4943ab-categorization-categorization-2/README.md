# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-llama.cpp-laguna-xs-2.1-latest-20261220t200611z`. Experiment run: `categorization-categorization-2`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-219aa0cfedb1 | multi-label | 6 | 0.8333 | 0.8333 | 0.9524 | 5 | 1 | 0 / 0 / 0 |
| categorization-categorization-2-f17cb5a753df | multi-label | 6 | 0.8333 | 0.8333 | 0.9524 | 5 | 1 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-laguna-xs-2.1-latest | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | laguna-xs-2.1-latest | succeeded |
| llama.cpp-laguna-xs-2.1-latest-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | laguna-xs-2.1-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | laguna-xs-2.1-latest | text | 6 | 0 | 3/6 | unavailable | 0.3662 | 39.99 | `f17cb5a753df` |
| llama.cpp | laguna-xs-2.1-latest | transcript | 9 | 0 | 9/9 | unavailable | 0.4329 | 43.28 | `f17cb5a753df` |
| llama.cpp | laguna-xs-2.1-latest | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.2976 | 60.48 | `f17cb5a753df` |
| llama.cpp | laguna-xs-2.1-latest-json | text | 6 | 0 | 3/6 | unavailable | 0.3208 | 47.17 | `219aa0cfedb1` |
| llama.cpp | laguna-xs-2.1-latest-json | transcript | 9 | 0 | 9/9 | unavailable | 0.4316 | 40.49 | `219aa0cfedb1` |
| llama.cpp | laguna-xs-2.1-latest-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.4048 | 44.47 | `219aa0cfedb1` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
