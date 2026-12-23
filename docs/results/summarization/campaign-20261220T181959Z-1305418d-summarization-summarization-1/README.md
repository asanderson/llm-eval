# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-ik_llama.cpp-kimi-vl-a3b-thinking-2506-20261220t181904z`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-93f0b0688dfc | model requests | 4 | 1/4 | 0.818 | 0.638 | 1.000 | 4 |
| summarization-summarization-1-9b2d77869f72 | model requests | 4 | 0/4 | 0.000 | 0.000 | 0.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-kimi-vl-a3b-thinking-2506 | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | kimi-vl-a3b-thinking-2506 | failed |
| ik_llama.cpp-kimi-vl-a3b-thinking-2506-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | kimi-vl-a3b-thinking-2506-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | kimi-vl-a3b-thinking-2506 | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `9b2d77869f72` |
| ik_llama.cpp | kimi-vl-a3b-thinking-2506 | incident | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `9b2d77869f72` |
| ik_llama.cpp | kimi-vl-a3b-thinking-2506 | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `9b2d77869f72` |
| ik_llama.cpp | kimi-vl-a3b-thinking-2506 | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `9b2d77869f72` |
| ik_llama.cpp | kimi-vl-a3b-thinking-2506-json | correction | 3 | 0 | 0/3 | unavailable | 0.6915 | 198.1 | `93f0b0688dfc` |
| ik_llama.cpp | kimi-vl-a3b-thinking-2506-json | incident | 3 | 0 | 0/3 | unavailable | 0.6925 | 200.7 | `93f0b0688dfc` |
| ik_llama.cpp | kimi-vl-a3b-thinking-2506-json | lecture | 3 | 0 | 0/3 | unavailable | 0.7853 | 202.5 | `93f0b0688dfc` |
| ik_llama.cpp | kimi-vl-a3b-thinking-2506-json | meeting | 3 | 0 | 3/3 | unavailable | 0.5903 | 199.9 | `93f0b0688dfc` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261220T181959Z-1305418d-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
