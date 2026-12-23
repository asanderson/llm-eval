# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-lmstudio-sum-kimi-vl-a3b-thinking-2506-20261220-132920`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-45c21d7299d7 | model requests | 4 | 0/4 | 0.000 | 0.000 | 0.000 | 4 |
| summarization-summarization-1-4ba75677bcf9 | model requests | 4 | 1/4 | 0.818 | 0.638 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-kimi-vl-a3b-thinking-2506 | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | kimi-vl-a3b-thinking-2506 | failed |
| lmstudio-kimi-vl-a3b-thinking-2506-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | kimi-vl-a3b-thinking-2506-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | kimi-vl-a3b-thinking-2506 | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `45c21d7299d7` |
| lmstudio | kimi-vl-a3b-thinking-2506 | incident | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `45c21d7299d7` |
| lmstudio | kimi-vl-a3b-thinking-2506 | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `45c21d7299d7` |
| lmstudio | kimi-vl-a3b-thinking-2506 | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `45c21d7299d7` |
| lmstudio | kimi-vl-a3b-thinking-2506-json | correction | 3 | 0 | 0/3 | unavailable | 0.7343 | 186.6 | `4ba75677bcf9` |
| lmstudio | kimi-vl-a3b-thinking-2506-json | incident | 3 | 0 | 0/3 | unavailable | 0.7837 | 183.7 | `4ba75677bcf9` |
| lmstudio | kimi-vl-a3b-thinking-2506-json | lecture | 3 | 0 | 0/3 | unavailable | 0.8184 | 194.3 | `4ba75677bcf9` |
| lmstudio | kimi-vl-a3b-thinking-2506-json | meeting | 3 | 0 | 3/3 | unavailable | 0.6459 | 182.7 | `4ba75677bcf9` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261220T183014Z-d550cffd-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
