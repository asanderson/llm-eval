# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-s7-cat-inkling-2-mini-latest-20261210-140224`. Experiment run: `categorization-categorization-2`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-6fad52a77e1c | multi-label | 6 | 0.5 | 0.5222 | 0.7059 | 3 | 0 | 3 / 0 / 0 |
| categorization-categorization-2-92ce9ae40430 | multi-label | 6 | 0 | 0 | 0 | 0 | 0 | 6 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-inkling-2-mini-latest | raider-windows | windows-11-native | ollama | inkling-2-mini-latest | failed |
| ollama-inkling-2-mini-latest-json | raider-windows | windows-11-native | ollama | inkling-2-mini-latest-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | inkling-2-mini-latest | text | 6 | 6 | 0/6 | unavailable | unavailable | unavailable | `92ce9ae40430` |
| ollama | inkling-2-mini-latest | transcript | 9 | 9 | 0/9 | unavailable | unavailable | unavailable | `92ce9ae40430` |
| ollama | inkling-2-mini-latest | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `92ce9ae40430` |
| ollama | inkling-2-mini-latest-json | text | 6 | 3 | 3/6 | unavailable | 0.3439 | 69.78 | `6fad52a77e1c` |
| ollama | inkling-2-mini-latest-json | transcript | 9 | 6 | 3/9 | unavailable | 0.3182 | 81.7 | `6fad52a77e1c` |
| ollama | inkling-2-mini-latest-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.3368 | 74.22 | `6fad52a77e1c` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261210T190237Z-e7f43ba4-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
