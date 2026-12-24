# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-llama.cpp-medgemma2-26b-20261223t134601z`. Experiment run: `categorization-categorization-2`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-63964871c1e3 | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |
| categorization-categorization-2-74aceeca1d7b | multi-label | 6 | 0.5 | 0.6389 | 0.7059 | 3 | 1 | 2 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-medgemma2-26b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | medgemma2-26b | failed |
| llama.cpp-medgemma2-26b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | medgemma2-26b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | medgemma2-26b | text | 6 | 3 | 0/6 | unavailable | 0.1421 | 77.39 | `74aceeca1d7b` |
| llama.cpp | medgemma2-26b | transcript | 9 | 3 | 6/9 | unavailable | 0.1936 | 92.97 | `74aceeca1d7b` |
| llama.cpp | medgemma2-26b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.1955 | 92.06 | `74aceeca1d7b` |
| llama.cpp | medgemma2-26b-json | text | 6 | 0 | 6/6 | unavailable | 0.3056 | 105.8 | `63964871c1e3` |
| llama.cpp | medgemma2-26b-json | transcript | 9 | 0 | 9/9 | unavailable | 0.3426 | 108 | `63964871c1e3` |
| llama.cpp | medgemma2-26b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.3478 | 106.4 | `63964871c1e3` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
