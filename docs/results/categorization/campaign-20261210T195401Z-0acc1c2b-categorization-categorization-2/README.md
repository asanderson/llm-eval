# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-lmstudio-cat-medgemma2-e4b-20261210-145334`. Experiment run: `categorization-categorization-2`. Measured code: `7b0e2ac849f9511cf9b51fd1f769914b941249be`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-2e9e88aea42f | multi-label | 6 | 0.3333 | 0.3611 | 0.5333 | 2 | 0 | 4 / 0 / 0 |
| categorization-categorization-2-7c49f82efa7a | multi-label | 6 | 0.1667 | 0.1667 | 0.1667 | 1 | 0 | 5 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| lmstudio-medgemma2-e4b | raider-windows | windows-11-native | lmstudio | medgemma2-e4b | failed |
| lmstudio-medgemma2-e4b-json | raider-windows | windows-11-native | lmstudio | medgemma2-e4b-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| lmstudio | medgemma2-e4b | text | 6 | 3 | 3/6 | unavailable | 0.1264 | 102.8 | `7c49f82efa7a` |
| lmstudio | medgemma2-e4b | transcript | 9 | 9 | 0/9 | unavailable | unavailable | unavailable | `7c49f82efa7a` |
| lmstudio | medgemma2-e4b | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `7c49f82efa7a` |
| lmstudio | medgemma2-e4b-json | text | 6 | 6 | 0/6 | unavailable | unavailable | unavailable | `2e9e88aea42f` |
| lmstudio | medgemma2-e4b-json | transcript | 9 | 3 | 6/9 | unavailable | 0.3045 | 118.3 | `2e9e88aea42f` |
| lmstudio | medgemma2-e4b-json | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `2e9e88aea42f` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261210T195401Z-0acc1c2b-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
