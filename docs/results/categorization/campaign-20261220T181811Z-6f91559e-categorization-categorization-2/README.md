# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-ik_llama.cpp-kimi-vl-a3b-thinking-2506-20261220t181729z`. Experiment run: `categorization-categorization-2`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-93f0b0688dfc | multi-label | 6 | 0.6667 | 0.7778 | 0.8421 | 5 | 0 | 1 / 0 / 0 |
| categorization-categorization-2-9b2d77869f72 | multi-label | 6 | 0 | 0 | 0 | 0 | 0 | 6 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-kimi-vl-a3b-thinking-2506 | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | kimi-vl-a3b-thinking-2506 | failed |
| ik_llama.cpp-kimi-vl-a3b-thinking-2506-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | kimi-vl-a3b-thinking-2506-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | kimi-vl-a3b-thinking-2506 | text | 6 | 6 | 0/6 | unavailable | unavailable | unavailable | `9b2d77869f72` |
| ik_llama.cpp | kimi-vl-a3b-thinking-2506 | transcript | 9 | 9 | 0/9 | unavailable | unavailable | unavailable | `9b2d77869f72` |
| ik_llama.cpp | kimi-vl-a3b-thinking-2506 | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `9b2d77869f72` |
| ik_llama.cpp | kimi-vl-a3b-thinking-2506-json | text | 6 | 0 | 6/6 | unavailable | 0.1254 | 158.6 | `93f0b0688dfc` |
| ik_llama.cpp | kimi-vl-a3b-thinking-2506-json | transcript | 9 | 3 | 6/9 | unavailable | 0.1583 | 155.8 | `93f0b0688dfc` |
| ik_llama.cpp | kimi-vl-a3b-thinking-2506-json | visual-evidence | 3 | 0 | 0/3 | unavailable | 0.1624 | 141.6 | `93f0b0688dfc` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
