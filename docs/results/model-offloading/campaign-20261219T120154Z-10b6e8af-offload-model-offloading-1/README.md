# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-wsl-medgemma2-26b-moe`. Experiment run: `offload-model-offloading-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| medgemma2-26b-moe-ik_llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | medgemma2-26b-moe | succeeded |
| medgemma2-26b-moe-koboldcpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | medgemma2-26b-moe | succeeded |
| medgemma2-26b-moe-llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | medgemma2-26b-moe | succeeded |
| medgemma2-26b-moe-lmstudio | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | medgemma2-26b-moe | succeeded |
| medgemma2-26b-moe-ollama | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | medgemma2-26b-moe | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | medgemma2-26b-moe | coding | 9 | 0 | 9/9 | unavailable | 5.578 | 33.48 | `8655edd37c33` |
| ik_llama.cpp | medgemma2-26b-moe | math | 9 | 0 | 9/9 | unavailable | 6.286 | 33.47 | `8655edd37c33` |
| ik_llama.cpp | medgemma2-26b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 5.471 | 33.11 | `8655edd37c33` |
| koboldcpp | medgemma2-26b-moe | coding | 9 | 0 | 9/9 | unavailable | 0.5242 | 5.716 | `2cc465f1a5bb` |
| koboldcpp | medgemma2-26b-moe | math | 9 | 0 | 9/9 | unavailable | 0.5247 | 3.813 | `2cc465f1a5bb` |
| koboldcpp | medgemma2-26b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 0.5249 | 3.817 | `2cc465f1a5bb` |
| llama.cpp | medgemma2-26b-moe | coding | 9 | 0 | 9/9 | unavailable | 4.537 | 39.9 | `6dcf884dc14c` |
| llama.cpp | medgemma2-26b-moe | math | 9 | 0 | 9/9 | unavailable | 5.116 | 40.05 | `6dcf884dc14c` |
| llama.cpp | medgemma2-26b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 4.575 | 39.34 | `6dcf884dc14c` |
| lmstudio | medgemma2-26b-moe | coding | 9 | 0 | 9/9 | unavailable | 5.142 | 35.2 | `ae721d4b975b` |
| lmstudio | medgemma2-26b-moe | math | 9 | 0 | 9/9 | unavailable | 5.826 | 34.96 | `ae721d4b975b` |
| lmstudio | medgemma2-26b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 5.1 | 35.33 | `ae721d4b975b` |
| ollama | medgemma2-26b-moe | coding | 9 | 0 | 9/9 | unavailable | 5.16 | 36.24 | `cbf9a17eff12` |
| ollama | medgemma2-26b-moe | math | 9 | 0 | 9/9 | unavailable | 5.444 | 37.07 | `cbf9a17eff12` |
| ollama | medgemma2-26b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 4.994 | 36.37 | `cbf9a17eff12` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
