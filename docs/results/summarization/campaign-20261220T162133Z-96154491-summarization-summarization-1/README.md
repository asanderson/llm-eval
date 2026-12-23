# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-s7-sum-summllama3.2-3b-20261220-112055`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-4f00de80bd24 | model requests | 4 | 0/4 | 0.364 | 0.304 | 0.500 | 4 |
| summarization-summarization-1-8a6c12921b2e | model requests | 4 | 0/4 | 0.364 | 0.304 | 0.500 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-summllama3.2-3b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | summllama3.2-3b | failed |
| ollama-summllama3.2-3b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | summllama3.2-3b-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | summllama3.2-3b | correction | 3 | 0 | 0/3 | unavailable | 0.5242 | 240.3 | `8a6c12921b2e` |
| ollama | summllama3.2-3b | incident | 3 | 0 | 0/3 | unavailable | 0.6136 | 247.7 | `8a6c12921b2e` |
| ollama | summllama3.2-3b | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `8a6c12921b2e` |
| ollama | summllama3.2-3b | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `8a6c12921b2e` |
| ollama | summllama3.2-3b-json | correction | 3 | 0 | 0/3 | unavailable | 0.5182 | 243.2 | `4f00de80bd24` |
| ollama | summllama3.2-3b-json | incident | 3 | 0 | 0/3 | unavailable | 0.627 | 242.4 | `4f00de80bd24` |
| ollama | summllama3.2-3b-json | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `4f00de80bd24` |
| ollama | summllama3.2-3b-json | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `4f00de80bd24` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261220T162133Z-96154491-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
