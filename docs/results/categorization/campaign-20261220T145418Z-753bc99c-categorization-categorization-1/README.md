# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-s7-cat-nemotron-3-nano-30b-20261220-095255`. Experiment run: `categorization-categorization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-89fb89f1c80b | single-label | 8 | 0.875 | 0.8333 | 0.9333 | 7 | 1 | 0 / 0 / 0 |
| categorization-categorization-1-f20b721547f1 | single-label | 8 | 0.875 | 0.8333 | 0.9333 | 7 | 1 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-nemotron-3-nano-30b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | nemotron-3-nano-30b | succeeded |
| ollama-nemotron-3-nano-30b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | nemotron-3-nano-30b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | nemotron-3-nano-30b | text | 9 | 0 | 6/9 | unavailable | 1.178 | 15.28 | `f20b721547f1` |
| ollama | nemotron-3-nano-30b | transcript | 12 | 0 | 12/12 | unavailable | 1.147 | 16.58 | `f20b721547f1` |
| ollama | nemotron-3-nano-30b | visual-evidence | 3 | 0 | 3/3 | unavailable | 1.201 | 15.82 | `f20b721547f1` |
| ollama | nemotron-3-nano-30b-json | text | 9 | 0 | 6/9 | unavailable | 1.142 | 15.59 | `89fb89f1c80b` |
| ollama | nemotron-3-nano-30b-json | transcript | 12 | 0 | 12/12 | unavailable | 1.249 | 15.21 | `89fb89f1c80b` |
| ollama | nemotron-3-nano-30b-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 1.233 | 15.41 | `89fb89f1c80b` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
