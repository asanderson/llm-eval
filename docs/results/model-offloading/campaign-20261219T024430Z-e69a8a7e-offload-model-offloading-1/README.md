# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `matched-offload-wsl`. Experiment run: `offload-model-offloading-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](model-offloading-summary.json)

## Matched offloading performance

Medians exclude warmups and errors. Long-input and sustained-output rows use only samples meeting the token target. A dash indicates an unavailable observation.

| Job | Workload | In group / planned | Prompt tokens | Output tokens | First visible s | Client wall s | Prefill tok/s | Decode tok/s |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| offload-model-offloading-1-4b41db8d179c | short-input | 3/3 | 59 | 3 | 2.81 | 3.57 | 21 | 3.96 |
| offload-model-offloading-1-4b41db8d179c | long-input-4k | 3/3 | 4.37e+03 | 13 | 30.1 | 35.7 | 145 | 2.35 |
| offload-model-offloading-1-4b41db8d179c | long-input-8k | 3/3 | 8.69e+03 | 13 | 58.8 | 65.4 | 148 | 1.97 |
| offload-model-offloading-1-4b41db8d179c | sustained-output | 3/3 | 97 | 811 | 2.99 | 323 | 33.4 | 2.53 |
| offload-model-offloading-1-eda4b2ceebb6 | short-input | 3/3 | 59 | 3 | 2.32 | 2.97 | 25.5 | 4.58 |
| offload-model-offloading-1-eda4b2ceebb6 | long-input-4k | 3/3 | 4.37e+03 | 13 | 25.5 | 30.3 | 171 | 2.74 |
| offload-model-offloading-1-eda4b2ceebb6 | long-input-8k | 3/3 | 8.69e+03 | 13 | 49.8 | 55.4 | 174 | 2.33 |
| offload-model-offloading-1-eda4b2ceebb6 | sustained-output | 3/3 | 97 | 822 | 2.38 | 274 | 41.1 | 3.02 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama33-70b-q4km | raider-wsl-20-layers | windows-11-wsl2-ubuntu-26.04 | llama.cpp | llama33-70b | succeeded |
| llama33-70b-q4km | raider-wsl-32-layers | windows-11-wsl2-ubuntu-26.04 | llama.cpp | llama33-70b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| llama.cpp | llama33-70b | long-input-4k | 3 | 0 | unavailable | unavailable | 35.65 | 0.3646 | `4b41db8d179c` |
| llama.cpp | llama33-70b | long-input-4k | 3 | 0 | unavailable | unavailable | 30.3 | 0.4291 | `eda4b2ceebb6` |
| llama.cpp | llama33-70b | long-input-8k | 3 | 0 | unavailable | unavailable | 65.37 | 0.1989 | `4b41db8d179c` |
| llama.cpp | llama33-70b | long-input-8k | 3 | 0 | unavailable | unavailable | 55.4 | 0.2347 | `eda4b2ceebb6` |
| llama.cpp | llama33-70b | short-input | 3 | 0 | unavailable | unavailable | 3.571 | 0.8401 | `4b41db8d179c` |
| llama.cpp | llama33-70b | short-input | 3 | 0 | unavailable | unavailable | 2.97 | 1.01 | `eda4b2ceebb6` |
| llama.cpp | llama33-70b | sustained-output | 3 | 0 | unavailable | unavailable | 323 | 2.511 | `4b41db8d179c` |
| llama.cpp | llama33-70b | sustained-output | 3 | 0 | unavailable | unavailable | 274.1 | 2.998 | `eda4b2ceebb6` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261219T024430Z-e69a8a7e-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
