# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-wsl-ik_llama.cpp-inkling-2-mini-latest-20261220t154942z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| ik_llama.cpp-inkling-2-mini-latest | false | 5 | 10 | 1 | 1 | 1 |
| ik_llama.cpp-inkling-2-mini-latest-json | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-inkling-2-mini-latest | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | inkling-2-mini-latest | succeeded |
| ik_llama.cpp-inkling-2-mini-latest-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | inkling-2-mini-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | inkling-2-mini-latest | chart | 2 | 0 | 2/2 | unavailable | 2.031 | 78.27 | `5f4f5c1b5828` |
| ik_llama.cpp | inkling-2-mini-latest | counting | 2 | 0 | 2/2 | unavailable | 1.462 | 77.98 | `5f4f5c1b5828` |
| ik_llama.cpp | inkling-2-mini-latest | ocr | 2 | 0 | 2/2 | unavailable | 1.2 | 74.99 | `5f4f5c1b5828` |
| ik_llama.cpp | inkling-2-mini-latest | sequence | 2 | 0 | 2/2 | unavailable | 3.104 | 73.78 | `5f4f5c1b5828` |
| ik_llama.cpp | inkling-2-mini-latest | spatial | 2 | 0 | 2/2 | unavailable | 2.076 | 78.04 | `5f4f5c1b5828` |
| ik_llama.cpp | inkling-2-mini-latest-json | chart | 2 | 0 | 2/2 | unavailable | 2.089 | 76.11 | `8be678af3890` |
| ik_llama.cpp | inkling-2-mini-latest-json | counting | 2 | 0 | 2/2 | unavailable | 1.5 | 76 | `8be678af3890` |
| ik_llama.cpp | inkling-2-mini-latest-json | ocr | 2 | 0 | 2/2 | unavailable | 1.249 | 72.06 | `8be678af3890` |
| ik_llama.cpp | inkling-2-mini-latest-json | sequence | 2 | 0 | 2/2 | unavailable | 3.189 | 71.81 | `8be678af3890` |
| ik_llama.cpp | inkling-2-mini-latest-json | spatial | 2 | 0 | 2/2 | unavailable | 2.134 | 75.93 | `8be678af3890` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261220T155031Z-98b609b9-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
