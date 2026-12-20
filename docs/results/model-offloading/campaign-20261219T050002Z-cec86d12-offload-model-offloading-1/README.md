# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-wsl-laguna-xs21`. Experiment run: `offload-model-offloading-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| laguna-xs21-ik_llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | laguna-xs21 | succeeded |
| laguna-xs21-koboldcpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | laguna-xs21 | succeeded |
| laguna-xs21-llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | laguna-xs21 | succeeded |
| laguna-xs21-lmstudio | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | laguna-xs21 | succeeded |
| laguna-xs21-ollama | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | laguna-xs21 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | laguna-xs21 | coding | 9 | 0 | 9/9 | unavailable | 12.36 | 31 | `e37788266bcf` |
| ik_llama.cpp | laguna-xs21 | math | 9 | 0 | 0/9 | unavailable | 32.44 | 30.06 | `e37788266bcf` |
| ik_llama.cpp | laguna-xs21 | reasoning | 9 | 0 | 3/9 | unavailable | 14.74 | 31.01 | `e37788266bcf` |
| koboldcpp | laguna-xs21 | coding | 9 | 0 | 3/9 | unavailable | 0.5362 | 11.33 | `29fef6a4c03e` |
| koboldcpp | laguna-xs21 | math | 9 | 0 | 0/9 | unavailable | 5.721 | 23.6 | `29fef6a4c03e` |
| koboldcpp | laguna-xs21 | reasoning | 9 | 0 | 0/9 | unavailable | 1.612 | 21.71 | `29fef6a4c03e` |
| llama.cpp | laguna-xs21 | coding | 9 | 0 | 9/9 | unavailable | 10.88 | 29.05 | `1decced4e821` |
| llama.cpp | laguna-xs21 | math | 9 | 0 | 3/9 | unavailable | 26.36 | 28.11 | `1decced4e821` |
| llama.cpp | laguna-xs21 | reasoning | 9 | 0 | 3/9 | unavailable | 13.14 | 29.22 | `1decced4e821` |
| lmstudio | laguna-xs21 | coding | 9 | 0 | 9/9 | unavailable | 12.96 | 27.77 | `763cbda33c3c` |
| lmstudio | laguna-xs21 | math | 9 | 0 | 3/9 | unavailable | 32.08 | 27.05 | `763cbda33c3c` |
| lmstudio | laguna-xs21 | reasoning | 9 | 0 | 3/9 | unavailable | 14.32 | 27.79 | `763cbda33c3c` |
| ollama | laguna-xs21 | coding | 9 | 0 | 9/9 | unavailable | 11.43 | 28.35 | `e08cf58f281b` |
| ollama | laguna-xs21 | math | 9 | 0 | 6/9 | unavailable | 23.19 | 27.82 | `e08cf58f281b` |
| ollama | laguna-xs21 | reasoning | 9 | 0 | 3/9 | unavailable | 21.69 | 27.55 | `e08cf58f281b` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
