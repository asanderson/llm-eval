# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-lmstudio-cat-kimi-vl-a3b-thinking-2506-20261210-153932`. Experiment run: `categorization-categorization-1`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-418792448c61 | single-label | 8 | 0.75 | 0.7778 | 0.8 | 7 | 0 | 1 / 0 / 0 |
| categorization-categorization-1-b293343df464 | single-label | 8 | 0 | 0 | 0 | 0 | 0 | 8 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-kimi-vl-a3b-thinking-2506 | raider-windows | windows-11-native | lmstudio | kimi-vl-a3b-thinking-2506 | failed |
| lmstudio-kimi-vl-a3b-thinking-2506-json | raider-windows | windows-11-native | lmstudio | kimi-vl-a3b-thinking-2506-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | kimi-vl-a3b-thinking-2506 | text | 9 | 9 | 0/9 | unavailable | unavailable | unavailable | `b293343df464` |
| lmstudio | kimi-vl-a3b-thinking-2506 | transcript | 12 | 12 | 0/12 | unavailable | unavailable | unavailable | `b293343df464` |
| lmstudio | kimi-vl-a3b-thinking-2506 | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `b293343df464` |
| lmstudio | kimi-vl-a3b-thinking-2506-json | text | 9 | 3 | 3/9 | unavailable | 0.1361 | 132.3 | `418792448c61` |
| lmstudio | kimi-vl-a3b-thinking-2506-json | transcript | 12 | 0 | 12/12 | unavailable | 0.1424 | 131.6 | `418792448c61` |
| lmstudio | kimi-vl-a3b-thinking-2506-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.1376 | 138.1 | `418792448c61` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
