# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-wsl-llama.cpp-kimi-vl-a3b-thinking-2506-20261220t181612z`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| llama.cpp-kimi-vl-a3b-thinking-2506-json | false | 5 | 10 | 0.4 | 0.5714 | 1 |
| llama.cpp-kimi-vl-a3b-thinking-2506 | false | 5 | 10 | 0 | 0 | 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-kimi-vl-a3b-thinking-2506 | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | kimi-vl-a3b-thinking-2506 | succeeded |
| llama.cpp-kimi-vl-a3b-thinking-2506-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | kimi-vl-a3b-thinking-2506-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | kimi-vl-a3b-thinking-2506 | chart | 2 | 0 | 0/2 | unavailable | 0.7466 | 235.8 | `a2f5dd6be057` |
| llama.cpp | kimi-vl-a3b-thinking-2506 | counting | 2 | 0 | 0/2 | unavailable | 0.4174 | 215.6 | `a2f5dd6be057` |
| llama.cpp | kimi-vl-a3b-thinking-2506 | ocr | 2 | 0 | 0/2 | unavailable | 1.095 | 233.8 | `a2f5dd6be057` |
| llama.cpp | kimi-vl-a3b-thinking-2506 | sequence | 2 | 0 | 0/2 | unavailable | 1.109 | 230.8 | `a2f5dd6be057` |
| llama.cpp | kimi-vl-a3b-thinking-2506 | spatial | 2 | 0 | 0/2 | unavailable | 0.486 | 232.5 | `a2f5dd6be057` |
| llama.cpp | kimi-vl-a3b-thinking-2506-json | chart | 2 | 0 | 0/2 | unavailable | 0.2078 | 178.5 | `a0e82d17d6b2` |
| llama.cpp | kimi-vl-a3b-thinking-2506-json | counting | 2 | 0 | 0/2 | unavailable | 0.1592 | 163.3 | `a0e82d17d6b2` |
| llama.cpp | kimi-vl-a3b-thinking-2506-json | ocr | 2 | 0 | 0/2 | unavailable | 0.1371 | 160.4 | `a0e82d17d6b2` |
| llama.cpp | kimi-vl-a3b-thinking-2506-json | sequence | 2 | 0 | 2/2 | unavailable | 0.2364 | 169.2 | `a0e82d17d6b2` |
| llama.cpp | kimi-vl-a3b-thinking-2506-json | spatial | 2 | 0 | 2/2 | unavailable | 0.1544 | 168.4 | `a0e82d17d6b2` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261220T181707Z-f5bcb98f-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
