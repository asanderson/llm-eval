# visual-analysis on raider-windows

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-12-24 · muse-glimmer-1.5-30b-effort-low on ik_llama.cpp. 5 tasks × 2 measured attempts. 10/10 measured requests completed. exact task 100.00% on 5 tasks, valid format 100.00%.

[Report](../../../visual-analysis/campaign-20261224T031012Z-7c940c3d-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261224T031012Z-7c940c3d-visualanalysis-visual-analysis-1/resolved-config.json) · [CSV](../../../visual-analysis/campaign-20261224T031012Z-7c940c3d-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261224T031012Z-7c940c3d-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz)

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](visual-analysis.json).

For the newest listed job (ik_llama.cpp-muse-glimmer-1.5-30b-effort-low) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261224T031012Z-7c940c3d-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-d8ffb4ccd327
```

<details><summary>Copy the input command for another job</summary>

2026-12-24 · muse-glimmer-1.5-30b-effort-low-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261224T031012Z-7c940c3d-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-072849b12bc2
```

2026-12-24 · muse-glimmer-1.5-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261224T025026Z-231c7108-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-e77f71fb82f9
```

2026-12-24 · muse-glimmer-1.5-30b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261224T025026Z-231c7108-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-297b02e11b97
```

2026-12-24 · muse-glimmer-1.5-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261224T024335Z-3aad2be1-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-7a8fcb170e70
```

2026-12-24 · muse-glimmer-1.5-30b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261224T024335Z-3aad2be1-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-2c0876a4b88e
```

2026-12-23 · muse-glimmer-1.5-30b-effort-low · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T211935Z-9d9fa780-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-52549a0b2e13
```

2026-12-23 · muse-glimmer-1.5-30b-effort-low-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T211935Z-9d9fa780-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-f4d2f6cb0cf4
```

2026-12-23 · muse-glimmer-1.5-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T210215Z-ce492039-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-9e50038ed4e6
```

2026-12-23 · muse-glimmer-1.5-30b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T210215Z-ce492039-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-052d814d19d2
```

2026-12-23 · muse-glimmer-1.5-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T184924Z-0013d553-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-9c35f2ab7c93
```

2026-12-23 · muse-glimmer-1.5-30b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T184924Z-0013d553-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-dff14af6484f
```

2026-12-23 · muse-glimmer-1.5-30b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T183120Z-4252cfb6-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-f11468746dab
```

2026-12-23 · muse-glimmer-1.5-30b-json · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T183120Z-4252cfb6-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-1f40a44f9214
```

2026-12-23 · medgemma2-e4b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T170047Z-ef3d17ea-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-e83a72b645ea
```

2026-12-23 · medgemma2-e4b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T170047Z-ef3d17ea-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-9a5cd540d01d
```

2026-12-23 · gemma4-26b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T141537Z-abc09a7d-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-1144be884187
```

2026-12-23 · gemma4-26b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T141537Z-abc09a7d-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-62c0bc580ff9
```

2026-12-23 · gemma4-26b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T141344Z-7f04ca26-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-bd335a81afe9
```

2026-12-23 · gemma4-26b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T141344Z-7f04ca26-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-afc86268854b
```

2026-12-23 · medgemma2-26b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T134438Z-8525fb59-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-3fb5a6e10953
```

2026-12-23 · medgemma2-26b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T134438Z-8525fb59-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-b52d7d976886
```

2026-12-23 · medgemma2-26b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T134218Z-9f7d5f9f-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-b53a9362a79f
```

2026-12-23 · medgemma2-26b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T134218Z-9f7d5f9f-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-2b0fb4db55c7
```

2026-12-23 · qwen3.8-27b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T130159Z-f4cc2e35-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-9cb48c53a6c2
```

2026-12-23 · qwen3.8-27b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T130159Z-f4cc2e35-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-733da82e0de1
```

2026-12-23 · qwen3.8-27b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T125656Z-90ba5f30-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-a5fa4745686c
```

2026-12-23 · qwen3.8-27b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T125656Z-90ba5f30-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-eac3565c539d
```

2026-12-23 · gemma3-27b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T120746Z-01cbfe6e-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-d2f99c9c5a13
```

2026-12-23 · gemma3-27b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T120746Z-01cbfe6e-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-775b42df101f
```

2026-12-23 · gemma3-27b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T115545Z-d4768863-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-955779ee52fb
```

2026-12-23 · gemma3-27b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T115545Z-d4768863-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-03eb25bc78f6
```

2026-12-23 · mistral-small3.1-24b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T111730Z-a9ffc35c-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-b25d303c6ab6
```

2026-12-23 · mistral-small3.1-24b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T111730Z-a9ffc35c-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-93f5b8134089
```

2026-12-23 · mistral-small3.1-24b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T111314Z-a3e4b175-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-1534a1a3804b
```

2026-12-23 · mistral-small3.1-24b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261223T111314Z-a3e4b175-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-199efcf8b46a
```

2026-12-20 · medgemma2-e4b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T184006Z-daf11489-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-e83a72b645ea
```

2026-12-20 · medgemma2-e4b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T184006Z-daf11489-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-9a5cd540d01d
```

2026-12-20 · kimi-vl-a3b-thinking-2506 · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T181128Z-c6aa8c71-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-97714d075dad
```

2026-12-20 · kimi-vl-a3b-thinking-2506-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T181128Z-c6aa8c71-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-eaea652650b3
```

2026-12-20 · kimi-vl-a3b-thinking-2506 · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T180811Z-864465c7-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-8a6adfbbe517
```

2026-12-20 · kimi-vl-a3b-thinking-2506-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T180811Z-864465c7-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-ed790af4d451
```

2026-12-20 · inkling-2-mini-latest · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T153017Z-0b17039c-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-c4855b5ed443
```

2026-12-20 · inkling-2-mini-latest-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T153017Z-0b17039c-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-79585a0b7f17
```

