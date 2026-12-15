# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-windows-ik_llama.cpp-gemma4-31b-20261215t154157z`. Experiment run: `categorization-categorization-2`. Measured code: `cdd61c91dfe7829712558c2c9a192a188a224a91`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-b4126ffed20e | multi-label | 6 | 0.8333 | 0.9111 | 0.9 | 5 | 0 | 1 / 0 / 0 |
| categorization-categorization-2-c3e3a5702803 | multi-label | 6 | 1 | 1 | 1 | 6 | 0 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-gemma4-31b | raider-windows | windows-11-native | ik_llama.cpp | gemma4-31b | failed |
| ik_llama.cpp-gemma4-31b-json | raider-windows | windows-11-native | ik_llama.cpp | gemma4-31b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | gemma4-31b | text | 6 | 0 | 6/6 | unavailable | 2.165 | 6.679 | `b4126ffed20e` |
| ik_llama.cpp | gemma4-31b | transcript | 9 | 0 | 9/9 | unavailable | 2.769 | 6.502 | `b4126ffed20e` |
| ik_llama.cpp | gemma4-31b | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `b4126ffed20e` |
| ik_llama.cpp | gemma4-31b-json | text | 6 | 0 | 6/6 | unavailable | 2.753 | 7.084 | `c3e3a5702803` |
| ik_llama.cpp | gemma4-31b-json | transcript | 9 | 0 | 9/9 | unavailable | 3.33 | 6.697 | `c3e3a5702803` |
| ik_llama.cpp | gemma4-31b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 5.154 | 7.178 | `c3e3a5702803` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261215T154236Z-54888968-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
