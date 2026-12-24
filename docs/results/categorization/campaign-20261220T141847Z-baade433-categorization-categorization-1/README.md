# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-llama.cpp-nemotron-3-nano-30b-20261220t141734z`. Experiment run: `categorization-categorization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-a665a37a4ad2 | single-label | 8 | 0.875 | 0.8333 | 0.9333 | 7 | 1 | 0 / 0 / 0 |
| categorization-categorization-1-f326653bbd7b | single-label | 8 | 0.875 | 0.8333 | 0.9333 | 7 | 1 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-nemotron-3-nano-30b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | nemotron-3-nano-30b | succeeded |
| llama.cpp-nemotron-3-nano-30b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | nemotron-3-nano-30b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | nemotron-3-nano-30b | text | 9 | 0 | 6/9 | unavailable | 2.143 | 8.357 | `a665a37a4ad2` |
| llama.cpp | nemotron-3-nano-30b | transcript | 12 | 0 | 12/12 | unavailable | 2.265 | 8.389 | `a665a37a4ad2` |
| llama.cpp | nemotron-3-nano-30b | visual-evidence | 3 | 0 | 3/3 | unavailable | 2.245 | 8.462 | `a665a37a4ad2` |
| llama.cpp | nemotron-3-nano-30b-json | text | 9 | 0 | 6/9 | unavailable | 2.22 | 7.289 | `f326653bbd7b` |
| llama.cpp | nemotron-3-nano-30b-json | transcript | 12 | 0 | 12/12 | unavailable | 2.407 | 7.904 | `f326653bbd7b` |
| llama.cpp | nemotron-3-nano-30b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 2.624 | 7.24 | `f326653bbd7b` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T141847Z-baade433-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
