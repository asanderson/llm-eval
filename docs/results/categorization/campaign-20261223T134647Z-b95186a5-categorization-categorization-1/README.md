# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-llama.cpp-medgemma2-26b-20261223t134601z`. Experiment run: `categorization-categorization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-63964871c1e3 | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |
| categorization-categorization-1-74aceeca1d7b | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-medgemma2-26b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | medgemma2-26b | succeeded |
| llama.cpp-medgemma2-26b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | medgemma2-26b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | medgemma2-26b | text | 9 | 0 | 9/9 | unavailable | 0.1581 | 82.25 | `74aceeca1d7b` |
| llama.cpp | medgemma2-26b | transcript | 12 | 0 | 12/12 | unavailable | 0.172 | 82.37 | `74aceeca1d7b` |
| llama.cpp | medgemma2-26b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.1711 | 87.66 | `74aceeca1d7b` |
| llama.cpp | medgemma2-26b-json | text | 9 | 0 | 9/9 | unavailable | 0.2116 | 86.1 | `63964871c1e3` |
| llama.cpp | medgemma2-26b-json | transcript | 12 | 0 | 12/12 | unavailable | 0.224 | 87.04 | `63964871c1e3` |
| llama.cpp | medgemma2-26b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.2229 | 89.71 | `63964871c1e3` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
