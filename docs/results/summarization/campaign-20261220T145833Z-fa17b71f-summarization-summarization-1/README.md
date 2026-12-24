# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-s7-sum-nemotron-3-nano-30b-20261220-095726`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-89fb89f1c80b | model requests | 4 | 1/4 | 0.773 | 0.600 | 1.000 | 4 |
| summarization-summarization-1-f20b721547f1 | model requests | 4 | 1/4 | 0.773 | 0.600 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-nemotron-3-nano-30b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | nemotron-3-nano-30b | succeeded |
| ollama-nemotron-3-nano-30b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | nemotron-3-nano-30b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | nemotron-3-nano-30b | correction | 3 | 0 | 0/3 | unavailable | 10.4 | 15.67 | `f20b721547f1` |
| ollama | nemotron-3-nano-30b | incident | 3 | 0 | 0/3 | unavailable | 8.965 | 16.51 | `f20b721547f1` |
| ollama | nemotron-3-nano-30b | lecture | 3 | 0 | 0/3 | unavailable | 9.689 | 16.2 | `f20b721547f1` |
| ollama | nemotron-3-nano-30b | meeting | 3 | 0 | 3/3 | unavailable | 7.11 | 17.58 | `f20b721547f1` |
| ollama | nemotron-3-nano-30b-json | correction | 3 | 0 | 0/3 | unavailable | 10.01 | 16.29 | `89fb89f1c80b` |
| ollama | nemotron-3-nano-30b-json | incident | 3 | 0 | 0/3 | unavailable | 9.252 | 16 | `89fb89f1c80b` |
| ollama | nemotron-3-nano-30b-json | lecture | 3 | 0 | 0/3 | unavailable | 9.92 | 15.83 | `89fb89f1c80b` |
| ollama | nemotron-3-nano-30b-json | meeting | 3 | 0 | 3/3 | unavailable | 8.033 | 15.56 | `89fb89f1c80b` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261220T145833Z-fa17b71f-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
