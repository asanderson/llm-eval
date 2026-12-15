# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-ik_llama.cpp-gemma4-31b-20261215t154822z`. Experiment run: `summarization-summarization-1`. Measured code: `cdd61c91dfe7829712558c2c9a192a188a224a91`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-b4126ffed20e | model requests | 4 | 0/4 | 0.000 | 0.000 | 0.000 | 4 |
| summarization-summarization-1-c3e3a5702803 | model requests | 4 | 0/4 | 0.682 | 0.569 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-gemma4-31b | raider-windows | windows-11-native | ik_llama.cpp | gemma4-31b | failed |
| ik_llama.cpp-gemma4-31b-json | raider-windows | windows-11-native | ik_llama.cpp | gemma4-31b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | gemma4-31b | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `b4126ffed20e` |
| ik_llama.cpp | gemma4-31b | incident | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `b4126ffed20e` |
| ik_llama.cpp | gemma4-31b | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `b4126ffed20e` |
| ik_llama.cpp | gemma4-31b | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `b4126ffed20e` |
| ik_llama.cpp | gemma4-31b-json | correction | 3 | 0 | 0/3 | unavailable | 22.43 | 5.574 | `c3e3a5702803` |
| ik_llama.cpp | gemma4-31b-json | incident | 3 | 0 | 0/3 | unavailable | 22.06 | 5.575 | `c3e3a5702803` |
| ik_llama.cpp | gemma4-31b-json | lecture | 3 | 0 | 0/3 | unavailable | 24.4 | 5.533 | `c3e3a5702803` |
| ik_llama.cpp | gemma4-31b-json | meeting | 3 | 0 | 0/3 | unavailable | 18.76 | 5.596 | `c3e3a5702803` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261215T154902Z-7fee3d71-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
