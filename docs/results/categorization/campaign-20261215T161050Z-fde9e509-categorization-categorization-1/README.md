# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-llama.cpp-nemotron3-33b-20261215t161027z`. Experiment run: `categorization-categorization-1`. Measured code: `cdd61c91dfe7829712558c2c9a192a188a224a91`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-66f990083327 | single-label | 8 | 0.875 | 0.8333 | 0.9333 | 7 | 1 | 0 / 0 / 0 |
| categorization-categorization-1-ba65385af031 | single-label | 8 | 0.875 | 0.8333 | 0.9333 | 7 | 1 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-nemotron3-33b | raider-windows | windows-11-native | llama.cpp | nemotron3-33b | succeeded |
| llama.cpp-nemotron3-33b-json | raider-windows | windows-11-native | llama.cpp | nemotron3-33b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | nemotron3-33b | text | 9 | 0 | 6/9 | unavailable | 0.1263 | 141.4 | `66f990083327` |
| llama.cpp | nemotron3-33b | transcript | 12 | 0 | 12/12 | unavailable | 0.1406 | 141.8 | `66f990083327` |
| llama.cpp | nemotron3-33b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.1391 | 143.8 | `66f990083327` |
| llama.cpp | nemotron3-33b-json | text | 9 | 0 | 6/9 | unavailable | 0.1288 | 142 | `ba65385af031` |
| llama.cpp | nemotron3-33b-json | transcript | 12 | 0 | 12/12 | unavailable | 0.1438 | 139.1 | `ba65385af031` |
| llama.cpp | nemotron3-33b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.1414 | 141.4 | `ba65385af031` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261215T161050Z-fde9e509-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
