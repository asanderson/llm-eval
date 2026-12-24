# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-ik_llama.cpp-gemma4-26b-20261223t141521z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `5c8c68d22e132bf2867f1eca803b9f1db6061709`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| ik_llama.cpp-gemma4-26b | false | 5 | 10 | 1 | 1 | 1 |
| ik_llama.cpp-gemma4-26b-json | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-gemma4-26b | raider-windows | windows-11-native | ik_llama.cpp | gemma4-26b | succeeded |
| ik_llama.cpp-gemma4-26b-json | raider-windows | windows-11-native | ik_llama.cpp | gemma4-26b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | gemma4-26b | chart | 2 | 0 | 2/2 | unavailable | 0.179 | 139.8 | `1144be884187` |
| ik_llama.cpp | gemma4-26b | counting | 2 | 0 | 2/2 | unavailable | 0.1239 | 137.3 | `1144be884187` |
| ik_llama.cpp | gemma4-26b | ocr | 2 | 0 | 2/2 | unavailable | 0.1281 | 132.9 | `1144be884187` |
| ik_llama.cpp | gemma4-26b | sequence | 2 | 0 | 2/2 | unavailable | 0.28 | 121.4 | `1144be884187` |
| ik_llama.cpp | gemma4-26b | spatial | 2 | 0 | 2/2 | unavailable | 0.1592 | 131.9 | `1144be884187` |
| ik_llama.cpp | gemma4-26b-json | chart | 2 | 0 | 2/2 | unavailable | 0.2645 | 113.4 | `62c0bc580ff9` |
| ik_llama.cpp | gemma4-26b-json | counting | 2 | 0 | 2/2 | unavailable | 0.201 | 109.6 | `62c0bc580ff9` |
| ik_llama.cpp | gemma4-26b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.202 | 108.9 | `62c0bc580ff9` |
| ik_llama.cpp | gemma4-26b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.3624 | 107.6 | `62c0bc580ff9` |
| ik_llama.cpp | gemma4-26b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.2351 | 110.6 | `62c0bc580ff9` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261223T141537Z-abc09a7d-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
