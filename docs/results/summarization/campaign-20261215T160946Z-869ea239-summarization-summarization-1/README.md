# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-ik_llama.cpp-nemotron-3.5-lightning-latest-20261215t160929z`. Experiment run: `summarization-summarization-1`. Measured code: `cdd61c91dfe7829712558c2c9a192a188a224a91`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-0191d96c1e0a | model requests | 4 | 1/4 | 0.727 | 0.610 | 1.000 | 4 |
| summarization-summarization-1-4fcd38ef3ab2 | model requests | 4 | 1/4 | 0.727 | 0.610 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-nemotron-3.5-lightning-latest | raider-windows | windows-11-native | ik_llama.cpp | nemotron-3.5-lightning-latest | succeeded |
| ik_llama.cpp-nemotron-3.5-lightning-latest-json | raider-windows | windows-11-native | ik_llama.cpp | nemotron-3.5-lightning-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | nemotron-3.5-lightning-latest | correction | 3 | 0 | 0/3 | unavailable | 1.114 | 106.8 | `0191d96c1e0a` |
| ik_llama.cpp | nemotron-3.5-lightning-latest | incident | 3 | 0 | 0/3 | unavailable | 1.153 | 105.8 | `0191d96c1e0a` |
| ik_llama.cpp | nemotron-3.5-lightning-latest | lecture | 3 | 0 | 0/3 | unavailable | 1.203 | 106.4 | `0191d96c1e0a` |
| ik_llama.cpp | nemotron-3.5-lightning-latest | meeting | 3 | 0 | 3/3 | unavailable | 0.9691 | 103.2 | `0191d96c1e0a` |
| ik_llama.cpp | nemotron-3.5-lightning-latest-json | correction | 3 | 0 | 0/3 | unavailable | 1.182 | 100.7 | `4fcd38ef3ab2` |
| ik_llama.cpp | nemotron-3.5-lightning-latest-json | incident | 3 | 0 | 0/3 | unavailable | 1.2 | 101.7 | `4fcd38ef3ab2` |
| ik_llama.cpp | nemotron-3.5-lightning-latest-json | lecture | 3 | 0 | 0/3 | unavailable | 1.27 | 100.8 | `4fcd38ef3ab2` |
| ik_llama.cpp | nemotron-3.5-lightning-latest-json | meeting | 3 | 0 | 3/3 | unavailable | 1.025 | 97.6 | `4fcd38ef3ab2` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261215T160946Z-869ea239-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
