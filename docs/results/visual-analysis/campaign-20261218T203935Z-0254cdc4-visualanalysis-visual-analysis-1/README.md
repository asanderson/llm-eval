# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-wsl-wsl-vis-gemma3-12b-20261218-153840`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| ollama-gemma3-12b | false | 5 | 10 | 0 | 0 | 0 |
| ollama-gemma3-12b-json | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-gemma3-12b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | gemma3-12b | succeeded |
| ollama-gemma3-12b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | gemma3-12b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | gemma3-12b | chart | 2 | 0 | 0/2 | unavailable | 0.6477 | 63.3 | `0bc3a7bae9ae` |
| ollama | gemma3-12b | counting | 2 | 0 | 0/2 | unavailable | 0.5071 | 55.42 | `0bc3a7bae9ae` |
| ollama | gemma3-12b | ocr | 2 | 0 | 0/2 | unavailable | 0.4806 | 58.29 | `0bc3a7bae9ae` |
| ollama | gemma3-12b | sequence | 2 | 0 | 0/2 | unavailable | 0.9372 | 52.32 | `0bc3a7bae9ae` |
| ollama | gemma3-12b | spatial | 2 | 0 | 0/2 | unavailable | 0.551 | 59.91 | `0bc3a7bae9ae` |
| ollama | gemma3-12b-json | chart | 2 | 0 | 2/2 | unavailable | 0.4493 | 55.65 | `93542168211d` |
| ollama | gemma3-12b-json | counting | 2 | 0 | 2/2 | unavailable | 0.3472 | 48.97 | `93542168211d` |
| ollama | gemma3-12b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.3371 | 50.44 | `93542168211d` |
| ollama | gemma3-12b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.719 | 47.29 | `93542168211d` |
| ollama | gemma3-12b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.4063 | 51.69 | `93542168211d` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261218T203935Z-0254cdc4-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