2026-12-20 · inkling-2-mini-latest · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T152147Z-aec3db65-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-cb9673f2f6e4
```

2026-12-20 · inkling-2-mini-latest-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261220T152147Z-aec3db65-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-13fd2973beab
```

2026-12-18 · inkling-2-mini-latest · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T175052Z-c50760b0-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-92ce9ae40430
```

2026-12-18 · inkling-2-mini-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T175052Z-c50760b0-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-6fad52a77e1c
```

2026-12-18 · gemma4-26b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T174318Z-4b68c174-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-cc203a9dd47f
```

2026-12-18 · gemma4-26b-json · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T174318Z-4b68c174-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-5b408805473e
```

2026-12-18 · qwen3.8-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T173321Z-2268f711-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-a3be8c6952d6
```

2026-12-18 · qwen3.8-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T173321Z-2268f711-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-60ef0e6bd315
```

2026-12-18 · qwen3.8-27b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T172716Z-9f056316-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-dc561203263f
```

2026-12-18 · qwen3.8-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T172716Z-9f056316-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-d1686175bf7f
```

2026-12-18 · granite3.2-vision-2b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T170718Z-93793c25-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-5beb694bcda2
```

2026-12-18 · gemma3-12b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T170620Z-d47929a4-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-1259fb195368
```

2026-12-18 · gemma3-12b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T170620Z-d47929a4-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-73aa55cf537d
```

2026-12-18 · muse-glimmer-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T170528Z-31d3f8f6-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-30e4bb3292c3
```

2026-12-18 · nemotron3-33b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T164620Z-ace3f3e2-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-86a1c629318f
```

2026-12-18 · gemma4-31b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261218T163300Z-fa3d4f62-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-10c46ae4299c
```

2026-12-17 · gemma4-31b-swa-compress · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261217T025214Z-1ab46f64-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-724a66bd867d
```

2026-12-15 · granite3.2-vision-2b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261215T163701Z-ceae77db-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-03563dbd59f4
```

2026-12-15 · granite3.2-vision-2b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261215T163645Z-5e6c8bf8-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-1ba0ebdb6d35
```

2026-12-15 · gemma3-12b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261215T163612Z-f8d30ccd-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-c8a53f4af9fb
```

2026-12-15 · gemma3-12b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261215T163612Z-f8d30ccd-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-1a79986c14c5
```

2026-12-15 · gemma3-12b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261215T163536Z-42290720-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-84064b0d6079
```

2026-12-15 · gemma3-12b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261215T163536Z-42290720-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-52b908d895ab
```

2026-12-15 · muse-glimmer-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261215T162419Z-881ff577-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-bb00c2fa54db
```

2026-12-15 · nemotron3-33b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261215T161233Z-82969ee9-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-66f990083327
```

2026-12-15 · gemma4-31b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261215T160149Z-d083d115-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-b4126ffed20e
```

2026-12-15 · gemma4-31b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261215T154139Z-d1429819-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-64cbe03e627f
```

2026-12-10 · gemma4-26b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T224021Z-461d7981-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-9cb574ea2ca4
```

2026-12-10 · gemma4-26b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T224021Z-461d7981-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-08dba435b4c1
```

2026-12-10 · gemma4-26b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T223648Z-ea0c8425-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-cc203a9dd47f
```

2026-12-10 · gemma4-26b-json · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T223648Z-ea0c8425-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-5b408805473e
```

2026-12-10 · qwen3.8-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T222052Z-d368398d-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-a3be8c6952d6
```

2026-12-10 · qwen3.8-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T222052Z-d368398d-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-60ef0e6bd315
```

2026-12-10 · qwen3.8-27b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T221638Z-bd7cff97-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-dc561203263f
```

2026-12-10 · qwen3.8-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T221638Z-bd7cff97-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-d1686175bf7f
```

2026-12-10 · medgemma2-26b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T220017Z-51e4be27-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-efd3597750b1
```

2026-12-10 · medgemma2-26b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T220017Z-51e4be27-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-7849a5479ab9
```

2026-12-10 · medgemma2-26b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T215625Z-22352523-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-ae3b1d9d64b9
```

2026-12-10 · medgemma2-26b-json · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T215625Z-22352523-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-9b0d68940710
```

2026-12-10 · gemma3-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T213949Z-6b885ec2-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-f30e6297c143
```

2026-12-10 · gemma3-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T213949Z-6b885ec2-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-e836ac790e1f
```

2026-12-10 · gemma3-27b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T213318Z-ff0dc6d4-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-51048c03fa70
```

2026-12-10 · gemma3-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T213318Z-ff0dc6d4-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-20b326682c5e
```

2026-12-10 · mistral-small3.1-24b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T211510Z-1e98aa72-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-14d25a48b236
```

2026-12-10 · mistral-small3.1-24b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T211510Z-1e98aa72-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-7665711103d2
```

2026-12-10 · mistral-small3.1-24b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T210935Z-170d3f5a-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-189e281991e7
```

2026-12-10 · mistral-small3.1-24b-json · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T210935Z-170d3f5a-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-e70da62568d6
```

2026-12-10 · kimi-vl-a3b-thinking-2506 · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T204318Z-2400c034-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-b293343df464
```

2026-12-10 · kimi-vl-a3b-thinking-2506-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T204318Z-2400c034-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-418792448c61
```

2026-12-10 · medgemma2-e4b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T195713Z-ad1fbdcf-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-7c49f82efa7a
```

2026-12-10 · medgemma2-e4b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T195713Z-ad1fbdcf-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-2e9e88aea42f
```

2026-12-10 · medgemma2-e4b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T195318Z-d9df32b1-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-d9476666c984
```

2026-12-10 · medgemma2-e4b-json · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T195318Z-d9df32b1-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-0308a53c2b2e
```

2026-12-10 · inkling-2-mini-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T191602Z-9f37f7bd-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-7caa9101d84e
```

