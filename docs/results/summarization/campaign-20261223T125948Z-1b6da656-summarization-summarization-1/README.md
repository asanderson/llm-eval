# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-ik_llama.cpp-qwen3.8-27b-20261223t125933z`. Experiment run: `summarization-summarization-1`. Measured code: `5c8c68d22e132bf2867f1eca803b9f1db6061709`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-733da82e0de1 | model requests | 4 | 1/4 | 0.773 | 0.606 | 1.000 | 4 |
| summarization-summarization-1-9cb48c53a6c2 | model requests | 4 | 1/4 | 0.773 | 0.606 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-qwen3.8-27b | raider-windows | windows-11-native | ik_llama.cpp | qwen3.8-27b | succeeded |
| ik_llama.cpp-qwen3.8-27b-json | raider-windows | windows-11-native | ik_llama.cpp | qwen3.8-27b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | qwen3.8-27b | correction | 3 | 0 | 0/3 | unavailable | 3.409 | 35.49 | `9cb48c53a6c2` |
| ik_llama.cpp | qwen3.8-27b | incident | 3 | 0 | 0/3 | unavailable | 4.014 | 35.62 | `9cb48c53a6c2` |
| ik_llama.cpp | qwen3.8-27b | lecture | 3 | 0 | 0/3 | unavailable | 3.436 | 35.51 | `9cb48c53a6c2` |
| ik_llama.cpp | qwen3.8-27b | meeting | 3 | 0 | 3/3 | unavailable | 2.698 | 36.33 | `9cb48c53a6c2` |
| ik_llama.cpp | qwen3.8-27b-json | correction | 3 | 0 | 0/3 | unavailable | 3.362 | 35.99 | `733da82e0de1` |
| ik_llama.cpp | qwen3.8-27b-json | incident | 3 | 0 | 0/3 | unavailable | 3.954 | 36.17 | `733da82e0de1` |
| ik_llama.cpp | qwen3.8-27b-json | lecture | 3 | 0 | 0/3 | unavailable | 3.385 | 36.04 | `733da82e0de1` |
| ik_llama.cpp | qwen3.8-27b-json | meeting | 3 | 0 | 3/3 | unavailable | 2.737 | 35.8 | `733da82e0de1` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261223T125948Z-1b6da656-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
