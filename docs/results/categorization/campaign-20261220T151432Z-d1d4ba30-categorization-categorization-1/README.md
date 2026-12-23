# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-llama.cpp-inkling-2-mini-latest-20261220t151413z`. Experiment run: `categorization-categorization-1`. Measured code: `cd968b198643351eeb631baa357853f978e3c315`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-13fd2973beab | single-label | 8 | 0 | 0 | 0 | 0 | 0 | 8 / 0 / 0 |
| categorization-categorization-1-cb9673f2f6e4 | single-label | 8 | 0 | 0 | 0 | 0 | 0 | 8 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-inkling-2-mini-latest | raider-windows | windows-11-native | llama.cpp | inkling-2-mini-latest | failed |
| llama.cpp-inkling-2-mini-latest-json | raider-windows | windows-11-native | llama.cpp | inkling-2-mini-latest-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | inkling-2-mini-latest | text | 9 | 9 | 0/9 | unavailable | unavailable | unavailable | `cb9673f2f6e4` |
| llama.cpp | inkling-2-mini-latest | transcript | 12 | 12 | 0/12 | unavailable | unavailable | unavailable | `cb9673f2f6e4` |
| llama.cpp | inkling-2-mini-latest | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `cb9673f2f6e4` |
| llama.cpp | inkling-2-mini-latest-json | text | 9 | 9 | 0/9 | unavailable | unavailable | unavailable | `13fd2973beab` |
| llama.cpp | inkling-2-mini-latest-json | transcript | 12 | 12 | 0/12 | unavailable | unavailable | unavailable | `13fd2973beab` |
| llama.cpp | inkling-2-mini-latest-json | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `13fd2973beab` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T151432Z-d1d4ba30-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
