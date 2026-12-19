# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-ik_llama.cpp-nemotron-3.5-lightning-latest-20261218t222644z`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-a099af39fc91 | model requests | 4 | 1/4 | 0.727 | 0.610 | 1.000 | 4 |
| summarization-summarization-1-f889e6315a44 | model requests | 4 | 1/4 | 0.727 | 0.610 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-nemotron-3.5-lightning-latest | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | nemotron-3.5-lightning-latest | succeeded |
| ik_llama.cpp-nemotron-3.5-lightning-latest-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | nemotron-3.5-lightning-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | nemotron-3.5-lightning-latest | correction | 3 | 0 | 0/3 | unavailable | 1.154 | 103.2 | `a099af39fc91` |
| ik_llama.cpp | nemotron-3.5-lightning-latest | incident | 3 | 0 | 0/3 | unavailable | 1.18 | 103.4 | `a099af39fc91` |
| ik_llama.cpp | nemotron-3.5-lightning-latest | lecture | 3 | 0 | 0/3 | unavailable | 1.235 | 103.7 | `a099af39fc91` |
| ik_llama.cpp | nemotron-3.5-lightning-latest | meeting | 3 | 0 | 3/3 | unavailable | 0.979 | 102.1 | `a099af39fc91` |
| ik_llama.cpp | nemotron-3.5-lightning-latest-json | correction | 3 | 0 | 0/3 | unavailable | 1.152 | 103.3 | `f889e6315a44` |
| ik_llama.cpp | nemotron-3.5-lightning-latest-json | incident | 3 | 0 | 0/3 | unavailable | 1.175 | 103.8 | `f889e6315a44` |
| ik_llama.cpp | nemotron-3.5-lightning-latest-json | lecture | 3 | 0 | 0/3 | unavailable | 1.235 | 103.7 | `f889e6315a44` |
| ik_llama.cpp | nemotron-3.5-lightning-latest-json | meeting | 3 | 0 | 3/3 | unavailable | 0.9818 | 101.9 | `f889e6315a44` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
