# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-ik_llama.cpp-llama3.1-8b-20261215t160531z`. Experiment run: `categorization-categorization-2`. Measured code: `cdd61c91dfe7829712558c2c9a192a188a224a91`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-0481038817cb | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |
| categorization-categorization-2-3e6d7f3b9207 | multi-label | 6 | 0.1667 | 0.1667 | 0.1667 | 1 | 0 | 5 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-llama3.1-8b | raider-windows | windows-11-native | ik_llama.cpp | llama3.1-8b | failed |
| ik_llama.cpp-llama3.1-8b-json | raider-windows | windows-11-native | ik_llama.cpp | llama3.1-8b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | llama3.1-8b | text | 6 | 3 | 3/6 | unavailable | 0.1255 | 111.5 | `3e6d7f3b9207` |
| ik_llama.cpp | llama3.1-8b | transcript | 9 | 9 | 0/9 | unavailable | unavailable | unavailable | `3e6d7f3b9207` |
| ik_llama.cpp | llama3.1-8b | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `3e6d7f3b9207` |
| ik_llama.cpp | llama3.1-8b-json | text | 6 | 0 | 6/6 | unavailable | 0.1859 | 109.5 | `0481038817cb` |
| ik_llama.cpp | llama3.1-8b-json | transcript | 9 | 0 | 9/9 | unavailable | 0.2277 | 114.2 | `0481038817cb` |
| ik_llama.cpp | llama3.1-8b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.2249 | 115.6 | `0481038817cb` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261215T160540Z-3f71b63f-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
