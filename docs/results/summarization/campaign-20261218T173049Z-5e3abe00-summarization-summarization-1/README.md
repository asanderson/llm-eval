# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-lmstudio-nospec-sum-qwen3.8-27b-20261218-123018`. Experiment run: `summarization-summarization-1`. Measured code: `26c4f2b3459801cdd3f26d063d9f2f572e8de18e`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-60ef0e6bd315 | model requests | 4 | 1/4 | 0.773 | 0.606 | 1.000 | 4 |
| summarization-summarization-1-a3be8c6952d6 | model requests | 4 | 1/4 | 0.773 | 0.606 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-qwen3.8-27b | raider-windows | windows-11-native | lmstudio | qwen3.8-27b | succeeded |
| lmstudio-qwen3.8-27b-json | raider-windows | windows-11-native | lmstudio | qwen3.8-27b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | qwen3.8-27b | correction | 3 | 0 | 0/3 | unavailable | 3.316 | 36.5 | `a3be8c6952d6` |
| lmstudio | qwen3.8-27b | incident | 3 | 0 | 0/3 | unavailable | 3.902 | 36.65 | `a3be8c6952d6` |
| lmstudio | qwen3.8-27b | lecture | 3 | 0 | 0/3 | unavailable | 3.337 | 36.56 | `a3be8c6952d6` |
| lmstudio | qwen3.8-27b | meeting | 3 | 0 | 3/3 | unavailable | 2.695 | 36.36 | `a3be8c6952d6` |
| lmstudio | qwen3.8-27b-json | correction | 3 | 0 | 0/3 | unavailable | 3.317 | 36.48 | `60ef0e6bd315` |
| lmstudio | qwen3.8-27b-json | incident | 3 | 0 | 0/3 | unavailable | 3.901 | 36.66 | `60ef0e6bd315` |
| lmstudio | qwen3.8-27b-json | lecture | 3 | 0 | 0/3 | unavailable | 3.337 | 36.55 | `60ef0e6bd315` |
| lmstudio | qwen3.8-27b-json | meeting | 3 | 0 | 3/3 | unavailable | 2.691 | 36.42 | `60ef0e6bd315` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261218T173049Z-5e3abe00-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
