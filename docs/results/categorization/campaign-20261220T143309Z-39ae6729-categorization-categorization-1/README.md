# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-ik_llama.cpp-nemotron-3-nano-30b-20261220t143149z`. Experiment run: `categorization-categorization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-1fa81532ea26 | single-label | 8 | 0.875 | 0.8333 | 0.9333 | 7 | 1 | 0 / 0 / 0 |
| categorization-categorization-1-fdaff086acd3 | single-label | 8 | 0.875 | 0.8333 | 0.9333 | 7 | 1 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ik_llama.cpp-nemotron-3-nano-30b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | nemotron-3-nano-30b | succeeded |
| ik_llama.cpp-nemotron-3-nano-30b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | nemotron-3-nano-30b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | nemotron-3-nano-30b | text | 9 | 0 | 6/9 | unavailable | 2.603 | 6.915 | `fdaff086acd3` |
| ik_llama.cpp | nemotron-3-nano-30b | transcript | 12 | 0 | 12/12 | unavailable | 2.722 | 6.98 | `fdaff086acd3` |
| ik_llama.cpp | nemotron-3-nano-30b | visual-evidence | 3 | 0 | 3/3 | unavailable | 2.703 | 7.03 | `fdaff086acd3` |
| ik_llama.cpp | nemotron-3-nano-30b-json | text | 9 | 0 | 6/9 | unavailable | 2.579 | 6.895 | `1fa81532ea26` |
| ik_llama.cpp | nemotron-3-nano-30b-json | transcript | 12 | 0 | 12/12 | unavailable | 2.779 | 6.837 | `1fa81532ea26` |
| ik_llama.cpp | nemotron-3-nano-30b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 2.695 | 7.05 | `1fa81532ea26` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
