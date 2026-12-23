# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-windows-ik_llama.cpp-mistral-small3.1-24b-20261223t111716z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `5c8c68d22e132bf2867f1eca803b9f1db6061709`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| ik_llama.cpp-mistral-small3.1-24b-json | false | 5 | 10 | 1 | 1 | 1 |
| ik_llama.cpp-mistral-small3.1-24b | false | 5 | 10 | 0.8 | 0.8571 | 0.8 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-mistral-small3.1-24b | raider-windows | windows-11-native | ik_llama.cpp | mistral-small3.1-24b | succeeded |
| ik_llama.cpp-mistral-small3.1-24b-json | raider-windows | windows-11-native | ik_llama.cpp | mistral-small3.1-24b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | mistral-small3.1-24b | chart | 2 | 0 | 2/2 | unavailable | 0.7468 | 42.85 | `b25d303c6ab6` |
| ik_llama.cpp | mistral-small3.1-24b | counting | 2 | 0 | 2/2 | unavailable | 0.5106 | 43.09 | `b25d303c6ab6` |
| ik_llama.cpp | mistral-small3.1-24b | ocr | 2 | 0 | 2/2 | unavailable | 0.3406 | 41.14 | `b25d303c6ab6` |
| ik_llama.cpp | mistral-small3.1-24b | sequence | 2 | 0 | 2/2 | unavailable | 0.9355 | 40.62 | `b25d303c6ab6` |
| ik_llama.cpp | mistral-small3.1-24b | spatial | 2 | 0 | 0/2 | unavailable | 0.6266 | 43.09 | `b25d303c6ab6` |
| ik_llama.cpp | mistral-small3.1-24b-json | chart | 2 | 0 | 2/2 | unavailable | 0.8067 | 39.67 | `93f5b8134089` |
| ik_llama.cpp | mistral-small3.1-24b-json | counting | 2 | 0 | 2/2 | unavailable | 0.5569 | 39.5 | `93f5b8134089` |
| ik_llama.cpp | mistral-small3.1-24b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.3685 | 37.99 | `93f5b8134089` |
| ik_llama.cpp | mistral-small3.1-24b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.9506 | 39.98 | `93f5b8134089` |
| ik_llama.cpp | mistral-small3.1-24b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.6757 | 39.96 | `93f5b8134089` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261223T111730Z-a9ffc35c-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
