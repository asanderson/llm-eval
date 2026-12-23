# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-wsl-s7-vis-inkling-2-mini-latest-20261220-110055`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| ollama-inkling-2-mini-latest | false | 5 | 10 | 1 | 1 | 1 |
| ollama-inkling-2-mini-latest-json | false | 5 | 10 | 0 | 0.2143 | 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-inkling-2-mini-latest | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | inkling-2-mini-latest | succeeded |
| ollama-inkling-2-mini-latest-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | inkling-2-mini-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | inkling-2-mini-latest | chart | 2 | 0 | 2/2 | unavailable | 1.371 | 82.4 | `360a0e692b41` |
| ollama | inkling-2-mini-latest | counting | 2 | 0 | 2/2 | unavailable | 2.186 | 93.33 | `360a0e692b41` |
| ollama | inkling-2-mini-latest | ocr | 2 | 0 | 2/2 | unavailable | 0.9271 | 92.77 | `360a0e692b41` |
| ollama | inkling-2-mini-latest | sequence | 2 | 0 | 2/2 | unavailable | 1.916 | 87.81 | `360a0e692b41` |
| ollama | inkling-2-mini-latest | spatial | 2 | 0 | 2/2 | unavailable | 1.4 | 82.13 | `360a0e692b41` |
| ollama | inkling-2-mini-latest-json | chart | 2 | 0 | 0/2 | unavailable | 0.4193 | 40.58 | `3dfbb39b535b` |
| ollama | inkling-2-mini-latest-json | counting | 2 | 0 | 0/2 | unavailable | 0.3814 | 28.98 | `3dfbb39b535b` |
| ollama | inkling-2-mini-latest-json | ocr | 2 | 0 | 0/2 | unavailable | 0.3922 | 28.58 | `3dfbb39b535b` |
| ollama | inkling-2-mini-latest-json | sequence | 2 | 0 | 0/2 | unavailable | 0.7138 | 43.91 | `3dfbb39b535b` |
| ollama | inkling-2-mini-latest-json | spatial | 2 | 0 | 0/2 | unavailable | 0.5966 | 52.15 | `3dfbb39b535b` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261220T160151Z-604842de-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
