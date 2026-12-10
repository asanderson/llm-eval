# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-lmstudio-cat-llama3.1-8b-20261210-095418`. Experiment run: `categorization-categorization-2`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-98071d66a0fb | multi-label | 6 | 0.1667 | 0.1667 | 0.1667 | 1 | 0 | 5 / 0 / 0 |
| categorization-categorization-2-b29f0973e5a4 | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-llama3.1-8b | raider-windows | windows-11-native | lmstudio | llama3.1-8b | failed |
| lmstudio-llama3.1-8b-json | raider-windows | windows-11-native | lmstudio | llama3.1-8b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | llama3.1-8b | text | 6 | 3 | 3/6 | unavailable | 0.1252 | 111.8 | `98071d66a0fb` |
| lmstudio | llama3.1-8b | transcript | 9 | 9 | 0/9 | unavailable | unavailable | unavailable | `98071d66a0fb` |
| lmstudio | llama3.1-8b | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `98071d66a0fb` |
| lmstudio | llama3.1-8b-json | text | 6 | 0 | 6/6 | unavailable | 0.1743 | 115.5 | `b29f0973e5a4` |
| lmstudio | llama3.1-8b-json | transcript | 9 | 0 | 9/9 | unavailable | 0.2267 | 115.3 | `b29f0973e5a4` |
| lmstudio | llama3.1-8b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.2268 | 114.6 | `b29f0973e5a4` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261210T145447Z-f7366a48-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
