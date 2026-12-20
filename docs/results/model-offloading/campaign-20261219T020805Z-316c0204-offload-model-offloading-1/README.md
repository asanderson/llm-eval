# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-wsl-llama33-70b`. Experiment run: `offload-model-offloading-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| llama33-70b-ik_llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | llama33-70b | succeeded |
| llama33-70b-koboldcpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | llama33-70b | succeeded |
| llama33-70b-llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | llama33-70b | succeeded |
| llama33-70b-lmstudio | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | llama33-70b | succeeded |
| llama33-70b-ollama | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | llama33-70b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | llama33-70b | coding | 9 | 0 | 6/9 | unavailable | 2.643 | 2.28 | `4673553fb81c` |
| ik_llama.cpp | llama33-70b | math | 9 | 0 | 6/9 | unavailable | 0.8862 | 2.276 | `4673553fb81c` |
| ik_llama.cpp | llama33-70b | reasoning | 9 | 0 | 3/9 | unavailable | 1.315 | 2.289 | `4673553fb81c` |
| koboldcpp | llama33-70b | coding | 9 | 0 | 6/9 | unavailable | 2.505 | 2.396 | `10b30d53fd20` |
| koboldcpp | llama33-70b | math | 9 | 0 | 6/9 | unavailable | 0.9547 | 2.099 | `10b30d53fd20` |
| koboldcpp | llama33-70b | reasoning | 9 | 0 | 3/9 | unavailable | 1.36 | 2.205 | `10b30d53fd20` |
| llama.cpp | llama33-70b | coding | 9 | 0 | 6/9 | unavailable | 2.276 | 2.617 | `dadfd722f535` |
| llama.cpp | llama33-70b | math | 9 | 0 | 6/9 | unavailable | 0.7663 | 2.623 | `dadfd722f535` |
| llama.cpp | llama33-70b | reasoning | 9 | 0 | 3/9 | unavailable | 1.146 | 2.619 | `dadfd722f535` |
| lmstudio | llama33-70b | coding | 9 | 0 | 6/9 | unavailable | 2.683 | 2.236 | `c705435db276` |
| lmstudio | llama33-70b | math | 9 | 0 | 6/9 | unavailable | 0.8978 | 2.234 | `c705435db276` |
| lmstudio | llama33-70b | reasoning | 9 | 0 | 3/9 | unavailable | 1.343 | 2.234 | `c705435db276` |
| ollama | llama33-70b | coding | 9 | 0 | 6/9 | unavailable | 2.311 | 2.601 | `bd49a015ccb1` |
| ollama | llama33-70b | math | 9 | 0 | 6/9 | unavailable | 0.771 | 2.609 | `bd49a015ccb1` |
| ollama | llama33-70b | reasoning | 9 | 0 | 3/9 | unavailable | 1.191 | 2.592 | `bd49a015ccb1` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
