# visual-analysis results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `visual-analysis-raider-wsl-lmstudio-vis-medgemma2-e4b-20261220-135800`. Experiment run: `visualanalysis-visual-analysis-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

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
| lmstudio | medgemma2-e4b | chart | 2 | 0 | 2/2 | unavailable | 0.6498 | 38.64 | `a8cffeb2399f` |
| lmstudio | medgemma2-e4b | counting | 2 | 0 | 2/2 | unavailable | 0.5172 | 32.87 | `a8cffeb2399f` |
| lmstudio | medgemma2-e4b | ocr | 2 | 0 | 2/2 | unavailable | 0.5746 | 29.59 | `a8cffeb2399f` |
| lmstudio | medgemma2-e4b | sequence | 2 | 0 | 2/2 | unavailable | 0.7866 | 43.24 | `a8cffeb2399f` |
| lmstudio | medgemma2-e4b | spatial | 2 | 0 | 2/2 | unavailable | 0.4723 | 44.47 | `a8cffeb2399f` |
| lmstudio | medgemma2-e4b-json | chart | 2 | 0 | 2/2 | unavailable | 0.5927 | 71.15 | `8aef1789ab83` |
| lmstudio | medgemma2-e4b-json | counting | 2 | 0 | 2/2 | unavailable | 0.5749 | 49.14 | `8aef1789ab83` |
| lmstudio | medgemma2-e4b-json | ocr | 2 | 0 | 2/2 | unavailable | 2.135 | 92.52 | `8aef1789ab83` |
| lmstudio | medgemma2-e4b-json | sequence | 2 | 0 | 2/2 | unavailable | 0.8467 | 58.72 | `8aef1789ab83` |
| lmstudio | medgemma2-e4b-json | spatial | 2 | 0 | 2/2 | unavailable | 0.5897 | 56.02 | `8aef1789ab83` |

![Request latency](../../../../diagrams/results/visual-analysis/campaign-20261220T185851Z-d45375ab-visualanalysis-visual-analysis-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
