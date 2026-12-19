# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-lmstudio-sum-llama3.1-8b-20261218-200233`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-7d41a087f7d1 | model requests | 4 | 0/4 | 0.000 | 0.000 | 0.000 | 4 |
| summarization-summarization-1-dd253c032439 | model requests | 4 | 1/4 | 0.682 | 0.498 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-llama3.1-8b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | llama3.1-8b | failed |
| lmstudio-llama3.1-8b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | llama3.1-8b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | llama3.1-8b | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `7d41a087f7d1` |
| lmstudio | llama3.1-8b | incident | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `7d41a087f7d1` |
| lmstudio | llama3.1-8b | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `7d41a087f7d1` |
| lmstudio | llama3.1-8b | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `7d41a087f7d1` |
| lmstudio | llama3.1-8b-json | correction | 3 | 0 | 0/3 | unavailable | 1.091 | 121.9 | `dd253c032439` |
| lmstudio | llama3.1-8b-json | incident | 3 | 0 | 0/3 | unavailable | 1.038 | 122.3 | `dd253c032439` |
| lmstudio | llama3.1-8b-json | lecture | 3 | 0 | 0/3 | unavailable | 0.595 | 117.7 | `dd253c032439` |
| lmstudio | llama3.1-8b-json | meeting | 3 | 0 | 3/3 | unavailable | 0.99 | 121.2 | `dd253c032439` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
