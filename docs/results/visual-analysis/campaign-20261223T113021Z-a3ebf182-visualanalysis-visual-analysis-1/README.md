# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-wsl-ik_llama.cpp-mistral-small3.1-24b-20261223t112937z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| ik_llama.cpp-mistral-small3.1-24b | false | 5 | 10 | 0.8 | 0.8571 | 0.8 |
| ik_llama.cpp-mistral-small3.1-24b-json | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-mistral-small3.1-24b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | mistral-small3.1-24b | succeeded |
| ik_llama.cpp-mistral-small3.1-24b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | mistral-small3.1-24b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | mistral-small3.1-24b | chart | 2 | 0 | 2/2 | unavailable | 0.7251 | 44.13 | `94b9f59fa55f` |
| ik_llama.cpp | mistral-small3.1-24b | counting | 2 | 0 | 2/2 | unavailable | 0.4957 | 44.38 | `94b9f59fa55f` |
| ik_llama.cpp | mistral-small3.1-24b | ocr | 2 | 0 | 2/2 | unavailable | 0.3177 | 44.07 | `94b9f59fa55f` |
| ik_llama.cpp | mistral-small3.1-24b | sequence | 2 | 0 | 2/2 | unavailable | 0.9313 | 40.8 | `94b9f59fa55f` |
| ik_llama.cpp | mistral-small3.1-24b | spatial | 2 | 0 | 0/2 | unavailable | 0.6123 | 44.1 | `94b9f59fa55f` |
| ik_llama.cpp | mistral-small3.1-24b-json | chart | 2 | 0 | 2/2 | unavailable | 0.7746 | 41.31 | `d8f2ea6dc6bb` |
| ik_llama.cpp | mistral-small3.1-24b-json | counting | 2 | 0 | 2/2 | unavailable | 0.5352 | 41.11 | `d8f2ea6dc6bb` |
| ik_llama.cpp | mistral-small3.1-24b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.3436 | 40.74 | `d8f2ea6dc6bb` |
| ik_llama.cpp | mistral-small3.1-24b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.934 | 40.69 | `d8f2ea6dc6bb` |
| ik_llama.cpp | mistral-small3.1-24b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.6551 | 41.22 | `d8f2ea6dc6bb` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261223T113021Z-a3ebf182-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
