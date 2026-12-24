# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-wsl-lmstudio-sum-medgemma2-26b-20261223-090408`. Experiment run: `summarization-summarization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-6c02679353b9 | model requests | 4 | 0/4 | 0.682 | 0.571 | 1.000 | 4 |
| summarization-summarization-1-e0e2b1a7f4ea | model requests | 4 | 0/4 | 0.000 | 0.000 | 0.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-medgemma2-26b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | medgemma2-26b | failed |
| lmstudio-medgemma2-26b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | medgemma2-26b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | medgemma2-26b | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `e0e2b1a7f4ea` |
| lmstudio | medgemma2-26b | incident | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `e0e2b1a7f4ea` |
| lmstudio | medgemma2-26b | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `e0e2b1a7f4ea` |
| lmstudio | medgemma2-26b | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `e0e2b1a7f4ea` |
| lmstudio | medgemma2-26b-json | correction | 3 | 0 | 0/3 | unavailable | 1.52 | 119.1 | `6c02679353b9` |
| lmstudio | medgemma2-26b-json | incident | 3 | 0 | 0/3 | unavailable | 1.601 | 119.3 | `6c02679353b9` |
| lmstudio | medgemma2-26b-json | lecture | 3 | 0 | 0/3 | unavailable | 1.587 | 119.1 | `6c02679353b9` |
| lmstudio | medgemma2-26b-json | meeting | 3 | 0 | 0/3 | unavailable | 1.389 | 118.8 | `6c02679353b9` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261223T140505Z-a822ba0c-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
