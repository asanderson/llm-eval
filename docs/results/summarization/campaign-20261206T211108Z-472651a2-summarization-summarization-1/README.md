# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-lmstudio-sum-llama3.1-8b-20261206-161045`. Experiment run: `summarization-summarization-1`. Measured code: `789c2d8012207d126e665c4d4fbf3922ce76cb4f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-98071d66a0fb | model requests | 4 | 0/4 | 0.273 | 0.279 | 0.500 | 4 |
| summarization-summarization-1-b29f0973e5a4 | model requests | 4 | 0/4 | 0.409 | 0.421 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-llama3.1-8b | raider-windows | windows-11-native | lmstudio | llama3.1-8b | failed |
| lmstudio-llama3.1-8b-json | raider-windows | windows-11-native | lmstudio | llama3.1-8b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | llama3.1-8b | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `98071d66a0fb` |
| lmstudio | llama3.1-8b | incident | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `98071d66a0fb` |
| lmstudio | llama3.1-8b | lecture | 3 | 0 | 0/3 | unavailable | 1.1 | 91.81 | `98071d66a0fb` |
| lmstudio | llama3.1-8b | meeting | 3 | 0 | 0/3 | unavailable | 0.8372 | 95.55 | `98071d66a0fb` |
| lmstudio | llama3.1-8b-json | correction | 3 | 0 | 0/3 | unavailable | 0.7515 | 90.49 | `b29f0973e5a4` |
| lmstudio | llama3.1-8b-json | incident | 3 | 0 | 0/3 | unavailable | 0.8458 | 93.4 | `b29f0973e5a4` |
| lmstudio | llama3.1-8b-json | lecture | 3 | 0 | 0/3 | unavailable | 1.076 | 93.89 | `b29f0973e5a4` |
| lmstudio | llama3.1-8b-json | meeting | 3 | 0 | 0/3 | unavailable | 0.9008 | 88.81 | `b29f0973e5a4` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261206T211108Z-472651a2-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
