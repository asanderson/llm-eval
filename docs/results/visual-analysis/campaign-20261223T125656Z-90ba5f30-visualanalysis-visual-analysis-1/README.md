# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-llama.cpp-qwen3.8-27b-20261223t125636z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `5c8c68d22e132bf2867f1eca803b9f1db6061709`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| llama.cpp-qwen3.8-27b | false | 5 | 10 | 0.4 | 0.4286 | 0.4 |
| llama.cpp-qwen3.8-27b-json | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-qwen3.8-27b | raider-windows | windows-11-native | llama.cpp | qwen3.8-27b | succeeded |
| llama.cpp-qwen3.8-27b-json | raider-windows | windows-11-native | llama.cpp | qwen3.8-27b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | qwen3.8-27b | chart | 2 | 0 | 0/2 | unavailable | 0.8841 | 35.06 | `a5fa4745686c` |
| llama.cpp | qwen3.8-27b | counting | 2 | 0 | 0/2 | unavailable | 0.6446 | 34.13 | `a5fa4745686c` |
| llama.cpp | qwen3.8-27b | ocr | 2 | 0 | 0/2 | unavailable | 0.6454 | 34.09 | `a5fa4745686c` |
| llama.cpp | qwen3.8-27b | sequence | 2 | 0 | 2/2 | unavailable | 1.152 | 35.6 | `a5fa4745686c` |
| llama.cpp | qwen3.8-27b | spatial | 2 | 0 | 2/2 | unavailable | 0.6472 | 33.99 | `a5fa4745686c` |
| llama.cpp | qwen3.8-27b-json | chart | 2 | 0 | 2/2 | unavailable | 1.064 | 34.77 | `eac3565c539d` |
| llama.cpp | qwen3.8-27b-json | counting | 2 | 0 | 2/2 | unavailable | 0.6893 | 33.37 | `eac3565c539d` |
| llama.cpp | qwen3.8-27b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.6987 | 32.92 | `eac3565c539d` |
| llama.cpp | qwen3.8-27b-json | sequence | 2 | 0 | 2/2 | unavailable | 1.153 | 35.56 | `eac3565c539d` |
| llama.cpp | qwen3.8-27b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.6532 | 33.69 | `eac3565c539d` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261223T125656Z-90ba5f30-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