2026-12-10 · inkling-2-mini-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T191602Z-9f37f7bd-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-4851b5009b0a
```

2026-12-10 · inkling-2-mini-latest · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T190711Z-34916e6d-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-92ce9ae40430
```

2026-12-10 · inkling-2-mini-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T190711Z-34916e6d-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-6fad52a77e1c
```

2026-12-10 · muse-glimmer-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T181730Z-1e49ad16-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-986559521b76
```

2026-12-10 · nemotron3-33b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T181552Z-741584bb-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-36db5cee16b5
```

2026-12-10 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T181433Z-76f6865f-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-f7c3caf1531d
```

2026-12-10 · granite3.2-vision-2b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T181335Z-61216fa3-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-fb8bfa234b16
```

2026-12-10 · gemma3-12b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-bb6fc5fed624
```

2026-12-10 · gemma3-12b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-78d5726b40ce
```

2026-12-06 · muse-glimmer-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261206T214843Z-0827cc34-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-986559521b76
```

2026-12-06 · nemotron3-33b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261206T214702Z-c9987d16-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-36db5cee16b5
```

2026-12-06 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261206T214227Z-f8c021be-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-f7c3caf1531d
```

2026-12-06 · granite3.2-vision-2b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261206T214127Z-afd8fbf2-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-fb8bfa234b16
```

2026-12-06 · gemma3-12b · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-bb6fc5fed624
```

2026-12-06 · gemma3-12b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-78d5726b40ce
```

2026-12-03 · gemma3-12b-json · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-2ab761c79ff7
```

2026-12-03 · gemma3-12b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-6ae833efba7f
```

2026-12-03 · granite3.2-vision-2b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-bd0ad458daec
```

2026-12-03 · nemotron3-33b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261203T035704Z-e2784aeb-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-bc8cee0da84b
```

2026-12-02 · gemma4-31b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-ee57b8111787
```

2026-12-02 · muse-glimmer-30b · ollama

```sh
llm-eval result-inputs --input docs/results/visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1 --job visualanalysis-visual-analysis-1-08b7edcefd94
```

