# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-wsl-lmstudio-vis-mistral-small3.1-24b-20261223-064527`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| lmstudio-mistral-small3.1-24b | false | 5 | 10 | 0.6 | 0.5714 | 0.6 |
| lmstudio-mistral-small3.1-24b-json | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-mistral-small3.1-24b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | mistral-small3.1-24b | succeeded |
| lmstudio-mistral-small3.1-24b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | mistral-small3.1-24b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | mistral-small3.1-24b | chart | 2 | 0 | 0/2 | unavailable | 0.8159 | 44.12 | `510b0461fdf4` |
| lmstudio | mistral-small3.1-24b | counting | 2 | 0 | 2/2 | unavailable | 0.5054 | 43.53 | `510b0461fdf4` |
| lmstudio | mistral-small3.1-24b | ocr | 2 | 0 | 2/2 | unavailable | 0.3215 | 43.55 | `510b0461fdf4` |
| lmstudio | mistral-small3.1-24b | sequence | 2 | 0 | 2/2 | unavailable | 0.876 | 43.38 | `510b0461fdf4` |
| lmstudio | mistral-small3.1-24b | spatial | 2 | 0 | 0/2 | unavailable | 0.6221 | 43.4 | `510b0461fdf4` |
| lmstudio | mistral-small3.1-24b-json | chart | 2 | 0 | 2/2 | unavailable | 0.8142 | 44.22 | `c394090ff1bd` |
| lmstudio | mistral-small3.1-24b-json | counting | 2 | 0 | 2/2 | unavailable | 0.5045 | 43.6 | `c394090ff1bd` |
| lmstudio | mistral-small3.1-24b-json | ocr | 2 | 0 | 2/2 | unavailable | 0.3242 | 43.18 | `c394090ff1bd` |
| lmstudio | mistral-small3.1-24b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.8767 | 43.34 | `c394090ff1bd` |
| lmstudio | mistral-small3.1-24b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.6223 | 43.39 | `c394090ff1bd` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261223T114621Z-df87c9f2-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
