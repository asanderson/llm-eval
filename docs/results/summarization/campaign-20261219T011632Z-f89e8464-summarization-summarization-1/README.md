# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-lmstudio-sum-nemotron3-33b-20261218-201535`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-8842755d14bb | model requests | 4 | 1/4 | 0.364 | 0.294 | 0.500 | 4 |
| summarization-summarization-1-8a7dd9ded893 | model requests | 4 | 1/4 | 0.773 | 0.599 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-nemotron3-33b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | nemotron3-33b | failed |
| lmstudio-nemotron3-33b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | nemotron3-33b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | nemotron3-33b | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `8842755d14bb` |
| lmstudio | nemotron3-33b | incident | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `8842755d14bb` |
| lmstudio | nemotron3-33b | lecture | 3 | 0 | 0/3 | unavailable | 0.6738 | 182.6 | `8842755d14bb` |
| lmstudio | nemotron3-33b | meeting | 3 | 0 | 3/3 | unavailable | 0.6908 | 182.4 | `8842755d14bb` |
| lmstudio | nemotron3-33b-json | correction | 3 | 0 | 0/3 | unavailable | 0.6193 | 177.6 | `8a7dd9ded893` |
| lmstudio | nemotron3-33b-json | incident | 3 | 0 | 0/3 | unavailable | 0.6838 | 179.9 | `8a7dd9ded893` |
| lmstudio | nemotron3-33b-json | lecture | 3 | 0 | 0/3 | unavailable | 0.6735 | 182.6 | `8a7dd9ded893` |
| lmstudio | nemotron3-33b-json | meeting | 3 | 0 | 3/3 | unavailable | 0.6954 | 181.2 | `8a7dd9ded893` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
