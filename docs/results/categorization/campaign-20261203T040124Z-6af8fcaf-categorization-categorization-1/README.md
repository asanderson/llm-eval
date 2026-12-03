# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-run8`. Experiment run: `categorization-categorization-1`. Measured code: `dabf6d5dd39ce90a28490f62c95380e3ded37f4a`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-0b82b3de2b62 | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |
| categorization-categorization-1-600260516dde | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |
| categorization-categorization-1-972697305412 | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |
| categorization-categorization-1-bc8cee0da84b | single-label | 8 | 0.875 | 0.8333 | 0.9333 | 7 | 1 | 0 / 0 / 0 |
| categorization-categorization-1-c4e0892e297b | single-label | 8 | 0.875 | 0.8333 | 0.9333 | 7 | 1 | 0 / 0 / 0 |
| categorization-categorization-1-eef0412959bd | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-llama3.1-8b | raider-windows | windows-11-native | ollama | llama3.1-8b | succeeded |
| ollama-llama3.1-8b-json | raider-windows | windows-11-native | ollama | llama3.1-8b-json | succeeded |
| ollama-nemotron-3.5-lightning-latest | raider-windows | windows-11-native | ollama | nemotron-3.5-lightning-latest | succeeded |
| ollama-nemotron-3.5-lightning-latest-json | raider-windows | windows-11-native | ollama | nemotron-3.5-lightning-latest-json | succeeded |
| ollama-nemotron3-33b | raider-windows | windows-11-native | ollama | nemotron3-33b | succeeded |
| ollama-nemotron3-33b-json | raider-windows | windows-11-native | ollama | nemotron3-33b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | llama3.1-8b | text | 9 | 0 | 9/9 | unavailable | 0.129 | 115.3 | `972697305412` |
| ollama | llama3.1-8b | transcript | 12 | 0 | 12/12 | unavailable | 0.1241 | 119.1 | `972697305412` |
| ollama | llama3.1-8b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.1398 | 107.3 | `972697305412` |
| ollama | llama3.1-8b-json | text | 9 | 0 | 9/9 | unavailable | 0.1316 | 110.1 | `0b82b3de2b62` |
| ollama | llama3.1-8b-json | transcript | 12 | 0 | 12/12 | unavailable | 0.1273 | 112.3 | `0b82b3de2b62` |
| ollama | llama3.1-8b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.1404 | 106.8 | `0b82b3de2b62` |
| ollama | nemotron-3.5-lightning-latest | text | 9 | 0 | 9/9 | unavailable | 0.1623 | 86.24 | `600260516dde` |
| ollama | nemotron-3.5-lightning-latest | transcript | 12 | 0 | 12/12 | unavailable | 0.1456 | 103 | `600260516dde` |
| ollama | nemotron-3.5-lightning-latest | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.1467 | 102.2 | `600260516dde` |
| ollama | nemotron-3.5-lightning-latest-json | text | 9 | 0 | 9/9 | unavailable | 0.1543 | 90.72 | `eef0412959bd` |
| ollama | nemotron-3.5-lightning-latest-json | transcript | 12 | 0 | 12/12 | unavailable | 0.1673 | 89.66 | `eef0412959bd` |
| ollama | nemotron-3.5-lightning-latest-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.167 | 89.81 | `eef0412959bd` |
| ollama | nemotron3-33b | text | 9 | 0 | 6/9 | unavailable | 0.2554 | 69.64 | `bc8cee0da84b` |
| ollama | nemotron3-33b | transcript | 12 | 0 | 12/12 | unavailable | 0.2474 | 70.46 | `bc8cee0da84b` |
| ollama | nemotron3-33b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.2736 | 73.11 | `bc8cee0da84b` |
| ollama | nemotron3-33b-json | text | 9 | 0 | 6/9 | unavailable | 0.2162 | 62.35 | `c4e0892e297b` |
| ollama | nemotron3-33b-json | transcript | 12 | 0 | 12/12 | unavailable | 0.2396 | 62.64 | `c4e0892e297b` |
| ollama | nemotron3-33b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.2545 | 58.95 | `c4e0892e297b` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
