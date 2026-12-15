# hardware-fit results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `fit8k-gpt-oss-20b`. Experiment run: `fit-hardware-fit-1`. Measured code: `36661c964703c7703b4d245b1551bd9a35ce5797`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](hardware-fit-summary.json)

## Hardware fit evidence

| Job | Classification | Failure stage and reason | Configured window | Observed prompt tokens | Counted / measured | Peak headroom (MiB) | Rise basis (MiB) | Host model buffer (MiB, share of weights) |
|---|---|---|---:|---:|---:|---:|---|---:|
| fit-hardware-fit-1-6606b76c7d4d | backend confirmed | — | 8192 | 79–103 | 27 / 27 | 9555.0 | weights minus host buffer 10961.8 | 586.8 (5 %) |
| fit-hardware-fit-1-8587148155bf | backend confirmed | — | 8192 | 33–57 | 27 / 27 | 9087.0 | weights minus host buffer 10961.8 | 586.8 (5 %) |
| fit-hardware-fit-1-99ca1901d6f9 | backend confirmed | — | 8192 | 79–103 | 27 / 27 | 9611.0 | weights minus host buffer 10961.8 | 586.8 (5 %) |
| fit-hardware-fit-1-3345c6df97a0 | backend confirmed | — | 8192 | 79–103 | 27 / 27 | 9129.0 | weights minus host buffer 10961.8 | 586.8 (5 %) |
| fit-hardware-fit-1-ac8e9fc2194f | telemetry consistent | — | 8192 | 79–103 | 27 / 27 | 9667.0 | weights 11548.6 | — |

The rise check compares the rise of GPU memory with the weights, or with the weights minus the host model buffer when every layer was on the GPU and that buffer holds no more than the input tables of the artifact (the token and per-layer embeddings, which llama.cpp keeps in host memory). A rise basis of — means that the job drew no measured verdict (a projection, a fixture run, a refusal before the launch or a run whose requests did not all complete), or that its record predates the rule.

### Frozen VRAM predictions by runtime

| Runtime | Matched / attempts | False fits / assessed predicted fits | Headroom error pairs | Mean error (MiB) | Mean absolute error (MiB) |
|---|---:|---:|---:|---:|---:|
| ik_llama.cpp 40d4ad0bf0febae50bf9893b9ea82cbe8799402d | 0 / 1 | 0 / 0 | 0 | — | — |
| koboldcpp 1.126.1 | 0 / 1 | 0 / 0 | 0 | — | — |
| llama.cpp 1579b02545274244eb159d204218d8dfab37baf0 | 0 / 1 | 0 / 0 | 0 | — | — |
| lmstudio 0.4.30+2 | 0 / 1 | 0 / 0 | 0 | — | — |
| ollama 0.40.21 | 0 / 1 | 0 / 0 | 0 | — | — |

Headroom error equals observed minus predicted after-reserve headroom. False fits require a measured capacity or placement failure. Only backend-confirmed passes and attributable failures enter the assessed denominator. A run whose host model buffer holds 10 % or more of the weights is left out of the headroom pairs, because the projection counts every weight in VRAM.

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| gpt-oss-20b-mxfp4-ik_llama.cpp | raider-windows | windows-11-native | ik_llama.cpp | gpt-oss-20b-mxfp4 | succeeded |
| gpt-oss-20b-mxfp4-koboldcpp | raider-windows | windows-11-native | koboldcpp | gpt-oss-20b-mxfp4 | succeeded |
| gpt-oss-20b-mxfp4-llama.cpp | raider-windows | windows-11-native | llama.cpp | gpt-oss-20b-mxfp4 | succeeded |
| gpt-oss-20b-mxfp4-lmstudio | raider-windows | windows-11-native | lmstudio | gpt-oss-20b-mxfp4 | succeeded |
| gpt-oss-20b-mxfp4-ollama | raider-windows | windows-11-native | ollama | gpt-oss-20b-mxfp4 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | gpt-oss-20b-mxfp4 | coding | 9 | 0 | 9/9 | unavailable | 0.5562 | 202.7 | `3345c6df97a0` |
| ik_llama.cpp | gpt-oss-20b-mxfp4 | math | 9 | 0 | 9/9 | unavailable | 0.2466 | 197 | `3345c6df97a0` |
| ik_llama.cpp | gpt-oss-20b-mxfp4 | reasoning | 9 | 0 | 3/9 | unavailable | 0.846 | 203.5 | `3345c6df97a0` |
| koboldcpp | gpt-oss-20b-mxfp4 | coding | 9 | 0 | 6/9 | unavailable | 0.5905 | 3.387 | `8587148155bf` |
| koboldcpp | gpt-oss-20b-mxfp4 | math | 9 | 0 | 6/9 | unavailable | 0.5915 | 3.462 | `8587148155bf` |
| koboldcpp | gpt-oss-20b-mxfp4 | reasoning | 9 | 0 | 3/9 | unavailable | 0.5914 | 5.066 | `8587148155bf` |
| llama.cpp | gpt-oss-20b-mxfp4 | coding | 9 | 0 | 9/9 | unavailable | 0.6681 | 184.1 | `99ca1901d6f9` |
| llama.cpp | gpt-oss-20b-mxfp4 | math | 9 | 0 | 9/9 | unavailable | 0.3684 | 180.7 | `99ca1901d6f9` |
| llama.cpp | gpt-oss-20b-mxfp4 | reasoning | 9 | 0 | 6/9 | unavailable | 1.078 | 189 | `99ca1901d6f9` |
| lmstudio | gpt-oss-20b-mxfp4 | coding | 9 | 0 | 9/9 | unavailable | 0.6226 | 183.1 | `ac8e9fc2194f` |
| lmstudio | gpt-oss-20b-mxfp4 | math | 9 | 0 | 9/9 | unavailable | 0.3188 | 172.7 | `ac8e9fc2194f` |
| lmstudio | gpt-oss-20b-mxfp4 | reasoning | 9 | 0 | 3/9 | unavailable | 0.934 | 185.1 | `ac8e9fc2194f` |
| ollama | gpt-oss-20b-mxfp4 | coding | 9 | 0 | 9/9 | unavailable | 0.7268 | 184.4 | `6606b76c7d4d` |
| ollama | gpt-oss-20b-mxfp4 | math | 9 | 0 | 9/9 | unavailable | 0.3258 | 172.1 | `6606b76c7d4d` |
| ollama | gpt-oss-20b-mxfp4 | reasoning | 9 | 0 | 6/9 | unavailable | 0.7416 | 184.9 | `6606b76c7d4d` |

![Request latency](../../../../diagrams/results/hardware-fit/campaign-20261211T185656Z-3e95e40c-fit-hardware-fit-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
