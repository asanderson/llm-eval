# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-wsl-lmstudio-vis-medgemma2-e4b-20261223-115631`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `e5fc66944760d696916c91e8fe11e617b89e1e1f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](visual-analysis-summary.json)

## Visual analysis scores

Task scores use the first measured repetition of each task, including errors. Warmups are excluded; timing uses all successful measured repetitions. These original fixtures check the harness and do not establish accuracy on representative images or native video.

[Category scores, field denominators, failures and timing](visual-analysis-summary.json)

| Case | Synthetic | Tasks | Requests | Exact task accuracy | Field accuracy | Valid format |
|---|---|---:|---:|---:|---:|---:|
| lmstudio-medgemma2-e4b-json | false | 5 | 10 | 1 | 1 | 1 |
| lmstudio-medgemma2-e4b | false | 5 | 10 | 1 | 1 | 1 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-medgemma2-e4b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | medgemma2-e4b | succeeded |
| lmstudio-medgemma2-e4b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | medgemma2-e4b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | medgemma2-e4b | chart | 2 | 0 | 2/2 | unavailable | 0.2306 | 108.5 | `a8cffeb2399f` |
| lmstudio | medgemma2-e4b | counting | 2 | 0 | 2/2 | unavailable | 0.1717 | 99 | `a8cffeb2399f` |
| lmstudio | medgemma2-e4b | ocr | 2 | 0 | 2/2 | unavailable | 0.1681 | 101.2 | `a8cffeb2399f` |
| lmstudio | medgemma2-e4b | sequence | 2 | 0 | 2/2 | unavailable | 0.3218 | 105.7 | `a8cffeb2399f` |
| lmstudio | medgemma2-e4b | spatial | 2 | 0 | 2/2 | unavailable | 0.1978 | 106.2 | `a8cffeb2399f` |
| lmstudio | medgemma2-e4b-json | chart | 2 | 0 | 2/2 | unavailable | 0.3645 | 112.5 | `8aef1789ab83` |
| lmstudio | medgemma2-e4b-json | counting | 2 | 0 | 2/2 | unavailable | 0.2706 | 103.5 | `8aef1789ab83` |
| lmstudio | medgemma2-e4b-json | ocr | 2 | 0 | 2/2 | unavailable | 1.576 | 125 | `8aef1789ab83` |
| lmstudio | medgemma2-e4b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.444 | 110.4 | `8aef1789ab83` |
| lmstudio | medgemma2-e4b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.3087 | 106.9 | `8aef1789ab83` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261223T165722Z-66b5516c-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
