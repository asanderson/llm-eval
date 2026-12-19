# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-ik_llama.cpp-gemma4-31b-20261218t220109z`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-1a78ed272536 | model requests | 4 | 0/4 | 0.000 | 0.000 | 0.000 | 4 |
| summarization-summarization-1-f788e00fe367 | model requests | 4 | 0/4 | 0.682 | 0.569 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-gemma4-31b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | gemma4-31b | failed |
| ik_llama.cpp-gemma4-31b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | gemma4-31b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | gemma4-31b | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `1a78ed272536` |
| ik_llama.cpp | gemma4-31b | incident | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `1a78ed272536` |
| ik_llama.cpp | gemma4-31b | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `1a78ed272536` |
| ik_llama.cpp | gemma4-31b | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `1a78ed272536` |
| ik_llama.cpp | gemma4-31b-json | correction | 3 | 0 | 0/3 | unavailable | 22.72 | 5.501 | `f788e00fe367` |
| ik_llama.cpp | gemma4-31b-json | incident | 3 | 0 | 0/3 | unavailable | 22.27 | 5.523 | `f788e00fe367` |
| ik_llama.cpp | gemma4-31b-json | lecture | 3 | 0 | 0/3 | unavailable | 24.59 | 5.49 | `f788e00fe367` |
| ik_llama.cpp | gemma4-31b-json | meeting | 3 | 0 | 0/3 | unavailable | 19.03 | 5.516 | `f788e00fe367` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
