# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-llama.cpp-phi4-reasoning-plus-20261220t191730z`. Experiment run: `categorization-categorization-2`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-b9c641590335 | multi-label | 6 | 0 | 0 | 0 | 0 | 0 | 6 / 0 / 0 |
| categorization-categorization-2-d0e5cc902953 | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-phi4-reasoning-plus | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | phi4-reasoning-plus | failed |
| llama.cpp-phi4-reasoning-plus-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | phi4-reasoning-plus-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | phi4-reasoning-plus | text | 6 | 6 | 0/6 | unavailable | unavailable | unavailable | `b9c641590335` |
| llama.cpp | phi4-reasoning-plus | transcript | 9 | 9 | 0/9 | unavailable | unavailable | unavailable | `b9c641590335` |
| llama.cpp | phi4-reasoning-plus | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `b9c641590335` |
| llama.cpp | phi4-reasoning-plus-json | text | 6 | 0 | 6/6 | unavailable | 0.2458 | 64.74 | `d0e5cc902953` |
| llama.cpp | phi4-reasoning-plus-json | transcript | 9 | 0 | 9/9 | unavailable | 0.3335 | 65.96 | `d0e5cc902953` |
| llama.cpp | phi4-reasoning-plus-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.3388 | 64.93 | `d0e5cc902953` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
