# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-llama.cpp-phi4-reasoning-plus-20261220t190325z`. Experiment run: `categorization-categorization-2`. Measured code: `cd968b198643351eeb631baa357853f978e3c315`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-8e356f69c832 | multi-label | 6 | 0 | 0 | 0 | 0 | 0 | 6 / 0 / 0 |
| categorization-categorization-2-a98ccfd2bf90 | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-phi4-reasoning-plus | raider-windows | windows-11-native | llama.cpp | phi4-reasoning-plus | failed |
| llama.cpp-phi4-reasoning-plus-json | raider-windows | windows-11-native | llama.cpp | phi4-reasoning-plus-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | phi4-reasoning-plus | text | 6 | 6 | 0/6 | unavailable | unavailable | unavailable | `8e356f69c832` |
| llama.cpp | phi4-reasoning-plus | transcript | 9 | 9 | 0/9 | unavailable | unavailable | unavailable | `8e356f69c832` |
| llama.cpp | phi4-reasoning-plus | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `8e356f69c832` |
| llama.cpp | phi4-reasoning-plus-json | text | 6 | 0 | 6/6 | unavailable | 0.2549 | 60.18 | `a98ccfd2bf90` |
| llama.cpp | phi4-reasoning-plus-json | transcript | 9 | 0 | 9/9 | unavailable | 0.3456 | 63.56 | `a98ccfd2bf90` |
| llama.cpp | phi4-reasoning-plus-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.3507 | 62.73 | `a98ccfd2bf90` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T190341Z-62fb3268-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
