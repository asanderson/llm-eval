# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-wsl-ik_llama.cpp-kimi-vl-a3b-thinking-2506-20261220t182104z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| ik_llama.cpp-kimi-vl-a3b-thinking-2506-json | false | 5 | 10 | 0.2 | 0.5 | 1 |
| ik_llama.cpp-kimi-vl-a3b-thinking-2506 | false | 5 | 10 | 0 | 0 | 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-kimi-vl-a3b-thinking-2506 | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | kimi-vl-a3b-thinking-2506 | succeeded |
| ik_llama.cpp-kimi-vl-a3b-thinking-2506-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | kimi-vl-a3b-thinking-2506-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | kimi-vl-a3b-thinking-2506 | chart | 2 | 0 | 0/2 | unavailable | 1.204 | 212.7 | `9b2d77869f72` |
| ik_llama.cpp | kimi-vl-a3b-thinking-2506 | counting | 2 | 0 | 0/2 | unavailable | 0.4772 | 207.6 | `9b2d77869f72` |
| ik_llama.cpp | kimi-vl-a3b-thinking-2506 | ocr | 2 | 0 | 0/2 | unavailable | 0.6882 | 212.2 | `9b2d77869f72` |
| ik_llama.cpp | kimi-vl-a3b-thinking-2506 | sequence | 2 | 0 | 0/2 | unavailable | 1.222 | 209.5 | `9b2d77869f72` |
| ik_llama.cpp | kimi-vl-a3b-thinking-2506 | spatial | 2 | 0 | 0/2 | unavailable | 0.5145 | 210 | `9b2d77869f72` |
| ik_llama.cpp | kimi-vl-a3b-thinking-2506-json | chart | 2 | 0 | 0/2 | unavailable | 0.2173 | 170.3 | `93f0b0688dfc` |
| ik_llama.cpp | kimi-vl-a3b-thinking-2506-json | counting | 2 | 0 | 0/2 | unavailable | 0.1661 | 156.5 | `93f0b0688dfc` |
| ik_llama.cpp | kimi-vl-a3b-thinking-2506-json | ocr | 2 | 0 | 0/2 | unavailable | 0.1492 | 154.1 | `93f0b0688dfc` |
| ik_llama.cpp | kimi-vl-a3b-thinking-2506-json | sequence | 2 | 0 | 0/2 | unavailable | 0.2598 | 154.3 | `93f0b0688dfc` |
| ik_llama.cpp | kimi-vl-a3b-thinking-2506-json | spatial | 2 | 0 | 2/2 | unavailable | 0.1638 | 158.7 | `93f0b0688dfc` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261220T182148Z-39594b2b-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
