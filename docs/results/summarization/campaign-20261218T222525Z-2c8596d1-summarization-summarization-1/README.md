# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-llama.cpp-nemotron-3.5-lightning-latest-20261218t222435z`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-2bc489417784 | model requests | 4 | 1/4 | 0.727 | 0.594 | 1.000 | 4 |
| summarization-summarization-1-6c30db5f4700 | model requests | 4 | 1/4 | 0.727 | 0.594 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-nemotron-3.5-lightning-latest | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | nemotron-3.5-lightning-latest | succeeded |
| llama.cpp-nemotron-3.5-lightning-latest-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | nemotron-3.5-lightning-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | nemotron-3.5-lightning-latest | correction | 3 | 0 | 0/3 | unavailable | 0.7461 | 197 | `2bc489417784` |
| llama.cpp | nemotron-3.5-lightning-latest | incident | 3 | 0 | 0/3 | unavailable | 0.6282 | 194.2 | `2bc489417784` |
| llama.cpp | nemotron-3.5-lightning-latest | lecture | 3 | 0 | 0/3 | unavailable | 0.6549 | 195.4 | `2bc489417784` |
| llama.cpp | nemotron-3.5-lightning-latest | meeting | 3 | 0 | 3/3 | unavailable | 0.5235 | 191 | `2bc489417784` |
| llama.cpp | nemotron-3.5-lightning-latest-json | correction | 3 | 0 | 0/3 | unavailable | 0.7499 | 196 | `6c30db5f4700` |
| llama.cpp | nemotron-3.5-lightning-latest-json | incident | 3 | 0 | 0/3 | unavailable | 0.629 | 194 | `6c30db5f4700` |
| llama.cpp | nemotron-3.5-lightning-latest-json | lecture | 3 | 0 | 0/3 | unavailable | 0.6585 | 194.4 | `6c30db5f4700` |
| llama.cpp | nemotron-3.5-lightning-latest-json | meeting | 3 | 0 | 3/3 | unavailable | 0.5237 | 191 | `6c30db5f4700` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
