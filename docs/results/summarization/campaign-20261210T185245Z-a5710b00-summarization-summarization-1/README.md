# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-lmstudio-sum-summllama3.2-3b-20261210-135224`. Experiment run: `summarization-summarization-1`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-dc5408105622 | model requests | 4 | 0/4 | 0.364 | 0.304 | 0.500 | 4 |
| summarization-summarization-1-fcae74079e70 | model requests | 4 | 0/4 | 0.364 | 0.304 | 0.500 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-summllama3.2-3b | raider-windows | windows-11-native | lmstudio | summllama3.2-3b | failed |
| lmstudio-summllama3.2-3b-json | raider-windows | windows-11-native | lmstudio | summllama3.2-3b-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | summllama3.2-3b | correction | 3 | 0 | 0/3 | unavailable | 0.5235 | 240.7 | `fcae74079e70` |
| lmstudio | summllama3.2-3b | incident | 3 | 0 | 0/3 | unavailable | 0.6339 | 239.8 | `fcae74079e70` |
| lmstudio | summllama3.2-3b | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `fcae74079e70` |
| lmstudio | summllama3.2-3b | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `fcae74079e70` |
| lmstudio | summllama3.2-3b-json | correction | 3 | 0 | 0/3 | unavailable | 0.53 | 237.7 | `dc5408105622` |
| lmstudio | summllama3.2-3b-json | incident | 3 | 0 | 0/3 | unavailable | 0.6346 | 239.5 | `dc5408105622` |
| lmstudio | summllama3.2-3b-json | lecture | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `dc5408105622` |
| lmstudio | summllama3.2-3b-json | meeting | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `dc5408105622` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261210T185245Z-a5710b00-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
