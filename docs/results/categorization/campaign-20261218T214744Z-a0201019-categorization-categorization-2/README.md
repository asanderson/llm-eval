# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-llama.cpp-gemma4-31b-20261218t214644z`. Experiment run: `categorization-categorization-2`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-81e1275f8a45 | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |
| categorization-categorization-2-e69615aff628 | multi-label | 6 | 0.8333 | 0.9111 | 0.9 | 5 | 0 | 1 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-gemma4-31b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | gemma4-31b | failed |
| llama.cpp-gemma4-31b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | gemma4-31b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | gemma4-31b | text | 6 | 0 | 6/6 | unavailable | 0.6769 | 22.35 | `e69615aff628` |
| llama.cpp | gemma4-31b | transcript | 9 | 0 | 9/9 | unavailable | 0.7587 | 22.99 | `e69615aff628` |
| llama.cpp | gemma4-31b | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `e69615aff628` |
| llama.cpp | gemma4-31b-json | text | 6 | 0 | 6/6 | unavailable | 0.8228 | 23.27 | `81e1275f8a45` |
| llama.cpp | gemma4-31b-json | transcript | 9 | 0 | 9/9 | unavailable | 0.9387 | 24.01 | `81e1275f8a45` |
| llama.cpp | gemma4-31b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 1.365 | 27.11 | `81e1275f8a45` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
