# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-wsl-kimi-dev-72b`. Experiment run: `offload-model-offloading-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| kimi-dev-72b-ik_llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | kimi-dev-72b | succeeded |
| kimi-dev-72b-koboldcpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | kimi-dev-72b | succeeded |
| kimi-dev-72b-llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | kimi-dev-72b | succeeded |
| kimi-dev-72b-lmstudio | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | kimi-dev-72b | succeeded |
| kimi-dev-72b-ollama | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | kimi-dev-72b | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | kimi-dev-72b | coding | 9 | 0 | 0/9 | unavailable | 188.8 | 2.224 | `e019c1cd88de` |
| ik_llama.cpp | kimi-dev-72b | math | 9 | 0 | 0/9 | unavailable | 100.4 | 2.19 | `e019c1cd88de` |
| ik_llama.cpp | kimi-dev-72b | reasoning | 9 | 0 | 0/9 | unavailable | 93.18 | 2.2 | `e019c1cd88de` |
| koboldcpp | kimi-dev-72b | coding | 9 | 0 | 0/9 | unavailable | 159.4 | 2.234 | `2357915b8f64` |
| koboldcpp | kimi-dev-72b | math | 9 | 0 | 0/9 | unavailable | 126.3 | 2.19 | `2357915b8f64` |
| koboldcpp | kimi-dev-72b | reasoning | 9 | 0 | 0/9 | unavailable | 123.1 | 2.243 | `2357915b8f64` |
| llama.cpp | kimi-dev-72b | coding | 9 | 0 | 0/9 | unavailable | 125.7 | 2.22 | `45fd18c75ef1` |
| llama.cpp | kimi-dev-72b | math | 9 | 0 | 0/9 | unavailable | 97.3 | 2.252 | `45fd18c75ef1` |
| llama.cpp | kimi-dev-72b | reasoning | 9 | 0 | 0/9 | unavailable | 110.9 | 2.272 | `45fd18c75ef1` |
| lmstudio | kimi-dev-72b | coding | 9 | 0 | 0/9 | unavailable | 146.8 | 1.9 | `e5b59b4414ba` |
| lmstudio | kimi-dev-72b | math | 9 | 0 | 0/9 | unavailable | 115.4 | 1.904 | `e5b59b4414ba` |
| lmstudio | kimi-dev-72b | reasoning | 9 | 0 | 0/9 | unavailable | 99.74 | 1.905 | `e5b59b4414ba` |
| ollama | kimi-dev-72b | coding | 9 | 0 | 0/9 | unavailable | 123.9 | 2.251 | `83cefbf471c1` |
| ollama | kimi-dev-72b | math | 9 | 0 | 0/9 | unavailable | 97.8 | 2.219 | `83cefbf471c1` |
| ollama | kimi-dev-72b | reasoning | 9 | 0 | 0/9 | unavailable | 109 | 2.307 | `83cefbf471c1` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
