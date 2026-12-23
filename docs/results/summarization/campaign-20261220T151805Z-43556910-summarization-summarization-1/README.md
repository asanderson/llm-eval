# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-llama.cpp-inkling-2-mini-latest-20261220t151746z`. Experiment run: `summarization-summarization-1`. Measured code: `cd968b198643351eeb631baa357853f978e3c315`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-13fd2973beab | model requests | 4 | 1/4 | 0.818 | 0.621 | 1.000 | 4 |
| summarization-summarization-1-cb9673f2f6e4 | model requests | 4 | 1/4 | 0.818 | 0.621 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-inkling-2-mini-latest | raider-windows | windows-11-native | llama.cpp | inkling-2-mini-latest | succeeded |
| llama.cpp-inkling-2-mini-latest-json | raider-windows | windows-11-native | llama.cpp | inkling-2-mini-latest-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | inkling-2-mini-latest | correction | 3 | 0 | 0/3 | unavailable | 6.084 | 96.81 | `cb9673f2f6e4` |
| llama.cpp | inkling-2-mini-latest | incident | 3 | 0 | 0/3 | unavailable | 5.36 | 97.57 | `cb9673f2f6e4` |
| llama.cpp | inkling-2-mini-latest | lecture | 3 | 0 | 0/3 | unavailable | 6.543 | 95.22 | `cb9673f2f6e4` |
| llama.cpp | inkling-2-mini-latest | meeting | 3 | 0 | 3/3 | unavailable | 5.675 | 97.28 | `cb9673f2f6e4` |
| llama.cpp | inkling-2-mini-latest-json | correction | 3 | 0 | 0/3 | unavailable | 6.09 | 96.71 | `13fd2973beab` |
| llama.cpp | inkling-2-mini-latest-json | incident | 3 | 0 | 0/3 | unavailable | 5.415 | 96.58 | `13fd2973beab` |
| llama.cpp | inkling-2-mini-latest-json | lecture | 3 | 0 | 0/3 | unavailable | 6.493 | 95.95 | `13fd2973beab` |
| llama.cpp | inkling-2-mini-latest-json | meeting | 3 | 0 | 3/3 | unavailable | 5.705 | 96.76 | `13fd2973beab` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261220T151805Z-43556910-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
