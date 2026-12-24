# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-llama.cpp-dr-tulu2-4b-20261220t162553z`. Experiment run: `categorization-categorization-1`. Measured code: `cd968b198643351eeb631baa357853f978e3c315`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-30a4670c1e93 | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |
| categorization-categorization-1-71e7650bb110 | single-label | 8 | 1 | 1 | 1 | 8 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-dr-tulu2-4b | raider-windows | windows-11-native | llama.cpp | dr-tulu2-4b | succeeded |
| llama.cpp-dr-tulu2-4b-json | raider-windows | windows-11-native | llama.cpp | dr-tulu2-4b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | dr-tulu2-4b | text | 9 | 0 | 9/9 | unavailable | 0.2687 | 68.2 | `30a4670c1e93` |
| llama.cpp | dr-tulu2-4b | transcript | 12 | 0 | 12/12 | unavailable | 0.2673 | 56.17 | `30a4670c1e93` |
| llama.cpp | dr-tulu2-4b | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.2329 | 64.41 | `30a4670c1e93` |
| llama.cpp | dr-tulu2-4b-json | text | 9 | 0 | 9/9 | unavailable | 0.2315 | 63.98 | `71e7650bb110` |
| llama.cpp | dr-tulu2-4b-json | transcript | 12 | 0 | 12/12 | unavailable | 0.2866 | 50.4 | `71e7650bb110` |
| llama.cpp | dr-tulu2-4b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.2119 | 70.77 | `71e7650bb110` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T162604Z-e7e0ca95-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
