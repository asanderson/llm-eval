# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-llama.cpp-kimi-vl-a3b-thinking-2506-20261220t181240z`. Experiment run: `categorization-categorization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-a0e82d17d6b2 | single-label | 8 | 0.875 | 0.8889 | 0.875 | 8 | 0 | 0 / 0 / 0 |
| categorization-categorization-1-a2f5dd6be057 | single-label | 8 | 0 | 0 | 0 | 0 | 0 | 8 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama.cpp-kimi-vl-a3b-thinking-2506 | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | kimi-vl-a3b-thinking-2506 | failed |
| llama.cpp-kimi-vl-a3b-thinking-2506-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | kimi-vl-a3b-thinking-2506-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | kimi-vl-a3b-thinking-2506 | text | 9 | 9 | 0/9 | unavailable | unavailable | unavailable | `a2f5dd6be057` |
| llama.cpp | kimi-vl-a3b-thinking-2506 | transcript | 12 | 12 | 0/12 | unavailable | unavailable | unavailable | `a2f5dd6be057` |
| llama.cpp | kimi-vl-a3b-thinking-2506 | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `a2f5dd6be057` |
| llama.cpp | kimi-vl-a3b-thinking-2506-json | text | 9 | 0 | 6/9 | unavailable | 0.1486 | 154.8 | `a0e82d17d6b2` |
| llama.cpp | kimi-vl-a3b-thinking-2506-json | transcript | 12 | 0 | 12/12 | unavailable | 0.1316 | 162.3 | `a0e82d17d6b2` |
| llama.cpp | kimi-vl-a3b-thinking-2506-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.1107 | 171.6 | `a0e82d17d6b2` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
