# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-s7-nospec-cat-gemma4-26b-20261218-124107`. Experiment run: `categorization-categorization-2`. Measured code: `26c4f2b3459801cdd3f26d063d9f2f572e8de18e`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-5b408805473e | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |
| categorization-categorization-2-cc203a9dd47f | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-gemma4-26b | raider-windows | windows-11-native | ollama | gemma4-26b | succeeded |
| ollama-gemma4-26b-json | raider-windows | windows-11-native | ollama | gemma4-26b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | gemma4-26b | text | 6 | 0 | 6/6 | unavailable | 0.1773 | 80.78 | `cc203a9dd47f` |
| ollama | gemma4-26b | transcript | 9 | 0 | 9/9 | unavailable | 0.2049 | 83 | `cc203a9dd47f` |
| ollama | gemma4-26b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.2058 | 87.45 | `cc203a9dd47f` |
| ollama | gemma4-26b-json | text | 6 | 0 | 6/6 | unavailable | 0.1837 | 78.99 | `5b408805473e` |
| ollama | gemma4-26b-json | transcript | 9 | 0 | 9/9 | unavailable | 0.2088 | 83.36 | `5b408805473e` |
| ollama | gemma4-26b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.2184 | 82.42 | `5b408805473e` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261218T174124Z-d55a5adf-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
