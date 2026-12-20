# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-wsl-muse-glimmer-30b`. Experiment run: `offload-model-offloading-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| muse-glimmer-30b-ik_llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | muse-glimmer-30b | succeeded |
| muse-glimmer-30b-koboldcpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | muse-glimmer-30b | succeeded |
| muse-glimmer-30b-llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | muse-glimmer-30b | succeeded |
| muse-glimmer-30b-lmstudio | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | muse-glimmer-30b | succeeded |
| muse-glimmer-30b-ollama | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | muse-glimmer-30b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | muse-glimmer-30b | coding | 9 | 0 | 0/9 | unavailable | 32.52 | 3.942 | `f502941d4375` |
| ik_llama.cpp | muse-glimmer-30b | math | 9 | 0 | 0/9 | unavailable | 23.61 | 3.936 | `f502941d4375` |
| ik_llama.cpp | muse-glimmer-30b | reasoning | 9 | 0 | 0/9 | unavailable | 51.95 | 3.951 | `f502941d4375` |
| koboldcpp | muse-glimmer-30b | coding | 9 | 0 | 9/9 | unavailable | 0.6872 | 2.915 | `f687759b066c` |
| koboldcpp | muse-glimmer-30b | math | 9 | 0 | 6/9 | unavailable | 0.707 | 2.918 | `f687759b066c` |
| koboldcpp | muse-glimmer-30b | reasoning | 9 | 0 | 3/9 | unavailable | 0.7095 | 2.92 | `f687759b066c` |
| llama.cpp | muse-glimmer-30b | coding | 9 | 0 | 9/9 | unavailable | 31.86 | 4.017 | `539613220276` |
| llama.cpp | muse-glimmer-30b | math | 9 | 0 | 9/9 | unavailable | 23.24 | 4.005 | `539613220276` |
| llama.cpp | muse-glimmer-30b | reasoning | 9 | 0 | 6/9 | unavailable | 47.57 | 4.036 | `539613220276` |
| lmstudio | muse-glimmer-30b | coding | 9 | 0 | 9/9 | unavailable | 37.11 | 3.451 | `b769d12a45ae` |
| lmstudio | muse-glimmer-30b | math | 9 | 0 | 9/9 | unavailable | 27.17 | 3.422 | `b769d12a45ae` |
| lmstudio | muse-glimmer-30b | reasoning | 9 | 0 | 6/9 | unavailable | 58.37 | 3.447 | `b769d12a45ae` |
| ollama | muse-glimmer-30b | coding | 9 | 0 | 9/9 | unavailable | 31.5 | 4.069 | `f143e118e967` |
| ollama | muse-glimmer-30b | math | 9 | 0 | 9/9 | unavailable | 22.63 | 4.109 | `f143e118e967` |
| ollama | muse-glimmer-30b | reasoning | 9 | 0 | 6/9 | unavailable | 46.96 | 4.085 | `f143e118e967` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
