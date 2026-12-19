# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-wsl-koboldcpp-gemma3-12b-20261219t000715z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| koboldcpp-gemma3-12b-json | false | 5 | 10 | 1 | 1 | 1 |
| koboldcpp-gemma3-12b | false | 5 | 10 | 0 | 0 | 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| koboldcpp-gemma3-12b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | gemma3-12b | succeeded |
| koboldcpp-gemma3-12b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | gemma3-12b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | gemma3-12b | chart | 2 | 0 | 0/2 | unavailable | 0.7076 | 42.4 | `79e6c8ba836e` |
| koboldcpp | gemma3-12b | counting | 2 | 0 | 0/2 | unavailable | 0.5966 | 36.98 | `79e6c8ba836e` |
| koboldcpp | gemma3-12b | ocr | 2 | 0 | 0/2 | unavailable | 0.5645 | 38.97 | `79e6c8ba836e` |
| koboldcpp | gemma3-12b | sequence | 2 | 0 | 0/2 | unavailable | 0.8686 | 44.9 | `79e6c8ba836e` |
| koboldcpp | gemma3-12b | spatial | 2 | 0 | 0/2 | unavailable | 0.7701 | 42.85 | `79e6c8ba836e` |
| koboldcpp | gemma3-12b-json | chart | 2 | 0 | 2/2 | unavailable | 0.635 | 39.38 | `56bb7aca6506` |
| koboldcpp | gemma3-12b-json | counting | 2 | 0 | 2/2 | unavailable | 0.5248 | 32.39 | `56bb7aca6506` |
| koboldcpp | gemma3-12b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.5231 | 32.5 | `56bb7aca6506` |
| koboldcpp | gemma3-12b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.7979 | 42.62 | `56bb7aca6506` |
| koboldcpp | gemma3-12b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.5652 | 37.15 | `56bb7aca6506` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261219T000815Z-452b358c-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
