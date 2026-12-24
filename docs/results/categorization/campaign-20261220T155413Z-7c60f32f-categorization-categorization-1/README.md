# categorization results

Status: **incomplete**. Synthetic fixtures: **false**.

Campaign: `categorization-raider-wsl-s7-cat-inkling-2-mini-latest-20261220-105327`. Experiment run: `categorization-categorization-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](categorization-summary.json)

## Content categorization

Accuracy is exact label-set agreement on the first measured request per distinct task. Abstentions, invalid outputs, errors, and missing planned tasks remain in the denominator. Macro-F1 includes every declared taxonomy class; a class with no true or predicted positives scores zero. Timing uses all successful measured repetitions and excludes synthetic fixtures.

[Per-class scores, confusion, coverage, and timing](categorization-summary.json)

| Job | Mode | Tasks | Accuracy | Macro-F1 | Micro-F1 | Accepted | Abstain | Invalid / error / missing |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| categorization-categorization-1-360a0e692b41 | single-label | 8 | 0.25 | 0.2778 | 0.4 | 2 | 0 | 6 / 0 / 0 |
| categorization-categorization-1-3dfbb39b535b | single-label | 8 | 0.625 | 0.6111 | 0.7692 | 5 | 0 | 3 / 0 / 0 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| ollama-inkling-2-mini-latest | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | inkling-2-mini-latest | failed |
| ollama-inkling-2-mini-latest-json | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | inkling-2-mini-latest-json | failed |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama | inkling-2-mini-latest | text | 9 | 9 | 0/9 | unavailable | unavailable | unavailable | `360a0e692b41` |
| ollama | inkling-2-mini-latest | transcript | 12 | 6 | 6/12 | unavailable | 1.335 | 87.24 | `360a0e692b41` |
| ollama | inkling-2-mini-latest | visual-evidence | 3 | 3 | 0/3 | unavailable | unavailable | unavailable | `360a0e692b41` |
| ollama | inkling-2-mini-latest-json | text | 9 | 3 | 6/9 | unavailable | 0.4225 | 45.54 | `3dfbb39b535b` |
| ollama | inkling-2-mini-latest-json | transcript | 12 | 6 | 6/12 | unavailable | 0.5521 | 36.23 | `3dfbb39b535b` |
| ollama | inkling-2-mini-latest-json | visual-evidence | 3 | 0 | 3/3 | unavailable | 0.4723 | 44.47 | `3dfbb39b535b` |

![Request latency](../../../../diagrams/results/categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
