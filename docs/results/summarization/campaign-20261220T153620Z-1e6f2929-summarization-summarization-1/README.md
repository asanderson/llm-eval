# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-llama.cpp-inkling-2-mini-latest-20261220t153533z`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-44bce688c0a1 | model requests | 4 | 1/4 | 0.818 | 0.621 | 1.000 | 4 |
| summarization-summarization-1-5d21e0a799c6 | model requests | 4 | 1/4 | 0.818 | 0.621 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-inkling-2-mini-latest | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | inkling-2-mini-latest | succeeded |
| llama.cpp-inkling-2-mini-latest-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | inkling-2-mini-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | inkling-2-mini-latest | correction | 3 | 0 | 0/3 | unavailable | 6.065 | 97.11 | `5d21e0a799c6` |
| llama.cpp | inkling-2-mini-latest | incident | 3 | 0 | 0/3 | unavailable | 5.534 | 94.51 | `5d21e0a799c6` |
| llama.cpp | inkling-2-mini-latest | lecture | 3 | 0 | 0/3 | unavailable | 6.445 | 96.66 | `5d21e0a799c6` |
| llama.cpp | inkling-2-mini-latest | meeting | 3 | 0 | 3/3 | unavailable | 5.688 | 97.04 | `5d21e0a799c6` |
| llama.cpp | inkling-2-mini-latest-json | correction | 3 | 0 | 0/3 | unavailable | 6.066 | 97.1 | `44bce688c0a1` |
| llama.cpp | inkling-2-mini-latest-json | incident | 3 | 0 | 0/3 | unavailable | 5.392 | 96.99 | `44bce688c0a1` |
| llama.cpp | inkling-2-mini-latest-json | lecture | 3 | 0 | 0/3 | unavailable | 6.423 | 96.99 | `44bce688c0a1` |
| llama.cpp | inkling-2-mini-latest-json | meeting | 3 | 0 | 3/3 | unavailable | 5.693 | 96.97 | `44bce688c0a1` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261220T153620Z-1e6f2929-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
