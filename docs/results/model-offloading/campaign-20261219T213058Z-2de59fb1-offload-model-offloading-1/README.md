# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-wsl-inkling2-mini-26b`. Experiment run: `offload-model-offloading-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| inkling2-mini-26b-ik_llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | inkling2-mini-26b | succeeded |
| inkling2-mini-26b-koboldcpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | inkling2-mini-26b | succeeded |
| inkling2-mini-26b-llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | inkling2-mini-26b | succeeded |
| inkling2-mini-26b-lmstudio | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | inkling2-mini-26b | succeeded |
| inkling2-mini-26b-ollama | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | inkling2-mini-26b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | inkling2-mini-26b | coding | 9 | 0 | 9/9 | unavailable | 3.201 | 27.8 | `dbc077b19b91` |
| ik_llama.cpp | inkling2-mini-26b | math | 9 | 0 | 9/9 | unavailable | 2.071 | 26.51 | `dbc077b19b91` |
| ik_llama.cpp | inkling2-mini-26b | reasoning | 9 | 0 | 9/9 | unavailable | 4.757 | 28.97 | `dbc077b19b91` |
| koboldcpp | inkling2-mini-26b | coding | 9 | 0 | 9/9 | unavailable | 10.15 | 6.385 | `59dd589541af` |
| koboldcpp | inkling2-mini-26b | math | 9 | 0 | 9/9 | unavailable | 10.08 | 6.012 | `59dd589541af` |
| koboldcpp | inkling2-mini-26b | reasoning | 9 | 0 | 9/9 | unavailable | 20.38 | 6.145 | `59dd589541af` |
| llama.cpp | inkling2-mini-26b | coding | 9 | 0 | 9/9 | unavailable | 13.23 | 6.402 | `f98bddc03e44` |
| llama.cpp | inkling2-mini-26b | math | 9 | 0 | 9/9 | unavailable | 9.401 | 6.322 | `f98bddc03e44` |
| llama.cpp | inkling2-mini-26b | reasoning | 9 | 0 | 9/9 | unavailable | 19.28 | 6.488 | `f98bddc03e44` |
| lmstudio | inkling2-mini-26b | coding | 9 | 0 | 9/9 | unavailable | 12.79 | 6.95 | `e21a32147575` |
| lmstudio | inkling2-mini-26b | math | 9 | 0 | 9/9 | unavailable | 9.832 | 6.916 | `e21a32147575` |
| lmstudio | inkling2-mini-26b | reasoning | 9 | 0 | 9/9 | unavailable | 22.32 | 6.963 | `e21a32147575` |
| ollama | inkling2-mini-26b | coding | 9 | 0 | 9/9 | unavailable | 13.57 | 6.541 | `cde494e86b4d` |
| ollama | inkling2-mini-26b | math | 9 | 0 | 9/9 | unavailable | 8.986 | 6.551 | `cde494e86b4d` |
| ollama | inkling2-mini-26b | reasoning | 9 | 0 | 9/9 | unavailable | 23.84 | 6.535 | `cde494e86b4d` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
