# summarization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-lmstudio-sum-nemotron-3-nano-30b-20261210-142426`. Experiment run: `summarization-summarization-1`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-01c4c4c1db2f | model requests | 4 | 1/4 | 0.773 | 0.600 | 1.000 | 4 |
| summarization-summarization-1-cbd50778f352 | model requests | 4 | 1/4 | 0.773 | 0.600 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-nemotron-3-nano-30b | raider-windows | windows-11-native | lmstudio | nemotron-3-nano-30b | succeeded |
| lmstudio-nemotron-3-nano-30b-json | raider-windows | windows-11-native | lmstudio | nemotron-3-nano-30b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | nemotron-3-nano-30b | correction | 3 | 0 | 0/3 | unavailable | 6.642 | 24.54 | `01c4c4c1db2f` |
| lmstudio | nemotron-3-nano-30b | incident | 3 | 0 | 0/3 | unavailable | 6.047 | 24.48 | `01c4c4c1db2f` |
| lmstudio | nemotron-3-nano-30b | lecture | 3 | 0 | 0/3 | unavailable | 6.411 | 24.49 | `01c4c4c1db2f` |
| lmstudio | nemotron-3-nano-30b | meeting | 3 | 0 | 3/3 | unavailable | 5.122 | 24.4 | `01c4c4c1db2f` |
| lmstudio | nemotron-3-nano-30b-json | correction | 3 | 0 | 0/3 | unavailable | 6.638 | 24.55 | `cbd50778f352` |
| lmstudio | nemotron-3-nano-30b-json | incident | 3 | 0 | 0/3 | unavailable | 6.034 | 24.53 | `cbd50778f352` |
| lmstudio | nemotron-3-nano-30b-json | lecture | 3 | 0 | 0/3 | unavailable | 6.411 | 24.49 | `cbd50778f352` |
| lmstudio | nemotron-3-nano-30b-json | meeting | 3 | 0 | 3/3 | unavailable | 5.1 | 24.51 | `cbd50778f352` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261210T192518Z-6614bd5d-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
