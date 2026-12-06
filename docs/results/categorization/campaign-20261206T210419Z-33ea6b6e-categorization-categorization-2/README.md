# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-lmstudio-cat-nemotron3-33b-20261206-160331`. Experiment run: `categorization-categorization-2`. Measured code: `789c2d8012207d126e665c4d4fbf3922ce76cb4f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-197bc71f6d1e | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |
| categorization-categorization-2-36db5cee16b5 | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-nemotron3-33b | raider-windows | windows-11-native | lmstudio | nemotron3-33b | succeeded |
| lmstudio-nemotron3-33b-json | raider-windows | windows-11-native | lmstudio | nemotron3-33b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | nemotron3-33b | text | 6 | 0 | 6/6 | unavailable | 0.8945 | 23.43 | `36db5cee16b5` |
| lmstudio | nemotron3-33b | transcript | 9 | 0 | 9/9 | unavailable | 0.99 | 23.81 | `36db5cee16b5` |
| lmstudio | nemotron3-33b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.9776 | 23.53 | `36db5cee16b5` |
| lmstudio | nemotron3-33b-json | text | 6 | 0 | 6/6 | unavailable | 0.9021 | 23.51 | `197bc71f6d1e` |
| lmstudio | nemotron3-33b-json | transcript | 9 | 0 | 9/9 | unavailable | 0.9883 | 24.07 | `197bc71f6d1e` |
| lmstudio | nemotron3-33b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.9656 | 23.82 | `197bc71f6d1e` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261206T210419Z-33ea6b6e-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
