# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-run8`. Experiment run: `categorization-categorization-2`. Measured code: `dabf6d5dd39ce90a28490f62c95380e3ded37f4a`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-0b82b3de2b62 | multi-label | 6 | 0.8333 | 0.8333 | 0.9524 | 5 | 0 | 1 / 0 / 0 |
| categorization-categorization-2-600260516dde | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |
| categorization-categorization-2-972697305412 | multi-label | 6 | 0.8333 | 0.8333 | 0.9524 | 5 | 0 | 1 / 0 / 0 |
| categorization-categorization-2-bc8cee0da84b | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |
| categorization-categorization-2-c4e0892e297b | multi-label | 6 | 0.8333 | 0.8333 | 0.9524 | 5 | 1 | 0 / 0 / 0 |
| categorization-categorization-2-eef0412959bd | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-llama3.1-8b | raider-windows | windows-11-native | ollama | llama3.1-8b | failed |
| ollama-llama3.1-8b-json | raider-windows | windows-11-native | ollama | llama3.1-8b-json | failed |
| ollama-nemotron-3.5-lightning-latest | raider-windows | windows-11-native | ollama | nemotron-3.5-lightning-latest | succeeded |
| ollama-nemotron-3.5-lightning-latest-json | raider-windows | windows-11-native | ollama | nemotron-3.5-lightning-latest-json | succeeded |
| ollama-nemotron3-33b | raider-windows | windows-11-native | ollama | nemotron3-33b | succeeded |
| ollama-nemotron3-33b-json | raider-windows | windows-11-native | ollama | nemotron3-33b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | llama3.1-8b | text | 6 | 3 | 3/6 | unavailable | 0.1917 | 114.8 | `972697305412` |
| ollama | llama3.1-8b | transcript | 9 | 0 | 9/9 | unavailable | 0.1595 | 122.5 | `972697305412` |
| ollama | llama3.1-8b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.1814 | 121.3 | `972697305412` |
| ollama | llama3.1-8b-json | text | 6 | 3 | 3/6 | unavailable | 0.1893 | 116.2 | `0b82b3de2b62` |
| ollama | llama3.1-8b-json | transcript | 9 | 0 | 9/9 | unavailable | 0.1724 | 114.5 | `0b82b3de2b62` |
| ollama | llama3.1-8b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.1932 | 113.9 | `0b82b3de2b62` |
| ollama | nemotron-3.5-lightning-latest | text | 6 | 0 | 6/6 | unavailable | 0.1728 | 110.2 | `600260516dde` |
| ollama | nemotron-3.5-lightning-latest | transcript | 9 | 0 | 9/9 | unavailable | 0.1957 | 111.3 | `600260516dde` |
| ollama | nemotron-3.5-lightning-latest | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.2118 | 103.9 | `600260516dde` |
| ollama | nemotron-3.5-lightning-latest-json | text | 6 | 0 | 6/6 | unavailable | 0.1828 | 101.5 | `eef0412959bd` |
| ollama | nemotron-3.5-lightning-latest-json | transcript | 9 | 0 | 9/9 | unavailable | 0.1979 | 101.4 | `eef0412959bd` |
| ollama | nemotron-3.5-lightning-latest-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.2172 | 101.3 | `eef0412959bd` |
| ollama | nemotron3-33b | text | 6 | 0 | 6/6 | unavailable | 0.2983 | 70.71 | `bc8cee0da84b` |
| ollama | nemotron3-33b | transcript | 9 | 0 | 9/9 | unavailable | 0.3054 | 78.09 | `bc8cee0da84b` |
| ollama | nemotron3-33b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.2986 | 77.02 | `bc8cee0da84b` |
| ollama | nemotron3-33b-json | text | 6 | 0 | 3/6 | unavailable | 0.2276 | 64.54 | `c4e0892e297b` |
| ollama | nemotron3-33b-json | transcript | 9 | 0 | 9/9 | unavailable | 0.2851 | 65.41 | `c4e0892e297b` |
| ollama | nemotron3-33b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.2447 | 73.57 | `c4e0892e297b` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261203T040124Z-6af8fcaf-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
