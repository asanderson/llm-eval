# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-lmstudio-cat-kimi-vl-a3b-thinking-2506-20261210-153932`. Experiment run: `categorization-categorization-2`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-418792448c61 | multi-label | 6 | 0.6667 | 0.7778 | 0.9 | 5 | 0 | 1 / 0 / 0 |
| categorization-categorization-2-b293343df464 | multi-label | 6 | 0 | 0 | 0 | 0 | 0 | 6 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-kimi-vl-a3b-thinking-2506 | raider-windows | windows-11-native | lmstudio | kimi-vl-a3b-thinking-2506 | failed |
| lmstudio-kimi-vl-a3b-thinking-2506-json | raider-windows | windows-11-native | lmstudio | kimi-vl-a3b-thinking-2506-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | kimi-vl-a3b-thinking-2506 | text | 6 | 6 | 0/6 | unavailable | unavailable | unavailable | `b293343df464` |
| lmstudio | kimi-vl-a3b-thinking-2506 | transcript | 9 | 9 | 0/9 | unavailable | unavailable | unavailable | `b293343df464` |
| lmstudio | kimi-vl-a3b-thinking-2506 | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `b293343df464` |
| lmstudio | kimi-vl-a3b-thinking-2506-json | text | 6 | 3 | 3/6 | unavailable | 0.1531 | 143.7 | `418792448c61` |
| lmstudio | kimi-vl-a3b-thinking-2506-json | transcript | 9 | 0 | 9/9 | unavailable | 0.1571 | 137.5 | `418792448c61` |
| lmstudio | kimi-vl-a3b-thinking-2506-json | visual-evidence | 3 | 0 | 0/3 | unavailable | 0.1859 | 123.7 | `418792448c61` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261210T204003Z-721ee76f-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
