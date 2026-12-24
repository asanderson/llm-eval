# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-s7-sum-qwen3.8-27b-20261223-082426`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-1dac9143a133 | model requests | 4 | 1/4 | 0.773 | 0.606 | 1.000 | 4 |
| summarization-summarization-1-40dd45bf1e14 | model requests | 4 | 1/4 | 0.773 | 0.606 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-qwen3.8-27b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | qwen3.8-27b | succeeded |
| ollama-qwen3.8-27b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | qwen3.8-27b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | qwen3.8-27b | correction | 3 | 0 | 0/3 | unavailable | 3.264 | 37.07 | `40dd45bf1e14` |
| ollama | qwen3.8-27b | incident | 3 | 0 | 0/3 | unavailable | 3.849 | 37.16 | `40dd45bf1e14` |
| ollama | qwen3.8-27b | lecture | 3 | 0 | 0/3 | unavailable | 3.289 | 37.1 | `40dd45bf1e14` |
| ollama | qwen3.8-27b | meeting | 3 | 0 | 3/3 | unavailable | 2.663 | 36.81 | `40dd45bf1e14` |
| ollama | qwen3.8-27b-json | correction | 3 | 0 | 0/3 | unavailable | 3.263 | 37.08 | `1dac9143a133` |
| ollama | qwen3.8-27b-json | incident | 3 | 0 | 0/3 | unavailable | 3.849 | 37.15 | `1dac9143a133` |
| ollama | qwen3.8-27b-json | lecture | 3 | 0 | 0/3 | unavailable | 3.291 | 37.07 | `1dac9143a133` |
| ollama | qwen3.8-27b-json | meeting | 3 | 0 | 3/3 | unavailable | 2.668 | 36.73 | `1dac9143a133` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261223T132511Z-75c6e088-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
