# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-s7-nospec-sum-qwen3.8-27b-20261218-122449`. Experiment run: `summarization-summarization-1`. Measured code: `26c4f2b3459801cdd3f26d063d9f2f572e8de18e`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-d1686175bf7f | model requests | 4 | 1/4 | 0.773 | 0.606 | 1.000 | 4 |
| summarization-summarization-1-dc561203263f | model requests | 4 | 1/4 | 0.773 | 0.606 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-qwen3.8-27b | raider-windows | windows-11-native | ollama | qwen3.8-27b | succeeded |
| ollama-qwen3.8-27b-json | raider-windows | windows-11-native | ollama | qwen3.8-27b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | qwen3.8-27b | correction | 3 | 0 | 0/3 | unavailable | 3.25 | 37.23 | `dc561203263f` |
| ollama | qwen3.8-27b | incident | 3 | 0 | 0/3 | unavailable | 3.803 | 37.6 | `dc561203263f` |
| ollama | qwen3.8-27b | lecture | 3 | 0 | 0/3 | unavailable | 3.28 | 37.2 | `dc561203263f` |
| ollama | qwen3.8-27b | meeting | 3 | 0 | 3/3 | unavailable | 2.652 | 36.96 | `dc561203263f` |
| ollama | qwen3.8-27b-json | correction | 3 | 0 | 0/3 | unavailable | 3.234 | 37.41 | `d1686175bf7f` |
| ollama | qwen3.8-27b-json | incident | 3 | 0 | 0/3 | unavailable | 3.794 | 37.69 | `d1686175bf7f` |
| ollama | qwen3.8-27b-json | lecture | 3 | 0 | 0/3 | unavailable | 3.257 | 37.46 | `d1686175bf7f` |
| ollama | qwen3.8-27b-json | meeting | 3 | 0 | 3/3 | unavailable | 2.629 | 37.28 | `d1686175bf7f` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261218T172505Z-ef2495d3-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
