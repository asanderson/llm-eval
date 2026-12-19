# hardware-fit results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `fit8k-wsl-gpt-oss-20b`. Experiment run: `fit-hardware-fit-1`. Measured code: `ecb2e87fbf014a39a1d39b2865b8f730b1d81d0b`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](hardware-fit-summary.json)

## Hardware fit evidence

| Job | Classification | Failure stage and reason | Configured window | Observed prompt tokens | Counted / measured | Peak headroom (MiB) | Rise basis (MiB) | Host model buffer (MiB, share of weights) |
|---|---|---|---:|---:|---:|---:|---|---:|
| fit-hardware-fit-1-979123e9e3ee | backend confirmed | — | 8192 | 79–103 | 27 / 27 | 10411.0 | weights minus host buffer 10961.8 | 586.8 (5 %) |
| fit-hardware-fit-1-8d3998010a01 | backend confirmed | — | 8192 | 33–57 | 27 / 27 | 9943.0 | weights minus host buffer 10961.8 | 586.8 (5 %) |
| fit-hardware-fit-1-eb8662ffe977 | backend confirmed | — | 8192 | 79–103 | 27 / 27 | 10467.0 | weights minus host buffer 10961.8 | 586.8 (5 %) |
| fit-hardware-fit-1-d3f8621ba6bc | backend confirmed | — | 8192 | 79–103 | 27 / 27 | 9985.0 | weights minus host buffer 10961.8 | 586.8 (5 %) |
| fit-hardware-fit-1-2fcee12b45e1 | telemetry consistent | — | 8192 | 79–103 | 27 / 27 | 10275.0 | weights 11548.6 | — |

The rise check compares the rise of GPU memory with the weights, or with the weights minus the host model buffer when every layer was on the GPU and that buffer holds no more than the input tables of the artifact (the token and per-layer embeddings, which llama.cpp keeps in host memory). A rise basis of — means that the job drew no measured verdict (a projection, a fixture run, a refusal before the launch or a run whose requests did not all complete), or that its record predates the rule.

### Frozen VRAM predictions by runtime

| Runtime | Matched / attempts | False fits / assessed predicted fits | Headroom error pairs | Mean error (MiB) | Mean absolute error (MiB) |
|---|---:|---:|---:|---:|---:|
| ik_llama.cpp 40d4ad0bf0febae50bf9893b9ea82cbe8799402d | 0 / 1 | 0 / 0 | 0 | — | — |
| koboldcpp 1.126.2 | 0 / 1 | 0 / 0 | 0 | — | — |
| llama.cpp 1579b02545274244eb159d204218d8dfab37baf0 | 0 / 1 | 0 / 0 | 0 | — | — |
| lmstudio 0.4.30+2 | 0 / 1 | 0 / 0 | 0 | — | — |
| ollama 0.40.21 | 0 / 1 | 0 / 0 | 0 | — | — |

Headroom error equals observed minus predicted after-reserve headroom. False fits require a measured capacity or placement failure. Only backend-confirmed passes and attributable failures enter the assessed denominator. A run whose host model buffer holds 10 % or more of the weights is left out of the headroom pairs, because the projection counts every weight in VRAM.

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| gpt-oss-20b-mxfp4-ik_llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ik_llama.cpp | gpt-oss-20b-mxfp4 | succeeded |
| gpt-oss-20b-mxfp4-koboldcpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | koboldcpp | gpt-oss-20b-mxfp4 | succeeded |
| gpt-oss-20b-mxfp4-llama.cpp | raider-wsl | windows-11-wsl2-ubuntu-26.04 | llama.cpp | gpt-oss-20b-mxfp4 | succeeded |
| gpt-oss-20b-mxfp4-lmstudio | raider-wsl | windows-11-wsl2-ubuntu-26.04 | lmstudio | gpt-oss-20b-mxfp4 | succeeded |
| gpt-oss-20b-mxfp4-ollama | raider-wsl | windows-11-wsl2-ubuntu-26.04 | ollama | gpt-oss-20b-mxfp4 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | gpt-oss-20b-mxfp4 | coding | 9 | 0 | 9/9 | unavailable | 0.5706 | 199 | `d3f8621ba6bc` |
| ik_llama.cpp | gpt-oss-20b-mxfp4 | math | 9 | 0 | 9/9 | unavailable | 0.2816 | 198.9 | `d3f8621ba6bc` |
| ik_llama.cpp | gpt-oss-20b-mxfp4 | reasoning | 9 | 0 | 3/9 | unavailable | 0.7711 | 200.7 | `d3f8621ba6bc` |
| koboldcpp | gpt-oss-20b-mxfp4 | coding | 9 | 0 | 6/9 | unavailable | 0.5249 | 3.816 | `8d3998010a01` |
| koboldcpp | gpt-oss-20b-mxfp4 | math | 9 | 0 | 6/9 | unavailable | 0.5242 | 3.816 | `8d3998010a01` |
| koboldcpp | gpt-oss-20b-mxfp4 | reasoning | 9 | 0 | 3/9 | unavailable | 0.5243 | 5.722 | `8d3998010a01` |
| llama.cpp | gpt-oss-20b-mxfp4 | coding | 9 | 0 | 9/9 | unavailable | 0.5774 | 187.1 | `eb8662ffe977` |
| llama.cpp | gpt-oss-20b-mxfp4 | math | 9 | 0 | 9/9 | unavailable | 0.3075 | 182.4 | `eb8662ffe977` |
| llama.cpp | gpt-oss-20b-mxfp4 | reasoning | 9 | 0 | 6/9 | unavailable | 0.6449 | 189.6 | `eb8662ffe977` |
| lmstudio | gpt-oss-20b-mxfp4 | coding | 9 | 0 | 9/9 | unavailable | 0.6428 | 175.8 | `2fcee12b45e1` |
| lmstudio | gpt-oss-20b-mxfp4 | math | 9 | 0 | 9/9 | unavailable | 0.2927 | 167.4 | `2fcee12b45e1` |
| lmstudio | gpt-oss-20b-mxfp4 | reasoning | 9 | 0 | 6/9 | unavailable | 0.7994 | 177.6 | `2fcee12b45e1` |
| ollama | gpt-oss-20b-mxfp4 | coding | 9 | 0 | 9/9 | unavailable | 0.6126 | 186.1 | `979123e9e3ee` |
| ollama | gpt-oss-20b-mxfp4 | math | 9 | 0 | 9/9 | unavailable | 0.2748 | 178.1 | `979123e9e3ee` |
| ollama | gpt-oss-20b-mxfp4 | reasoning | 9 | 0 | 3/9 | unavailable | 0.6484 | 187.2 | `979123e9e3ee` |

![Request latency](../../../../diagrams/results/hardware-fit/campaign-20261219T001100Z-d841e710-fit-hardware-fit-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
