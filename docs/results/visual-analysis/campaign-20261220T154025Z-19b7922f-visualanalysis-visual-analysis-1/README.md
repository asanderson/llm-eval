# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-wsl-llama.cpp-inkling-2-mini-latest-20261220t153936z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| llama.cpp-inkling-2-mini-latest-json | false | 5 | 10 | 1 | 1 | 1 |
| llama.cpp-inkling-2-mini-latest | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-inkling-2-mini-latest | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | inkling-2-mini-latest | succeeded |
| llama.cpp-inkling-2-mini-latest-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | inkling-2-mini-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | inkling-2-mini-latest | chart | 2 | 0 | 2/2 | unavailable | 1.691 | 92.85 | `5d21e0a799c6` |
| llama.cpp | inkling-2-mini-latest | counting | 2 | 0 | 2/2 | unavailable | 1.437 | 78.93 | `5d21e0a799c6` |
| llama.cpp | inkling-2-mini-latest | ocr | 2 | 0 | 2/2 | unavailable | 1.522 | 90.04 | `5d21e0a799c6` |
| llama.cpp | inkling-2-mini-latest | sequence | 2 | 0 | 2/2 | unavailable | 2.021 | 90.08 | `5d21e0a799c6` |
| llama.cpp | inkling-2-mini-latest | spatial | 2 | 0 | 2/2 | unavailable | 2.055 | 90.59 | `5d21e0a799c6` |
| llama.cpp | inkling-2-mini-latest-json | chart | 2 | 0 | 2/2 | unavailable | 1.695 | 92.62 | `44bce688c0a1` |
| llama.cpp | inkling-2-mini-latest-json | counting | 2 | 0 | 2/2 | unavailable | 1.459 | 77.53 | `44bce688c0a1` |
| llama.cpp | inkling-2-mini-latest-json | ocr | 2 | 0 | 2/2 | unavailable | 1.486 | 92.18 | `44bce688c0a1` |
| llama.cpp | inkling-2-mini-latest-json | sequence | 2 | 0 | 2/2 | unavailable | 2.053 | 88.74 | `44bce688c0a1` |
| llama.cpp | inkling-2-mini-latest-json | spatial | 2 | 0 | 2/2 | unavailable | 1.984 | 93.77 | `44bce688c0a1` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261220T154025Z-19b7922f-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
