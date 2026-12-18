# model-offloading results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `offload-greedy-medgemma2-26b-moe`. Experiment run: `offload-model-offloading-1`. Measured code: `d1fb06ce39eb9cd82b22f2b906df0bd0b0680c30`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| medgemma2-26b-moe-ik_llama.cpp | raider-windows | windows-11-native | ik_llama.cpp | medgemma2-26b-moe | succeeded |
| medgemma2-26b-moe-koboldcpp | raider-windows | windows-11-native | koboldcpp | medgemma2-26b-moe | succeeded |
| medgemma2-26b-moe-llama.cpp | raider-windows | windows-11-native | llama.cpp | medgemma2-26b-moe | succeeded |
| medgemma2-26b-moe-lmstudio | raider-windows | windows-11-native | lmstudio | medgemma2-26b-moe | succeeded |
| medgemma2-26b-moe-ollama | raider-windows | windows-11-native | ollama | medgemma2-26b-moe | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ik_llama.cpp | medgemma2-26b-moe | coding | 9 | 0 | 9/9 | unavailable | 5.619 | 33.28 | `51b7f9d1530d` |
| ik_llama.cpp | medgemma2-26b-moe | math | 9 | 0 | 9/9 | unavailable | 5.715 | 33.42 | `51b7f9d1530d` |
| ik_llama.cpp | medgemma2-26b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 5.378 | 33.23 | `51b7f9d1530d` |
| koboldcpp | medgemma2-26b-moe | coding | 9 | 0 | 9/9 | unavailable | 0.5909 | 4.962 | `c552cf9ecb5f` |
| koboldcpp | medgemma2-26b-moe | math | 9 | 0 | 9/9 | unavailable | 0.6053 | 3.391 | `c552cf9ecb5f` |
| koboldcpp | medgemma2-26b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 0.5919 | 3.386 | `c552cf9ecb5f` |
| llama.cpp | medgemma2-26b-moe | coding | 9 | 0 | 9/9 | unavailable | 4.416 | 41.21 | `ec107a18bc67` |
| llama.cpp | medgemma2-26b-moe | math | 9 | 0 | 9/9 | unavailable | 4.918 | 41.1 | `ec107a18bc67` |
| llama.cpp | medgemma2-26b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 4.445 | 40.52 | `ec107a18bc67` |
| lmstudio | medgemma2-26b-moe | coding | 9 | 0 | 9/9 | unavailable | 5.207 | 34.91 | `678e365a89fa` |
| lmstudio | medgemma2-26b-moe | math | 9 | 0 | 9/9 | unavailable | 5.735 | 35.03 | `678e365a89fa` |
| lmstudio | medgemma2-26b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 5.179 | 34.77 | `678e365a89fa` |
| ollama | medgemma2-26b-moe | coding | 9 | 0 | 9/9 | unavailable | 4.588 | 40.54 | `84fd8f928b2a` |
| ollama | medgemma2-26b-moe | math | 9 | 0 | 9/9 | unavailable | 4.938 | 40.28 | `84fd8f928b2a` |
| ollama | medgemma2-26b-moe | reasoning | 9 | 0 | 3/9 | unavailable | 4.48 | 40.46 | `84fd8f928b2a` |

![Request latency](../../../../diagrams/results/model-offloading/campaign-20261217T204940Z-7fe67806-offload-model-offloading-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
