# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-wsl-llama.cpp-gemma3-12b-20261218t225816z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| llama.cpp-gemma3-12b-json | false | 5 | 10 | 1 | 1 | 1 |
| llama.cpp-gemma3-12b | false | 5 | 10 | 0 | 0 | 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-gemma3-12b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | gemma3-12b | succeeded |
| llama.cpp-gemma3-12b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | gemma3-12b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | gemma3-12b | chart | 2 | 0 | 0/2 | unavailable | 0.6389 | 64.18 | `dd413893066e` |
| llama.cpp | gemma3-12b | counting | 2 | 0 | 0/2 | unavailable | 0.3795 | 57.97 | `dd413893066e` |
| llama.cpp | gemma3-12b | ocr | 2 | 0 | 0/2 | unavailable | 0.3956 | 55.68 | `dd413893066e` |
| llama.cpp | gemma3-12b | sequence | 2 | 0 | 0/2 | unavailable | 0.7825 | 49.89 | `dd413893066e` |
| llama.cpp | gemma3-12b | spatial | 2 | 0 | 0/2 | unavailable | 0.5463 | 60.44 | `dd413893066e` |
| llama.cpp | gemma3-12b-json | chart | 2 | 0 | 2/2 | unavailable | 0.6247 | 65.64 | `9c29e7c584d8` |
| llama.cpp | gemma3-12b-json | counting | 2 | 0 | 2/2 | unavailable | 0.3841 | 57.28 | `9c29e7c584d8` |
| llama.cpp | gemma3-12b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.3754 | 58.61 | `9c29e7c584d8` |
| llama.cpp | gemma3-12b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.7424 | 52.53 | `9c29e7c584d8` |
| llama.cpp | gemma3-12b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.5299 | 62.29 | `9c29e7c584d8` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261218T225859Z-639c49cc-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
