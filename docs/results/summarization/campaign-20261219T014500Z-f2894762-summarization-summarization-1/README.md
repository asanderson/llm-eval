# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-ik_llama.cpp-gemma4-31b-swa-compress-20261219t014409z`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-920b09d658dc | model requests | 4 | 0/4 | 0.682 | 0.571 | 1.000 | 4 |
| summarization-summarization-1-cfffedcae3c8 | model requests | 4 | 0/4 | 0.000 | 0.000 | 0.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-gemma4-31b-swa-compress | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | gemma4-31b-swa-compress | failed |
| ik_llama.cpp-gemma4-31b-swa-compress-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | gemma4-31b-swa-compress-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | gemma4-31b-swa-compress | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `cfffedcae3c8` |
| ik_llama.cpp | gemma4-31b-swa-compress | incident | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `cfffedcae3c8` |
| ik_llama.cpp | gemma4-31b-swa-compress | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `cfffedcae3c8` |
| ik_llama.cpp | gemma4-31b-swa-compress | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `cfffedcae3c8` |
| ik_llama.cpp | gemma4-31b-swa-compress-json | correction | 3 | 0 | 0/3 | unavailable | 4.474 | 27.94 | `920b09d658dc` |
| ik_llama.cpp | gemma4-31b-swa-compress-json | incident | 3 | 0 | 0/3 | unavailable | 4.422 | 27.82 | `920b09d658dc` |
| ik_llama.cpp | gemma4-31b-swa-compress-json | lecture | 3 | 0 | 0/3 | unavailable | 4.714 | 28 | `920b09d658dc` |
| ik_llama.cpp | gemma4-31b-swa-compress-json | meeting | 3 | 0 | 0/3 | unavailable | 3.778 | 27.79 | `920b09d658dc` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
