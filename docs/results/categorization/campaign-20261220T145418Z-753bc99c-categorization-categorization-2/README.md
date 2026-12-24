# categorization results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-s7-cat-nemotron-3-nano-30b-20261220-095255`. Experiment run: `categorization-categorization-2`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-2-89fb89f1c80b | multi-label | 6 | 0.6667 | 0.7778 | 0.9 | 5 | 1 | 0 / 0 / 0 |
| categorization-categorization-2-f20b721547f1 | multi-label | 6 | 0.6667 | 0.7778 | 0.9 | 5 | 1 | 0 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-nemotron-3-nano-30b | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | nemotron-3-nano-30b | succeeded |
| ollama-nemotron-3-nano-30b-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | nemotron-3-nano-30b-json | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | nemotron-3-nano-30b | text | 6 | 0 | 3/6 | unavailable | 1.207 | 16.25 | `f20b721547f1` |
| ollama | nemotron-3-nano-30b | transcript | 9 | 0 | 9/9 | unavailable | 1.357 | 16.44 | `f20b721547f1` |
| ollama | nemotron-3-nano-30b | visual-evidence | 3 | 0 | 0/3 | unavailable | 1.21 | 14.88 | `f20b721547f1` |
| ollama | nemotron-3-nano-30b-json | text | 6 | 0 | 3/6 | unavailable | 1.055 | 15.54 | `89fb89f1c80b` |
| ollama | nemotron-3-nano-30b-json | transcript | 9 | 0 | 9/9 | unavailable | 1.372 | 16.03 | `89fb89f1c80b` |
| ollama | nemotron-3-nano-30b-json | visual-evidence | 3 | 0 | 0/3 | unavailable | 1.242 | 14.49 | `89fb89f1c80b` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-2/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
