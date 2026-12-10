# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-lmstudio-sum-nemotron-3.5-lightning-latest-20261210-105039`. Experiment run: `summarization-summarization-1`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-5847d26eb495 | model requests | 4 | 1/4 | 0.727 | 0.610 | 1.000 | 4 |
| summarization-summarization-1-76c30705f102 | model requests | 4 | 1/4 | 0.727 | 0.610 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-nemotron-3.5-lightning-latest | raider-windows | windows-11-native | lmstudio | nemotron-3.5-lightning-latest | succeeded |
| lmstudio-nemotron-3.5-lightning-latest-json | raider-windows | windows-11-native | lmstudio | nemotron-3.5-lightning-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | nemotron-3.5-lightning-latest | correction | 3 | 0 | 0/3 | unavailable | 75.61 | 1.574 | `5847d26eb495` |
| lmstudio | nemotron-3.5-lightning-latest | incident | 3 | 0 | 0/3 | unavailable | 77.73 | 1.57 | `5847d26eb495` |
| lmstudio | nemotron-3.5-lightning-latest | lecture | 3 | 0 | 0/3 | unavailable | 81.06 | 1.579 | `5847d26eb495` |
| lmstudio | nemotron-3.5-lightning-latest | meeting | 3 | 0 | 3/3 | unavailable | 63.14 | 1.584 | `5847d26eb495` |
| lmstudio | nemotron-3.5-lightning-latest-json | correction | 3 | 0 | 0/3 | unavailable | 74.7 | 1.593 | `76c30705f102` |
| lmstudio | nemotron-3.5-lightning-latest-json | incident | 3 | 0 | 0/3 | unavailable | 77.67 | 1.571 | `76c30705f102` |
| lmstudio | nemotron-3.5-lightning-latest-json | lecture | 3 | 0 | 0/3 | unavailable | 81.05 | 1.579 | `76c30705f102` |
| lmstudio | nemotron-3.5-lightning-latest-json | meeting | 3 | 0 | 3/3 | unavailable | 63.57 | 1.573 | `76c30705f102` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261210T155255Z-3d94135c-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
