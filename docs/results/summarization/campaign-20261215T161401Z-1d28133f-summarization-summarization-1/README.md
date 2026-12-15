# summarization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `summarization-raider-windows-ik_llama.cpp-nemotron3-33b-20261215t161344z`. Experiment run: `summarization-summarization-1`. Measured code: `cdd61c91dfe7829712558c2c9a192a188a224a91`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](summarization-summary.json)

## Summarization evaluation

ROUGE-L, phrase coverage and valid citation identifiers are proxies; they do not establish factuality, entailment or completeness. Every task still needs human review for factual claims, omissions, negation, attribution and chronology.

Quality uses the first measured repetition per task. Failed and missing tasks remain in its denominator; timing uses all successful measured repetitions. Synthetic fixtures have no inference timings.

| Job | Evidence | Tasks | Proxy checks passed | Key-fact recall | ROUGE-L F1 | Citation coverage | Human review pending |
|---|---|---:|---:|---:|---:|---:|---:|
| summarization-summarization-1-681df503fd9e | model requests | 4 | 1/4 | 0.591 | 0.440 | 0.750 | 4 |
| summarization-summarization-1-c87469652ff6 | model requests | 4 | 1/4 | 0.773 | 0.592 | 1.000 | 4 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-nemotron3-33b | raider-windows | windows-11-native | ik_llama.cpp | nemotron3-33b | failed |
| ik_llama.cpp-nemotron3-33b-json | raider-windows | windows-11-native | ik_llama.cpp | nemotron3-33b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | nemotron3-33b | correction | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `681df503fd9e` |
| ik_llama.cpp | nemotron3-33b | incident | 3 | 0 | 0/3 | unavailable | 1.145 | 107.5 | `681df503fd9e` |
| ik_llama.cpp | nemotron3-33b | lecture | 3 | 0 | 0/3 | unavailable | 1.158 | 106.3 | `681df503fd9e` |
| ik_llama.cpp | nemotron3-33b | meeting | 3 | 0 | 3/3 | unavailable | 1.185 | 106.3 | `681df503fd9e` |
| ik_llama.cpp | nemotron3-33b-json | correction | 3 | 0 | 0/3 | unavailable | 1.349 | 99.35 | `c87469652ff6` |
| ik_llama.cpp | nemotron3-33b-json | incident | 3 | 0 | 0/3 | unavailable | 1.213 | 101.4 | `c87469652ff6` |
| ik_llama.cpp | nemotron3-33b-json | lecture | 3 | 0 | 0/3 | unavailable | 1.214 | 101.3 | `c87469652ff6` |
| ik_llama.cpp | nemotron3-33b-json | meeting | 3 | 0 | 3/3 | unavailable | 1.242 | 101.4 | `c87469652ff6` |

![Request latency](../../../../diagrams/results/summarization/campaign-20261215T161401Z-1d28133f-summarization-summarization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
