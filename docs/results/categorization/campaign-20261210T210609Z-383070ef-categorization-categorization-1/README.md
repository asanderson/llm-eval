# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-s7-cat-mistral-small3.1-24b-20261210-160558`. Experiment run: `categorization-categorization-1`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-189e281991e7 | single-label | 8 | 0.5 | 0.5556 | 0.6667 | 4 | 0 | 4 / 0 / 0 |
| categorization-categorization-1-e70da62568d6 | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-mistral-small3.1-24b | raider-windows | windows-11-native | ollama | mistral-small3.1-24b | failed |
| ollama-mistral-small3.1-24b-json | raider-windows | windows-11-native | ollama | mistral-small3.1-24b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | mistral-small3.1-24b | text | 9 | 6 | 3/9 | unavailable | 0.3323 | 42.13 | `189e281991e7` |
| ollama | mistral-small3.1-24b | transcript | 12 | 3 | 9/12 | unavailable | 0.3461 | 43.34 | `189e281991e7` |
| ollama | mistral-small3.1-24b | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `189e281991e7` |
| ollama | mistral-small3.1-24b-json | text | 9 | 0 | 9/9 | unavailable | 0.3325 | 42.11 | `e70da62568d6` |
| ollama | mistral-small3.1-24b-json | transcript | 12 | 0 | 12/12 | unavailable | 0.3646 | 42.65 | `e70da62568d6` |
| ollama | mistral-small3.1-24b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.3612 | 41.53 | `e70da62568d6` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261210T210609Z-383070ef-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
