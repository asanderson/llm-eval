# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-ik_llama.cpp-inkling-2-mini-latest-20261220t154517z`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-5f4f5c1b5828 | model requests | 4 | 1/4 | 0.773 | 0.616 | 1.000 | 4 |
| summarization-summarization-1-8be678af3890 | model requests | 4 | 1/4 | 0.773 | 0.616 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-inkling-2-mini-latest | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | inkling-2-mini-latest | succeeded |
| ik_llama.cpp-inkling-2-mini-latest-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | inkling-2-mini-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | inkling-2-mini-latest | correction | 3 | 0 | 0/3 | unavailable | 6.8 | 83.39 | `5f4f5c1b5828` |
| ik_llama.cpp | inkling-2-mini-latest | incident | 3 | 0 | 0/3 | unavailable | 6.046 | 82.87 | `5f4f5c1b5828` |
| ik_llama.cpp | inkling-2-mini-latest | lecture | 3 | 0 | 0/3 | unavailable | 6.751 | 83.25 | `5f4f5c1b5828` |
| ik_llama.cpp | inkling-2-mini-latest | meeting | 3 | 0 | 3/3 | unavailable | 6.811 | 83.69 | `5f4f5c1b5828` |
| ik_llama.cpp | inkling-2-mini-latest-json | correction | 3 | 0 | 0/3 | unavailable | 6.961 | 81.46 | `8be678af3890` |
| ik_llama.cpp | inkling-2-mini-latest-json | incident | 3 | 0 | 0/3 | unavailable | 6.118 | 81.89 | `8be678af3890` |
| ik_llama.cpp | inkling-2-mini-latest-json | lecture | 3 | 0 | 0/3 | unavailable | 6.877 | 81.73 | `8be678af3890` |
| ik_llama.cpp | inkling-2-mini-latest-json | meeting | 3 | 0 | 3/3 | unavailable | 6.966 | 81.82 | `8be678af3890` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261220T154603Z-16557f24-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
