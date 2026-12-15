# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-llama.cpp-nemotron-3.5-lightning-latest-20261215t160739z`. Experiment run: `summarization-summarization-1`. Measured code: `cdd61c91dfe7829712558c2c9a192a188a224a91`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-4fe58b101eeb | model requests | 4 | 1/4 | 0.727 | 0.594 | 1.000 | 4 |
| summarization-summarization-1-b2c6afbed10e | model requests | 4 | 1/4 | 0.727 | 0.594 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-nemotron-3.5-lightning-latest | raider-windows | windows-11-native | llama.cpp | nemotron-3.5-lightning-latest | succeeded |
| llama.cpp-nemotron-3.5-lightning-latest-json | raider-windows | windows-11-native | llama.cpp | nemotron-3.5-lightning-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | nemotron-3.5-lightning-latest | correction | 3 | 0 | 0/3 | unavailable | 0.7526 | 195.3 | `b2c6afbed10e` |
| llama.cpp | nemotron-3.5-lightning-latest | incident | 3 | 0 | 0/3 | unavailable | 0.6322 | 193 | `b2c6afbed10e` |
| llama.cpp | nemotron-3.5-lightning-latest | lecture | 3 | 0 | 0/3 | unavailable | 0.6511 | 196.6 | `b2c6afbed10e` |
| llama.cpp | nemotron-3.5-lightning-latest | meeting | 3 | 0 | 3/3 | unavailable | 0.5269 | 189.8 | `b2c6afbed10e` |
| llama.cpp | nemotron-3.5-lightning-latest-json | correction | 3 | 0 | 0/3 | unavailable | 0.7494 | 196.2 | `4fe58b101eeb` |
| llama.cpp | nemotron-3.5-lightning-latest-json | incident | 3 | 0 | 0/3 | unavailable | 0.6364 | 191.7 | `4fe58b101eeb` |
| llama.cpp | nemotron-3.5-lightning-latest-json | lecture | 3 | 0 | 0/3 | unavailable | 0.6652 | 192.4 | `4fe58b101eeb` |
| llama.cpp | nemotron-3.5-lightning-latest-json | meeting | 3 | 0 | 3/3 | unavailable | 0.5257 | 190.2 | `4fe58b101eeb` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261215T160759Z-95c8eff7-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
