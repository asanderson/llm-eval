# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-wsl-lmstudio-vis-kimi-vl-a3b-thinking-2506-20261220-133139`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| lmstudio-kimi-vl-a3b-thinking-2506 | false | 5 | 10 | 0 | 0 | 0 |
| lmstudio-kimi-vl-a3b-thinking-2506-json | false | 5 | 10 | 0.4 | 0.5714 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-kimi-vl-a3b-thinking-2506 | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | kimi-vl-a3b-thinking-2506 | succeeded |
| lmstudio-kimi-vl-a3b-thinking-2506-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | kimi-vl-a3b-thinking-2506-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | kimi-vl-a3b-thinking-2506 | chart | 2 | 0 | 0/2 | unavailable | 0.6068 | 191.5 | `45c21d7299d7` |
| lmstudio | kimi-vl-a3b-thinking-2506 | counting | 2 | 0 | 0/2 | unavailable | 0.4864 | 195.3 | `45c21d7299d7` |
| lmstudio | kimi-vl-a3b-thinking-2506 | ocr | 2 | 0 | 0/2 | unavailable | 0.7671 | 195.7 | `45c21d7299d7` |
| lmstudio | kimi-vl-a3b-thinking-2506 | sequence | 2 | 0 | 0/2 | unavailable | 1.317 | 194.4 | `45c21d7299d7` |
| lmstudio | kimi-vl-a3b-thinking-2506 | spatial | 2 | 0 | 0/2 | unavailable | 0.6768 | 200.9 | `45c21d7299d7` |
| lmstudio | kimi-vl-a3b-thinking-2506-json | chart | 2 | 0 | 0/2 | unavailable | 0.239 | 154.8 | `4ba75677bcf9` |
| lmstudio | kimi-vl-a3b-thinking-2506-json | counting | 2 | 0 | 0/2 | unavailable | 0.1753 | 131.2 | `4ba75677bcf9` |
| lmstudio | kimi-vl-a3b-thinking-2506-json | ocr | 2 | 0 | 0/2 | unavailable | 0.1708 | 128.8 | `4ba75677bcf9` |
| lmstudio | kimi-vl-a3b-thinking-2506-json | sequence | 2 | 0 | 2/2 | unavailable | 0.2764 | 144.8 | `4ba75677bcf9` |
| lmstudio | kimi-vl-a3b-thinking-2506-json | spatial | 2 | 0 | 2/2 | unavailable | 0.1911 | 136.2 | `4ba75677bcf9` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261220T183245Z-80e75e85-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