</details>

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Task quality | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-24 | muse-glimmer-1.5-30b-effort-low · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 2.44 | 1.91 | 41.2 | [Report](../../../visual-analysis/campaign-20261224T031012Z-7c940c3d-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261224T031012Z-7c940c3d-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261224T031012Z-7c940c3d-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261224T031012Z-7c940c3d-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261224T031012Z-7c940c3d-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-effort-low-json · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 1.13 | 0.362 | 37.3 | [Report](../../../visual-analysis/campaign-20261224T031012Z-7c940c3d-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261224T031012Z-7c940c3d-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261224T031012Z-7c940c3d-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261224T031012Z-7c940c3d-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261224T031012Z-7c940c3d-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b · koboldcpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.653 | 0.589 | not recorded | [Report](../../../visual-analysis/campaign-20261224T025026Z-231c7108-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261224T025026Z-231c7108-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261224T025026Z-231c7108-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261224T025026Z-231c7108-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261224T025026Z-231c7108-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-json · koboldcpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.677 | 0.593 | not recorded | [Report](../../../visual-analysis/campaign-20261224T025026Z-231c7108-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261224T025026Z-231c7108-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261224T025026Z-231c7108-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261224T025026Z-231c7108-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261224T025026Z-231c7108-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 60.00% on 5 tasks, valid format 60.00% | 4.61 | 4.21 | 40.8 | [Report](../../../visual-analysis/campaign-20261224T024335Z-3aad2be1-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261224T024335Z-3aad2be1-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261224T024335Z-3aad2be1-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261224T024335Z-3aad2be1-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261224T024335Z-3aad2be1-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-json · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 1.26 | 0.392 | 36 | [Report](../../../visual-analysis/campaign-20261224T024335Z-3aad2be1-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261224T024335Z-3aad2be1-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261224T024335Z-3aad2be1-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261224T024335Z-3aad2be1-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261224T024335Z-3aad2be1-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-effort-low · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 2.69 | 2.22 | 41.5 | [Report](../../../visual-analysis/campaign-20261223T211935Z-9d9fa780-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T211935Z-9d9fa780-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T211935Z-9d9fa780-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T211935Z-9d9fa780-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T211935Z-9d9fa780-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-effort-low-json · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 2.69 | 2.22 | 41.7 | [Report](../../../visual-analysis/campaign-20261223T211935Z-9d9fa780-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T211935Z-9d9fa780-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T211935Z-9d9fa780-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T211935Z-9d9fa780-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T211935Z-9d9fa780-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 60.00% on 5 tasks, valid format 60.00% | 4.93 | 4.48 | not recorded | [Report](../../../visual-analysis/campaign-20261223T210215Z-ce492039-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T210215Z-ce492039-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T210215Z-ce492039-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T210215Z-ce492039-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T210215Z-ce492039-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 60.00% on 5 tasks, valid format 60.00% | 5.1 | 4.63 | not recorded | [Report](../../../visual-analysis/campaign-20261223T210215Z-ce492039-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T210215Z-ce492039-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T210215Z-ce492039-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T210215Z-ce492039-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T210215Z-ce492039-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 60.00% on 5 tasks, valid format 60.00% | 4.74 | 3.68 | 41.3 | [Report](../../../visual-analysis/campaign-20261223T184924Z-0013d553-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T184924Z-0013d553-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T184924Z-0013d553-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T184924Z-0013d553-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T184924Z-0013d553-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 60.00% on 5 tasks, valid format 60.00% | 4.72 | 3.68 | 41.4 | [Report](../../../visual-analysis/campaign-20261223T184924Z-0013d553-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T184924Z-0013d553-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T184924Z-0013d553-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T184924Z-0013d553-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T184924Z-0013d553-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 2.49 | 1.86 | 41.7 | [Report](../../../visual-analysis/campaign-20261223T183120Z-4252cfb6-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T183120Z-4252cfb6-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T183120Z-4252cfb6-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T183120Z-4252cfb6-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T183120Z-4252cfb6-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 2.5 | 1.87 | 41.7 | [Report](../../../visual-analysis/campaign-20261223T183120Z-4252cfb6-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T183120Z-4252cfb6-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T183120Z-4252cfb6-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T183120Z-4252cfb6-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T183120Z-4252cfb6-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.191 | 0.0451 | 151 | [Report](../../../visual-analysis/campaign-20261223T170047Z-ef3d17ea-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T170047Z-ef3d17ea-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T170047Z-ef3d17ea-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T170047Z-ef3d17ea-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T170047Z-ef3d17ea-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b-json · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.345 | 0.0936 | 148 | [Report](../../../visual-analysis/campaign-20261223T170047Z-ef3d17ea-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T170047Z-ef3d17ea-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T170047Z-ef3d17ea-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T170047Z-ef3d17ea-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T170047Z-ef3d17ea-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.159 | 0.0373 | 175 | [Report](../../../visual-analysis/campaign-20261223T141537Z-abc09a7d-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T141537Z-abc09a7d-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T141537Z-abc09a7d-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T141537Z-abc09a7d-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T141537Z-abc09a7d-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.235 | 0.083 | 150 | [Report](../../../visual-analysis/campaign-20261223T141537Z-abc09a7d-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T141537Z-abc09a7d-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T141537Z-abc09a7d-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T141537Z-abc09a7d-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T141537Z-abc09a7d-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.197 | 0.07 | 168 | [Report](../../../visual-analysis/campaign-20261223T141344Z-7f04ca26-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T141344Z-7f04ca26-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T141344Z-7f04ca26-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T141344Z-7f04ca26-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T141344Z-7f04ca26-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.254 | 0.102 | 169 | [Report](../../../visual-analysis/campaign-20261223T141344Z-7f04ca26-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T141344Z-7f04ca26-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T141344Z-7f04ca26-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T141344Z-7f04ca26-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T141344Z-7f04ca26-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.214 | 0.0443 | 149 | [Report](../../../visual-analysis/campaign-20261223T134438Z-8525fb59-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T134438Z-8525fb59-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T134438Z-8525fb59-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T134438Z-8525fb59-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T134438Z-8525fb59-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.311 | 0.0845 | 131 | [Report](../../../visual-analysis/campaign-20261223T134438Z-8525fb59-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T134438Z-8525fb59-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T134438Z-8525fb59-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T134438Z-8525fb59-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T134438Z-8525fb59-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 40.00% | 0.289 | 0.0651 | 146 | [Report](../../../visual-analysis/campaign-20261223T134218Z-9f7d5f9f-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T134218Z-9f7d5f9f-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T134218Z-9f7d5f9f-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T134218Z-9f7d5f9f-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T134218Z-9f7d5f9f-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.286 | 0.101 | 145 | [Report](../../../visual-analysis/campaign-20261223T134218Z-9f7d5f9f-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T134218Z-9f7d5f9f-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T134218Z-9f7d5f9f-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T134218Z-9f7d5f9f-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T134218Z-9f7d5f9f-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 40.00% | 0.871 | 0.104 | 37.7 | [Report](../../../visual-analysis/campaign-20261223T130159Z-f4cc2e35-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T130159Z-f4cc2e35-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T130159Z-f4cc2e35-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T130159Z-f4cc2e35-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T130159Z-f4cc2e35-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.965 | 0.198 | 33.8 | [Report](../../../visual-analysis/campaign-20261223T130159Z-f4cc2e35-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T130159Z-f4cc2e35-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T130159Z-f4cc2e35-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T130159Z-f4cc2e35-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T130159Z-f4cc2e35-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 40.00% | 0.649 | 0.0997 | 39.9 | [Report](../../../visual-analysis/campaign-20261223T125656Z-90ba5f30-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T125656Z-90ba5f30-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T125656Z-90ba5f30-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T125656Z-90ba5f30-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T125656Z-90ba5f30-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.699 | 0.118 | 40.1 | [Report](../../../visual-analysis/campaign-20261223T125656Z-90ba5f30-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T125656Z-90ba5f30-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T125656Z-90ba5f30-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T125656Z-90ba5f30-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T125656Z-90ba5f30-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.649 | 0.055 | 35.4 | [Report](../../../visual-analysis/campaign-20261223T120746Z-01cbfe6e-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T120746Z-01cbfe6e-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T120746Z-01cbfe6e-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T120746Z-01cbfe6e-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T120746Z-01cbfe6e-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.666 | 0.066 | 34.7 | [Report](../../../visual-analysis/campaign-20261223T120746Z-01cbfe6e-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T120746Z-01cbfe6e-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T120746Z-01cbfe6e-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T120746Z-01cbfe6e-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T120746Z-01cbfe6e-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.706 | 0.158 | 38.8 | [Report](../../../visual-analysis/campaign-20261223T115545Z-d4768863-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T115545Z-d4768863-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T115545Z-d4768863-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T115545Z-d4768863-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T115545Z-d4768863-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.709 | 0.159 | 38.7 | [Report](../../../visual-analysis/campaign-20261223T115545Z-d4768863-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T115545Z-d4768863-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T115545Z-d4768863-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T115545Z-d4768863-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T115545Z-d4768863-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 0.627 | 0.0502 | 46.4 | [Report](../../../visual-analysis/campaign-20261223T111730Z-a9ffc35c-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T111730Z-a9ffc35c-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T111730Z-a9ffc35c-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T111730Z-a9ffc35c-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T111730Z-a9ffc35c-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.676 | 0.0582 | 43.2 | [Report](../../../visual-analysis/campaign-20261223T111730Z-a9ffc35c-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T111730Z-a9ffc35c-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T111730Z-a9ffc35c-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T111730Z-a9ffc35c-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T111730Z-a9ffc35c-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 0.621 | 0.0471 | 47 | [Report](../../../visual-analysis/campaign-20261223T111314Z-a3e4b175-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T111314Z-a3e4b175-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T111314Z-a3e4b175-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T111314Z-a3e4b175-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T111314Z-a3e4b175-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.627 | 0.0541 | 47 | [Report](../../../visual-analysis/campaign-20261223T111314Z-a3e4b175-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261223T111314Z-a3e4b175-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261223T111314Z-a3e4b175-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261223T111314Z-a3e4b175-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261223T111314Z-a3e4b175-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.371 | 0.219 | 135 | [Report](../../../visual-analysis/campaign-20261220T184006Z-daf11489-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T184006Z-daf11489-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T184006Z-daf11489-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T184006Z-daf11489-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T184006Z-daf11489-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b-json · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.427 | 0.231 | 144 | [Report](../../../visual-analysis/campaign-20261220T184006Z-daf11489-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T184006Z-daf11489-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T184006Z-daf11489-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T184006Z-daf11489-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T184006Z-daf11489-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506 · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.676 | 0.0346 | 221 | [Report](../../../visual-analysis/campaign-20261220T181128Z-c6aa8c71-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T181128Z-c6aa8c71-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T181128Z-c6aa8c71-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T181128Z-c6aa8c71-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T181128Z-c6aa8c71-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506-json · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 20.00% on 5 tasks, valid format 100.00% | 0.209 | 0.0991 | 171 | [Report](../../../visual-analysis/campaign-20261220T181128Z-c6aa8c71-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T181128Z-c6aa8c71-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T181128Z-c6aa8c71-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T181128Z-c6aa8c71-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T181128Z-c6aa8c71-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506 · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.729 | 0.0352 | 245 | [Report](../../../visual-analysis/campaign-20261220T180811Z-864465c7-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T180811Z-864465c7-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T180811Z-864465c7-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T180811Z-864465c7-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T180811Z-864465c7-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506-json · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 100.00% | 0.186 | 0.0839 | 187 | [Report](../../../visual-analysis/campaign-20261220T180811Z-864465c7-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T180811Z-864465c7-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T180811Z-864465c7-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T180811Z-864465c7-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T180811Z-864465c7-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 1.88 | 1.59 | 94.1 | [Report](../../../visual-analysis/campaign-20261220T153017Z-0b17039c-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T153017Z-0b17039c-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T153017Z-0b17039c-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T153017Z-0b17039c-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T153017Z-0b17039c-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 1.98 | 1.66 | 89.5 | [Report](../../../visual-analysis/campaign-20261220T153017Z-0b17039c-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T153017Z-0b17039c-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T153017Z-0b17039c-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T153017Z-0b17039c-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T153017Z-0b17039c-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 1.84 | 1.59 | 99.1 | [Report](../../../visual-analysis/campaign-20261220T152147Z-aec3db65-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T152147Z-aec3db65-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T152147Z-aec3db65-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T152147Z-aec3db65-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T152147Z-aec3db65-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 2.05 | 1.73 | 99.1 | [Report](../../../visual-analysis/campaign-20261220T152147Z-aec3db65-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261220T152147Z-aec3db65-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261220T152147Z-aec3db65-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261220T152147Z-aec3db65-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261220T152147Z-aec3db65-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | inkling-2-mini-latest · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 1.26 | 0.991 | 97.9 | [Report](../../../visual-analysis/campaign-20261218T175052Z-c50760b0-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T175052Z-c50760b0-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T175052Z-c50760b0-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T175052Z-c50760b0-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T175052Z-c50760b0-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | inkling-2-mini-latest-json · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.28 | 0.0998 | 91.1 | [Report](../../../visual-analysis/campaign-20261218T175052Z-c50760b0-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T175052Z-c50760b0-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T175052Z-c50760b0-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T175052Z-c50760b0-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T175052Z-c50760b0-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-26b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.216 | 0.0782 | 149 | [Report](../../../visual-analysis/campaign-20261218T174318Z-4b68c174-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T174318Z-4b68c174-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T174318Z-4b68c174-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T174318Z-4b68c174-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T174318Z-4b68c174-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-26b-json · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.218 | 0.0763 | 147 | [Report](../../../visual-analysis/campaign-20261218T174318Z-4b68c174-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T174318Z-4b68c174-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T174318Z-4b68c174-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T174318Z-4b68c174-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T174318Z-4b68c174-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | qwen3.8-27b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 40.00% | 0.815 | 0.103 | not recorded | [Report](../../../visual-analysis/campaign-20261218T173321Z-2268f711-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T173321Z-2268f711-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T173321Z-2268f711-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T173321Z-2268f711-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T173321Z-2268f711-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | qwen3.8-27b-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.752 | 0.124 | not recorded | [Report](../../../visual-analysis/campaign-20261218T173321Z-2268f711-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T173321Z-2268f711-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T173321Z-2268f711-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T173321Z-2268f711-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T173321Z-2268f711-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | qwen3.8-27b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 40.00% | 0.679 | 0.118 | 39.9 | [Report](../../../visual-analysis/campaign-20261218T172716Z-9f056316-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T172716Z-9f056316-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T172716Z-9f056316-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T172716Z-9f056316-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T172716Z-9f056316-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | qwen3.8-27b-json · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.723 | 0.129 | 40 | [Report](../../../visual-analysis/campaign-20261218T172716Z-9f056316-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T172716Z-9f056316-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T172716Z-9f056316-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T172716Z-9f056316-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T172716Z-9f056316-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | granite3.2-vision-2b · koboldcpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 80.00% | 0.585 | 0.585 | not recorded | [Report](../../../visual-analysis/campaign-20261218T170718Z-93793c25-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T170718Z-93793c25-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T170718Z-93793c25-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T170718Z-93793c25-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T170718Z-93793c25-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma3-12b · koboldcpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.643 | 0.597 | not recorded | [Report](../../../visual-analysis/campaign-20261218T170620Z-d47929a4-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T170620Z-d47929a4-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T170620Z-d47929a4-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T170620Z-d47929a4-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T170620Z-d47929a4-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma3-12b-json · koboldcpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.59 | 0.587 | not recorded | [Report](../../../visual-analysis/campaign-20261218T170620Z-d47929a4-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T170620Z-d47929a4-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T170620Z-d47929a4-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T170620Z-d47929a4-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T170620Z-d47929a4-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · koboldcpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.682 | 0.589 | not recorded | [Report](../../../visual-analysis/campaign-20261218T170528Z-31d3f8f6-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T170528Z-31d3f8f6-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T170528Z-31d3f8f6-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T170528Z-31d3f8f6-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T170528Z-31d3f8f6-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · koboldcpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 20.00% on 5 tasks, valid format 20.00% | 0.602 | 0.597 | not recorded | [Report](../../../visual-analysis/campaign-20261218T164620Z-ace3f3e2-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T164620Z-ace3f3e2-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T164620Z-ace3f3e2-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T164620Z-ace3f3e2-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T164620Z-ace3f3e2-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · koboldcpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.903 | 0.587 | not recorded | [Report](../../../visual-analysis/campaign-20261218T163300Z-fa3d4f62-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261218T163300Z-fa3d4f62-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261218T163300Z-fa3d4f62-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261218T163300Z-fa3d4f62-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261218T163300Z-fa3d4f62-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-17 | gemma4-31b-swa-compress · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.862 | 0.172 | 30.7 | [Report](../../../visual-analysis/campaign-20261217T025214Z-1ab46f64-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261217T025214Z-1ab46f64-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261217T025214Z-1ab46f64-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261217T025214Z-1ab46f64-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261217T025214Z-1ab46f64-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | granite3.2-vision-2b · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 1.81 | 0.0326 | 144 | [Report](../../../visual-analysis/campaign-20261215T163701Z-ceae77db-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261215T163701Z-ceae77db-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261215T163701Z-ceae77db-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261215T163701Z-ceae77db-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261215T163701Z-ceae77db-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | granite3.2-vision-2b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 80.00% | 0.109 | 0.0214 | 302 | [Report](../../../visual-analysis/campaign-20261215T163645Z-5e6c8bf8-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261215T163645Z-5e6c8bf8-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261215T163645Z-5e6c8bf8-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261215T163645Z-5e6c8bf8-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261215T163645Z-5e6c8bf8-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | gemma3-12b · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.543 | 0.0504 | 66.8 | [Report](../../../visual-analysis/campaign-20261215T163612Z-f8d30ccd-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261215T163612Z-f8d30ccd-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261215T163612Z-f8d30ccd-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261215T163612Z-f8d30ccd-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261215T163612Z-f8d30ccd-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | gemma3-12b-json · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.561 | 0.102 | 65.1 | [Report](../../../visual-analysis/campaign-20261215T163612Z-f8d30ccd-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261215T163612Z-f8d30ccd-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261215T163612Z-f8d30ccd-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261215T163612Z-f8d30ccd-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261215T163612Z-f8d30ccd-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | gemma3-12b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.546 | 0.13 | 80.1 | [Report](../../../visual-analysis/campaign-20261215T163536Z-42290720-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261215T163536Z-42290720-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261215T163536Z-42290720-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261215T163536Z-42290720-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261215T163536Z-42290720-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | gemma3-12b-json · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.537 | 0.166 | 79.6 | [Report](../../../visual-analysis/campaign-20261215T163536Z-42290720-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261215T163536Z-42290720-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261215T163536Z-42290720-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261215T163536Z-42290720-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261215T163536Z-42290720-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | muse-glimmer-30b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 5.5 | 5.03 | 38.7 | [Report](../../../visual-analysis/campaign-20261215T162419Z-881ff577-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261215T162419Z-881ff577-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261215T162419Z-881ff577-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261215T162419Z-881ff577-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261215T162419Z-881ff577-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | nemotron3-33b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 0.181 | 0.0633 | 214 | [Report](../../../visual-analysis/campaign-20261215T161233Z-82969ee9-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261215T161233Z-82969ee9-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261215T161233Z-82969ee9-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261215T161233Z-82969ee9-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261215T161233Z-82969ee9-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | gemma4-31b · ik_llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 3.38 | 0.198 | 6.52 | [Report](../../../visual-analysis/campaign-20261215T160149Z-d083d115-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261215T160149Z-d083d115-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261215T160149Z-d083d115-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261215T160149Z-d083d115-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261215T160149Z-d083d115-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-15 | gemma4-31b · llama.cpp | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.764 | 0.157 | 34.4 | [Report](../../../visual-analysis/campaign-20261215T154139Z-d1429819-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261215T154139Z-d1429819-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261215T154139Z-d1429819-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261215T154139Z-d1429819-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261215T154139Z-d1429819-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-26b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.217 | 0.0684 | not recorded | [Report](../../../visual-analysis/campaign-20261210T224021Z-461d7981-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T224021Z-461d7981-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T224021Z-461d7981-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T224021Z-461d7981-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T224021Z-461d7981-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-26b-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.277 | 0.126 | not recorded | [Report](../../../visual-analysis/campaign-20261210T224021Z-461d7981-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T224021Z-461d7981-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T224021Z-461d7981-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T224021Z-461d7981-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T224021Z-461d7981-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-26b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.151 | 0.0792 | 263 | [Report](../../../visual-analysis/campaign-20261210T223648Z-ea0c8425-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T223648Z-ea0c8425-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T223648Z-ea0c8425-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T223648Z-ea0c8425-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T223648Z-ea0c8425-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-26b-json · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.169 | 0.0811 | 243 | [Report](../../../visual-analysis/campaign-20261210T223648Z-ea0c8425-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T223648Z-ea0c8425-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T223648Z-ea0c8425-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T223648Z-ea0c8425-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T223648Z-ea0c8425-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | qwen3.8-27b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 40.00% | 0.404 | 0.124 | not recorded | [Report](../../../visual-analysis/campaign-20261210T222052Z-d368398d-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T222052Z-d368398d-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T222052Z-d368398d-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T222052Z-d368398d-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T222052Z-d368398d-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | qwen3.8-27b-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.399 | 0.143 | not recorded | [Report](../../../visual-analysis/campaign-20261210T222052Z-d368398d-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T222052Z-d368398d-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T222052Z-d368398d-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T222052Z-d368398d-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T222052Z-d368398d-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | qwen3.8-27b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 40.00% | 0.326 | 0.126 | 111 | [Report](../../../visual-analysis/campaign-20261210T221638Z-bd7cff97-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T221638Z-bd7cff97-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T221638Z-bd7cff97-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T221638Z-bd7cff97-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T221638Z-bd7cff97-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | qwen3.8-27b-json · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.379 | 0.136 | 116 | [Report](../../../visual-analysis/campaign-20261210T221638Z-bd7cff97-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T221638Z-bd7cff97-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T221638Z-bd7cff97-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T221638Z-bd7cff97-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T221638Z-bd7cff97-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-26b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 0.235 | 0.0791 | not recorded | [Report](../../../visual-analysis/campaign-20261210T220017Z-51e4be27-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T220017Z-51e4be27-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T220017Z-51e4be27-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T220017Z-51e4be27-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T220017Z-51e4be27-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-26b-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.332 | 0.123 | not recorded | [Report](../../../visual-analysis/campaign-20261210T220017Z-51e4be27-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T220017Z-51e4be27-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T220017Z-51e4be27-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T220017Z-51e4be27-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T220017Z-51e4be27-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-26b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 0.22 | 0.0803 | 149 | [Report](../../../visual-analysis/campaign-20261210T215625Z-22352523-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T215625Z-22352523-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T215625Z-22352523-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T215625Z-22352523-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T215625Z-22352523-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-26b-json · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.221 | 0.0796 | 148 | [Report](../../../visual-analysis/campaign-20261210T215625Z-22352523-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T215625Z-22352523-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T215625Z-22352523-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T215625Z-22352523-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T215625Z-22352523-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma3-27b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.75 | 0.185 | not recorded | [Report](../../../visual-analysis/campaign-20261210T213949Z-6b885ec2-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T213949Z-6b885ec2-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T213949Z-6b885ec2-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T213949Z-6b885ec2-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T213949Z-6b885ec2-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma3-27b-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.756 | 0.18 | not recorded | [Report](../../../visual-analysis/campaign-20261210T213949Z-6b885ec2-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T213949Z-6b885ec2-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T213949Z-6b885ec2-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T213949Z-6b885ec2-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T213949Z-6b885ec2-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma3-27b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.727 | 0.177 | 38 | [Report](../../../visual-analysis/campaign-20261210T213318Z-ff0dc6d4-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T213318Z-ff0dc6d4-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T213318Z-ff0dc6d4-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T213318Z-ff0dc6d4-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T213318Z-ff0dc6d4-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma3-27b-json · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.737 | 0.179 | 37.5 | [Report](../../../visual-analysis/campaign-20261210T213318Z-ff0dc6d4-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T213318Z-ff0dc6d4-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T213318Z-ff0dc6d4-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T213318Z-ff0dc6d4-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T213318Z-ff0dc6d4-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | mistral-small3.1-24b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 0.685 | 0.0538 | not recorded | [Report](../../../visual-analysis/campaign-20261210T211510Z-1e98aa72-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T211510Z-1e98aa72-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T211510Z-1e98aa72-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T211510Z-1e98aa72-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T211510Z-1e98aa72-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | mistral-small3.1-24b-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.652 | 0.0509 | not recorded | [Report](../../../visual-analysis/campaign-20261210T211510Z-1e98aa72-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T211510Z-1e98aa72-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T211510Z-1e98aa72-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T211510Z-1e98aa72-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T211510Z-1e98aa72-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | mistral-small3.1-24b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.502 | 0.0545 | 47.9 | [Report](../../../visual-analysis/campaign-20261210T210935Z-170d3f5a-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T210935Z-170d3f5a-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T210935Z-170d3f5a-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T210935Z-170d3f5a-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T210935Z-170d3f5a-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | mistral-small3.1-24b-json · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.523 | 0.0619 | 47.8 | [Report](../../../visual-analysis/campaign-20261210T210935Z-170d3f5a-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T210935Z-170d3f5a-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T210935Z-170d3f5a-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T210935Z-170d3f5a-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T210935Z-170d3f5a-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | kimi-vl-a3b-thinking-2506 · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.624 | 0.0401 | not recorded | [Report](../../../visual-analysis/campaign-20261210T204318Z-2400c034-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T204318Z-2400c034-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T204318Z-2400c034-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T204318Z-2400c034-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T204318Z-2400c034-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | kimi-vl-a3b-thinking-2506-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 20.00% on 5 tasks, valid format 100.00% | 0.219 | 0.0916 | not recorded | [Report](../../../visual-analysis/campaign-20261210T204318Z-2400c034-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T204318Z-2400c034-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T204318Z-2400c034-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T204318Z-2400c034-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T204318Z-2400c034-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-e4b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.187 | 0.0495 | not recorded | [Report](../../../visual-analysis/campaign-20261210T195713Z-ad1fbdcf-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T195713Z-ad1fbdcf-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T195713Z-ad1fbdcf-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T195713Z-ad1fbdcf-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T195713Z-ad1fbdcf-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-e4b-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.361 | 0.106 | not recorded | [Report](../../../visual-analysis/campaign-20261210T195713Z-ad1fbdcf-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T195713Z-ad1fbdcf-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T195713Z-ad1fbdcf-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T195713Z-ad1fbdcf-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T195713Z-ad1fbdcf-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-e4b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.2 | 0.0674 | 153 | [Report](../../../visual-analysis/campaign-20261210T195318Z-d9df32b1-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T195318Z-d9df32b1-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T195318Z-d9df32b1-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T195318Z-d9df32b1-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T195318Z-d9df32b1-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | medgemma2-e4b-json · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.199 | 0.0582 | 151 | [Report](../../../visual-analysis/campaign-20261210T195318Z-d9df32b1-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T195318Z-d9df32b1-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T195318Z-d9df32b1-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T195318Z-d9df32b1-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T195318Z-d9df32b1-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | inkling-2-mini-latest · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 1.52 | 1.24 | not recorded | [Report](../../../visual-analysis/campaign-20261210T191602Z-9f37f7bd-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T191602Z-9f37f7bd-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T191602Z-9f37f7bd-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T191602Z-9f37f7bd-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T191602Z-9f37f7bd-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | inkling-2-mini-latest-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 1.52 | 1.24 | not recorded | [Report](../../../visual-analysis/campaign-20261210T191602Z-9f37f7bd-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T191602Z-9f37f7bd-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T191602Z-9f37f7bd-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T191602Z-9f37f7bd-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T191602Z-9f37f7bd-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | inkling-2-mini-latest · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.895 | 0.78 | 161 | [Report](../../../visual-analysis/campaign-20261210T190711Z-34916e6d-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T190711Z-34916e6d-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T190711Z-34916e6d-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T190711Z-34916e6d-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T190711Z-34916e6d-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | inkling-2-mini-latest-json · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 20.00% on 5 tasks, valid format 20.00% | 0.243 | 0.105 | 91.8 | [Report](../../../visual-analysis/campaign-20261210T190711Z-34916e6d-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T190711Z-34916e6d-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T190711Z-34916e6d-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T190711Z-34916e6d-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T190711Z-34916e6d-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | muse-glimmer-30b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 60.00% on 5 tasks, valid format 60.00% | 5.84 | 5.49 | not recorded | [Report](../../../visual-analysis/campaign-20261210T181730Z-1e49ad16-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T181730Z-1e49ad16-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T181730Z-1e49ad16-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T181730Z-1e49ad16-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T181730Z-1e49ad16-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | nemotron3-33b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 1.89 | 0.107 | not recorded | [Report](../../../visual-analysis/campaign-20261210T181552Z-741584bb-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T181552Z-741584bb-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T181552Z-741584bb-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T181552Z-741584bb-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T181552Z-741584bb-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma4-31b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.818 | 0.177 | not recorded | [Report](../../../visual-analysis/campaign-20261210T181433Z-76f6865f-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T181433Z-76f6865f-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T181433Z-76f6865f-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T181433Z-76f6865f-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T181433Z-76f6865f-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | granite3.2-vision-2b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 80.00% | 0.115 | 0.0233 | not recorded | [Report](../../../visual-analysis/campaign-20261210T181335Z-61216fa3-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T181335Z-61216fa3-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T181335Z-61216fa3-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T181335Z-61216fa3-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T181335Z-61216fa3-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma3-12b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.595 | 0.135 | not recorded | [Report](../../../visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-10 | gemma3-12b-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.553 | 0.164 | not recorded | [Report](../../../visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261210T181244Z-cf920e08-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | muse-glimmer-30b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 8.28 | 7.83 | not recorded | [Report](../../../visual-analysis/campaign-20261206T214843Z-0827cc34-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261206T214843Z-0827cc34-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261206T214843Z-0827cc34-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261206T214843Z-0827cc34-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261206T214843Z-0827cc34-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | nemotron3-33b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 80.00% on 5 tasks, valid format 80.00% | 1.3 | 0.135 | not recorded | [Report](../../../visual-analysis/campaign-20261206T214702Z-c9987d16-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261206T214702Z-c9987d16-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261206T214702Z-c9987d16-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261206T214702Z-c9987d16-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261206T214702Z-c9987d16-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | gemma4-31b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 1.07 | 0.226 | not recorded | [Report](../../../visual-analysis/campaign-20261206T214227Z-f8c021be-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261206T214227Z-f8c021be-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261206T214227Z-f8c021be-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261206T214227Z-f8c021be-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261206T214227Z-f8c021be-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | granite3.2-vision-2b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 80.00% | 0.136 | 0.0331 | not recorded | [Report](../../../visual-analysis/campaign-20261206T214127Z-afd8fbf2-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261206T214127Z-afd8fbf2-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261206T214127Z-afd8fbf2-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261206T214127Z-afd8fbf2-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261206T214127Z-afd8fbf2-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | gemma3-12b · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.676 | 0.149 | not recorded | [Report](../../../visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | gemma3-12b-json · lmstudio | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.666 | 0.191 | not recorded | [Report](../../../visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261206T214031Z-c9ff438a-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | gemma3-12b-json · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.396 | 0.155 | 84.7 | [Report](../../../visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261203T102006Z-dc08da07-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | gemma3-12b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 0.00% on 5 tasks, valid format 0.00% | 0.535 | 0.144 | 81.6 | [Report](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | granite3.2-vision-2b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 40.00% on 5 tasks, valid format 80.00% | 0.136 | 0.0485 | 320 | [Report](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261203T101908Z-5721b5a4-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | nemotron3-33b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.34 | 0.108 | 98.7 | [Report](../../../visual-analysis/campaign-20261203T035704Z-e2784aeb-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261203T035704Z-e2784aeb-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261203T035704Z-e2784aeb-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261203T035704Z-e2784aeb-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261203T035704Z-e2784aeb-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | gemma4-31b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 0.795 | 0.181 | 34.6 | [Report](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | muse-glimmer-30b · ollama | evaluate · succeeded | 5 tasks × 2 measured attempts | 10/10 | exact task 100.00% on 5 tasks, valid format 100.00% | 3.64 | 3.13 | 38.9 | [Report](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/README.md) · [Config](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/resolved-config.json) · [Manifest](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/manifest.json) · [CSV](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/summary.csv) · [Raw](../../../visual-analysis/campaign-20261202T035332Z-ebef9631-visualanalysis-visual-analysis-1/raw/measurements.jsonl.gz) |
