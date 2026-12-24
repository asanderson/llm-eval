# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-s7-sum-gemma3-27b-20261223-073641`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-c86503113d01 | model requests | 4 | 1/4 | 0.818 | 0.624 | 1.000 | 4 |
| summarization-summarization-1-d9cd9b8346e1 | model requests | 4 | 0/4 | 0.000 | 0.000 | 0.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-gemma3-27b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | gemma3-27b | failed |
| ollama-gemma3-27b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | gemma3-27b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | gemma3-27b | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `d9cd9b8346e1` |
| ollama | gemma3-27b | incident | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `d9cd9b8346e1` |
| ollama | gemma3-27b | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `d9cd9b8346e1` |
| ollama | gemma3-27b | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `d9cd9b8346e1` |
| ollama | gemma3-27b-json | correction | 3 | 0 | 0/3 | unavailable | 3.62 | 35.36 | `c86503113d01` |
| ollama | gemma3-27b-json | incident | 3 | 0 | 0/3 | unavailable | 4.105 | 35.57 | `c86503113d01` |
| ollama | gemma3-27b-json | lecture | 3 | 0 | 0/3 | unavailable | 4.966 | 35.64 | `c86503113d01` |
| ollama | gemma3-27b-json | meeting | 3 | 0 | 3/3 | unavailable | 2.908 | 35.08 | `c86503113d01` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261223T123727Z-c2a3dbd2-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
