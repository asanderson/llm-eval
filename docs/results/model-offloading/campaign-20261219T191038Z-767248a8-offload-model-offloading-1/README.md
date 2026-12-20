# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-wsl-glm45-air`. Experiment run: `offload-model-offloading-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| glm45-air-ik_llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | glm45-air | succeeded |
| glm45-air-koboldcpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | glm45-air | succeeded |
| glm45-air-llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | glm45-air | succeeded |
| glm45-air-lmstudio | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | glm45-air | succeeded |
| glm45-air-ollama | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | glm45-air | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | glm45-air | coding | 9 | 0 | 3/9 | unavailable | 14.92 | 13.62 | `578397653deb` |
| ik_llama.cpp | glm45-air | math | 9 | 0 | 3/9 | unavailable | 37.63 | 13.54 | `578397653deb` |
| ik_llama.cpp | glm45-air | reasoning | 9 | 0 | 3/9 | unavailable | 47.47 | 13.51 | `578397653deb` |
| koboldcpp | glm45-air | coding | 9 | 0 | 3/9 | unavailable | 10.92 | 13.41 | `6ad75b2de411` |
| koboldcpp | glm45-air | math | 9 | 0 | 3/9 | unavailable | 42.94 | 13.06 | `6ad75b2de411` |
| koboldcpp | glm45-air | reasoning | 9 | 0 | 3/9 | unavailable | 52.73 | 12.95 | `6ad75b2de411` |
| llama.cpp | glm45-air | coding | 9 | 0 | 3/9 | unavailable | 14.05 | 14.17 | `8261298f48d0` |
| llama.cpp | glm45-air | math | 9 | 0 | 0/9 | unavailable | 44.75 | 13.39 | `8261298f48d0` |
| llama.cpp | glm45-air | reasoning | 9 | 0 | 3/9 | unavailable | 41.94 | 13.41 | `8261298f48d0` |
| lmstudio | glm45-air | coding | 9 | 0 | 3/9 | unavailable | 16.83 | 11.82 | `167c79ebd965` |
| lmstudio | glm45-air | math | 9 | 0 | 0/9 | unavailable | 51.69 | 11.56 | `167c79ebd965` |
| lmstudio | glm45-air | reasoning | 9 | 0 | 3/9 | unavailable | 56.81 | 11.41 | `167c79ebd965` |
| ollama | glm45-air | coding | 9 | 0 | 3/9 | unavailable | 14.1 | 14.06 | `601de0b2fb1f` |
| ollama | glm45-air | math | 9 | 0 | 0/9 | unavailable | 47.2 | 13.31 | `601de0b2fb1f` |
| ollama | glm45-air | reasoning | 9 | 0 | 3/9 | unavailable | 41.41 | 13.38 | `601de0b2fb1f` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
