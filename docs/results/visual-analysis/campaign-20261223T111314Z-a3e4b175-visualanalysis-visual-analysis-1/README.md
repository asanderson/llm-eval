# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-llama.cpp-mistral-small3.1-24b-20261223t111258z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `5c8c68d22e132bf2867f1eca803b9f1db6061709`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| llama.cpp-mistral-small3.1-24b | false | 5 | 10 | 0.8 | 0.8571 | 0.8 |
| llama.cpp-mistral-small3.1-24b-json | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-mistral-small3.1-24b | raider-windows | windows-11-native | llama.cpp | mistral-small3.1-24b | succeeded |
| llama.cpp-mistral-small3.1-24b-json | raider-windows | windows-11-native | llama.cpp | mistral-small3.1-24b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | mistral-small3.1-24b | chart | 2 | 0 | 2/2 | unavailable | 0.7262 | 44.07 | `1534a1a3804b` |
| llama.cpp | mistral-small3.1-24b | counting | 2 | 0 | 2/2 | unavailable | 0.5047 | 43.6 | `1534a1a3804b` |
| llama.cpp | mistral-small3.1-24b | ocr | 2 | 0 | 2/2 | unavailable | 0.3361 | 41.66 | `1534a1a3804b` |
| llama.cpp | mistral-small3.1-24b | sequence | 2 | 0 | 2/2 | unavailable | 0.8691 | 43.72 | `1534a1a3804b` |
| llama.cpp | mistral-small3.1-24b | spatial | 2 | 0 | 0/2 | unavailable | 0.6208 | 43.51 | `1534a1a3804b` |
| llama.cpp | mistral-small3.1-24b-json | chart | 2 | 0 | 2/2 | unavailable | 0.7319 | 43.73 | `199efcf8b46a` |
| llama.cpp | mistral-small3.1-24b-json | counting | 2 | 0 | 2/2 | unavailable | 0.5129 | 42.9 | `199efcf8b46a` |
| llama.cpp | mistral-small3.1-24b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.3328 | 42.06 | `199efcf8b46a` |
| llama.cpp | mistral-small3.1-24b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.881 | 43.13 | `199efcf8b46a` |
| llama.cpp | mistral-small3.1-24b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.627 | 43.07 | `199efcf8b46a` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261223T111314Z-a3e4b175-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
