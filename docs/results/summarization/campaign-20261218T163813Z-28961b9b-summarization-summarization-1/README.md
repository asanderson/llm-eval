# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-koboldcpp-nemotron-3.5-lightning-latest-20261218t163745z`. Experiment run: `summarization-summarization-1`. Measured code: `26c4f2b3459801cdd3f26d063d9f2f572e8de18e`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-5a7b4edfa950 | model requests | 4 | 1/4 | 0.773 | 0.612 | 1.000 | 4 |
| summarization-summarization-1-8bc69ec99ac6 | model requests | 4 | 1/4 | 0.773 | 0.612 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| koboldcpp-nemotron-3.5-lightning-latest | raider-windows | windows-11-native | koboldcpp | nemotron-3.5-lightning-latest | succeeded |
| koboldcpp-nemotron-3.5-lightning-latest-json | raider-windows | windows-11-native | koboldcpp | nemotron-3.5-lightning-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | nemotron-3.5-lightning-latest | correction | 3 | 0 | 0/3 | unavailable | 0.8788 | 137.7 | `5a7b4edfa950` |
| koboldcpp | nemotron-3.5-lightning-latest | incident | 3 | 0 | 0/3 | unavailable | 1.012 | 143.3 | `5a7b4edfa950` |
| koboldcpp | nemotron-3.5-lightning-latest | lecture | 3 | 0 | 0/3 | unavailable | 1.07 | 142.1 | `5a7b4edfa950` |
| koboldcpp | nemotron-3.5-lightning-latest | meeting | 3 | 0 | 3/3 | unavailable | 0.801 | 124.8 | `5a7b4edfa950` |
| koboldcpp | nemotron-3.5-lightning-latest-json | correction | 3 | 0 | 0/3 | unavailable | 1.01 | 119.8 | `8bc69ec99ac6` |
| koboldcpp | nemotron-3.5-lightning-latest-json | incident | 3 | 0 | 0/3 | unavailable | 1.176 | 123.3 | `8bc69ec99ac6` |
| koboldcpp | nemotron-3.5-lightning-latest-json | lecture | 3 | 0 | 0/3 | unavailable | 1.228 | 123.8 | `8bc69ec99ac6` |
| koboldcpp | nemotron-3.5-lightning-latest-json | meeting | 3 | 0 | 3/3 | unavailable | 0.888 | 112.6 | `8bc69ec99ac6` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261218T163813Z-28961b9b-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
