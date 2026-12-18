# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-koboldcpp-llama3.1-8b-20261218t163320z`. Experiment run: `categorization-categorization-1`. Measured code: `26c4f2b3459801cdd3f26d063d9f2f572e8de18e`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-50f60351f621 | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |
| categorization-categorization-1-79934d99e951 | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| koboldcpp-llama3.1-8b | raider-windows | windows-11-native | koboldcpp | llama3.1-8b | succeeded |
| koboldcpp-llama3.1-8b-json | raider-windows | windows-11-native | koboldcpp | llama3.1-8b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| koboldcpp | llama3.1-8b | text | 9 | 0 | 9/9 | unavailable | 0.5916 | 23.7 | `50f60351f621` |
| koboldcpp | llama3.1-8b | transcript | 12 | 0 | 12/12 | unavailable | 0.5987 | 24.71 | `50f60351f621` |
| koboldcpp | llama3.1-8b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.5919 | 25.34 | `50f60351f621` |
| koboldcpp | llama3.1-8b-json | text | 9 | 0 | 9/9 | unavailable | 0.5915 | 24.39 | `79934d99e951` |
| koboldcpp | llama3.1-8b-json | transcript | 12 | 0 | 12/12 | unavailable | 0.5914 | 25.35 | `79934d99e951` |
| koboldcpp | llama3.1-8b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.5914 | 25.36 | `79934d99e951` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261218T163345Z-bc9c19f4-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
