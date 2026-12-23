# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-lmstudio-sum-qwen3.8-27b-20261223-083106`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-2aaf2029bf62 | model requests | 4 | 1/4 | 0.773 | 0.606 | 1.000 | 4 |
| summarization-summarization-1-d622afcb43a2 | model requests | 4 | 1/4 | 0.773 | 0.606 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-qwen3.8-27b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | qwen3.8-27b | succeeded |
| lmstudio-qwen3.8-27b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | qwen3.8-27b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | qwen3.8-27b | correction | 3 | 0 | 0/3 | unavailable | 3.32 | 36.45 | `2aaf2029bf62` |
| lmstudio | qwen3.8-27b | incident | 3 | 0 | 0/3 | unavailable | 3.91 | 36.58 | `2aaf2029bf62` |
| lmstudio | qwen3.8-27b | lecture | 3 | 0 | 0/3 | unavailable | 3.349 | 36.43 | `2aaf2029bf62` |
| lmstudio | qwen3.8-27b | meeting | 3 | 0 | 3/3 | unavailable | 2.708 | 36.19 | `2aaf2029bf62` |
| lmstudio | qwen3.8-27b-json | correction | 3 | 0 | 0/3 | unavailable | 3.327 | 36.37 | `d622afcb43a2` |
| lmstudio | qwen3.8-27b-json | incident | 3 | 0 | 0/3 | unavailable | 3.917 | 36.51 | `d622afcb43a2` |
| lmstudio | qwen3.8-27b-json | lecture | 3 | 0 | 0/3 | unavailable | 3.351 | 36.4 | `d622afcb43a2` |
| lmstudio | qwen3.8-27b-json | meeting | 3 | 0 | 3/3 | unavailable | 2.717 | 36.07 | `d622afcb43a2` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261223T133201Z-14b042ec-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
