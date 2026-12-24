# categorization on raider-wsl

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-12-24 · muse-glimmer-1.5-30b-effort-low on ik_llama.cpp. 8 tasks × 3 measured attempts. 24/24 measured requests completed. correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00%.

[Report](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-1/resolved-config.json) · [CSV](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-1/raw/measurements.jsonl.gz)

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](categorization.json).

For the newest listed job (ik_llama.cpp-muse-glimmer-1.5-30b-effort-low) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-1 --job categorization-categorization-1-ced2ba920444
```

<details><summary>Copy the input command for another job</summary>

2026-12-24 · muse-glimmer-1.5-30b-effort-low · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-2 --job categorization-categorization-2-ced2ba920444
```

2026-12-24 · muse-glimmer-1.5-30b-effort-low-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-1 --job categorization-categorization-1-7952f70b5293
```

2026-12-24 · muse-glimmer-1.5-30b-effort-low-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-2 --job categorization-categorization-2-7952f70b5293
```

2026-12-24 · muse-glimmer-1.5-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-1 --job categorization-categorization-1-bde8d873dabd
```

2026-12-24 · muse-glimmer-1.5-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-2 --job categorization-categorization-2-bde8d873dabd
```

2026-12-24 · muse-glimmer-1.5-30b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-1 --job categorization-categorization-1-eaeb4e3c4dd8
```

2026-12-24 · muse-glimmer-1.5-30b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-2 --job categorization-categorization-2-eaeb4e3c4dd8
```

2026-12-24 · muse-glimmer-1.5-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-1 --job categorization-categorization-1-c290aff9a887
```

2026-12-24 · muse-glimmer-1.5-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-2 --job categorization-categorization-2-c290aff9a887
```

2026-12-24 · muse-glimmer-1.5-30b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-1 --job categorization-categorization-1-4ff7c1d8bc6d
```

2026-12-24 · muse-glimmer-1.5-30b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-2 --job categorization-categorization-2-4ff7c1d8bc6d
```

2026-12-23 · muse-glimmer-1.5-30b-effort-low · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-1 --job categorization-categorization-1-7b893f606c31
```

2026-12-23 · muse-glimmer-1.5-30b-effort-low · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-2 --job categorization-categorization-2-7b893f606c31
```

2026-12-23 · muse-glimmer-1.5-30b-effort-low-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-1 --job categorization-categorization-1-900de721497c
```

2026-12-23 · muse-glimmer-1.5-30b-effort-low-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-2 --job categorization-categorization-2-900de721497c
```

2026-12-23 · muse-glimmer-1.5-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-1 --job categorization-categorization-1-274cc7bc658a
```

2026-12-23 · muse-glimmer-1.5-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-2 --job categorization-categorization-2-274cc7bc658a
```

2026-12-23 · muse-glimmer-1.5-30b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-1 --job categorization-categorization-1-63cd9605812e
```

2026-12-23 · muse-glimmer-1.5-30b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-2 --job categorization-categorization-2-63cd9605812e
```

2026-12-23 · muse-glimmer-1.5-30b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-1 --job categorization-categorization-1-5ece498b7481
```

2026-12-23 · muse-glimmer-1.5-30b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-2 --job categorization-categorization-2-5ece498b7481
```

2026-12-23 · muse-glimmer-1.5-30b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-1 --job categorization-categorization-1-c6fc856c777f
```

2026-12-23 · muse-glimmer-1.5-30b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-2 --job categorization-categorization-2-c6fc856c777f
```

2026-12-23 · muse-glimmer-1.5-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-1 --job categorization-categorization-1-bde8d873dabd
```

2026-12-23 · muse-glimmer-1.5-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-2 --job categorization-categorization-2-bde8d873dabd
```

2026-12-23 · muse-glimmer-1.5-30b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-1 --job categorization-categorization-1-eaeb4e3c4dd8
```

2026-12-23 · muse-glimmer-1.5-30b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-2 --job categorization-categorization-2-eaeb4e3c4dd8
```

2026-12-23 · muse-glimmer-1.5-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-1 --job categorization-categorization-1-b667f463f69a
```

2026-12-23 · muse-glimmer-1.5-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-2 --job categorization-categorization-2-b667f463f69a
```

2026-12-23 · muse-glimmer-1.5-30b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-1 --job categorization-categorization-1-e9ecb0f48ad8
```

2026-12-23 · muse-glimmer-1.5-30b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-2 --job categorization-categorization-2-e9ecb0f48ad8
```

2026-12-23 · medgemma2-e4b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-1 --job categorization-categorization-1-a8cffeb2399f
```

2026-12-23 · medgemma2-e4b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-2 --job categorization-categorization-2-a8cffeb2399f
```

2026-12-23 · medgemma2-e4b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-1 --job categorization-categorization-1-8aef1789ab83
```

2026-12-23 · medgemma2-e4b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-2 --job categorization-categorization-2-8aef1789ab83
```

2026-12-23 · deepseek-r1-32b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-1 --job categorization-categorization-1-8577b3feadad
```

2026-12-23 · deepseek-r1-32b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-2 --job categorization-categorization-2-8577b3feadad
```

2026-12-23 · deepseek-r1-32b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-1 --job categorization-categorization-1-ada5422fbd31
```

2026-12-23 · deepseek-r1-32b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-2 --job categorization-categorization-2-ada5422fbd31
```

2026-12-23 · deepseek-r1-32b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-1 --job categorization-categorization-1-465b0ba4de1a
```

2026-12-23 · deepseek-r1-32b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-2 --job categorization-categorization-2-465b0ba4de1a
```

2026-12-23 · deepseek-r1-32b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-1 --job categorization-categorization-1-a768d0b77bd6
```

2026-12-23 · deepseek-r1-32b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-2 --job categorization-categorization-2-a768d0b77bd6
```

2026-12-23 · deepseek-r1-32b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-1 --job categorization-categorization-1-72ffd9c8bd8c
```

2026-12-23 · deepseek-r1-32b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-2 --job categorization-categorization-2-72ffd9c8bd8c
```

2026-12-23 · deepseek-r1-32b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-1 --job categorization-categorization-1-01d81f51c18f
```

2026-12-23 · deepseek-r1-32b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-2 --job categorization-categorization-2-01d81f51c18f
```

2026-12-23 · deepseek-r1-32b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-1 --job categorization-categorization-1-557caabe9a1d
```

2026-12-23 · deepseek-r1-32b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-2 --job categorization-categorization-2-557caabe9a1d
```

2026-12-23 · deepseek-r1-32b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-1 --job categorization-categorization-1-32fa788b471c
```

2026-12-23 · deepseek-r1-32b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-2 --job categorization-categorization-2-32fa788b471c
```

2026-12-23 · gemma4-26b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-1 --job categorization-categorization-1-a6e0fda2a9ab
```

2026-12-23 · gemma4-26b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-2 --job categorization-categorization-2-a6e0fda2a9ab
```

2026-12-23 · gemma4-26b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-1 --job categorization-categorization-1-5e0d947fc4cd
```

2026-12-23 · gemma4-26b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-2 --job categorization-categorization-2-5e0d947fc4cd
```

2026-12-23 · gemma4-26b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-1 --job categorization-categorization-1-807833cbef73
```

2026-12-23 · gemma4-26b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-2 --job categorization-categorization-2-807833cbef73
```

2026-12-23 · gemma4-26b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-1 --job categorization-categorization-1-a8fa950da679
```

2026-12-23 · gemma4-26b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-2 --job categorization-categorization-2-a8fa950da679
```

2026-12-23 · gemma4-26b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-1 --job categorization-categorization-1-88f53436b00b
```

2026-12-23 · gemma4-26b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-2 --job categorization-categorization-2-88f53436b00b
```

2026-12-23 · gemma4-26b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-1 --job categorization-categorization-1-296136743a90
```

2026-12-23 · gemma4-26b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-2 --job categorization-categorization-2-296136743a90
```

2026-12-23 · gemma4-26b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-1 --job categorization-categorization-1-f2226e5d89f2
```

2026-12-23 · gemma4-26b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-2 --job categorization-categorization-2-f2226e5d89f2
```

2026-12-23 · gemma4-26b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-1 --job categorization-categorization-1-80a8847613a1
```

2026-12-23 · gemma4-26b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-2 --job categorization-categorization-2-80a8847613a1
```

2026-12-23 · medgemma2-26b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-1 --job categorization-categorization-1-e0e2b1a7f4ea
```

2026-12-23 · medgemma2-26b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-2 --job categorization-categorization-2-e0e2b1a7f4ea
```

2026-12-23 · medgemma2-26b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-1 --job categorization-categorization-1-6c02679353b9
```

2026-12-23 · medgemma2-26b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-2 --job categorization-categorization-2-6c02679353b9
```

2026-12-23 · medgemma2-26b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-1 --job categorization-categorization-1-6f6cf512693f
```

2026-12-23 · medgemma2-26b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-2 --job categorization-categorization-2-6f6cf512693f
```

2026-12-23 · medgemma2-26b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-1 --job categorization-categorization-1-bb5f8c405666
```

2026-12-23 · medgemma2-26b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-2 --job categorization-categorization-2-bb5f8c405666
```

2026-12-23 · medgemma2-26b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-1 --job categorization-categorization-1-002436b970cf
```

2026-12-23 · medgemma2-26b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-2 --job categorization-categorization-2-002436b970cf
```

2026-12-23 · medgemma2-26b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-1 --job categorization-categorization-1-a1b959b37969
```

2026-12-23 · medgemma2-26b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-2 --job categorization-categorization-2-a1b959b37969
```

2026-12-23 · medgemma2-26b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-1 --job categorization-categorization-1-74aceeca1d7b
```

2026-12-23 · medgemma2-26b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-2 --job categorization-categorization-2-74aceeca1d7b
```

2026-12-23 · medgemma2-26b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-1 --job categorization-categorization-1-63964871c1e3
```

2026-12-23 · medgemma2-26b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-2 --job categorization-categorization-2-63964871c1e3
```

2026-12-23 · qwen3.8-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-1 --job categorization-categorization-1-2aaf2029bf62
```

2026-12-23 · qwen3.8-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-2 --job categorization-categorization-2-2aaf2029bf62
```

2026-12-23 · qwen3.8-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-1 --job categorization-categorization-1-d622afcb43a2
```

2026-12-23 · qwen3.8-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-2 --job categorization-categorization-2-d622afcb43a2
```

2026-12-23 · qwen3.8-27b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-1 --job categorization-categorization-1-40dd45bf1e14
```

2026-12-23 · qwen3.8-27b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-2 --job categorization-categorization-2-40dd45bf1e14
```

2026-12-23 · qwen3.8-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-1 --job categorization-categorization-1-1dac9143a133
```

2026-12-23 · qwen3.8-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-2 --job categorization-categorization-2-1dac9143a133
```

2026-12-23 · qwen3.8-27b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-1 --job categorization-categorization-1-39677bc63be3
```

2026-12-23 · qwen3.8-27b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-2 --job categorization-categorization-2-39677bc63be3
```

2026-12-23 · qwen3.8-27b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-1 --job categorization-categorization-1-b9d139e73f42
```

2026-12-23 · qwen3.8-27b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-2 --job categorization-categorization-2-b9d139e73f42
```

2026-12-23 · qwen3.8-27b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-1 --job categorization-categorization-1-7191e39826ba
```

2026-12-23 · qwen3.8-27b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-2 --job categorization-categorization-2-7191e39826ba
```

2026-12-23 · qwen3.8-27b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-1 --job categorization-categorization-1-a3152c4f521c
```

2026-12-23 · qwen3.8-27b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-2 --job categorization-categorization-2-a3152c4f521c
```

2026-12-23 · gemma3-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-1 --job categorization-categorization-1-2f77bc6e06d3
```

2026-12-23 · gemma3-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-2 --job categorization-categorization-2-2f77bc6e06d3
```

2026-12-23 · gemma3-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-1 --job categorization-categorization-1-2a0ac6989b85
```

2026-12-23 · gemma3-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-2 --job categorization-categorization-2-2a0ac6989b85
```

2026-12-23 · gemma3-27b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-1 --job categorization-categorization-1-d9cd9b8346e1
```

2026-12-23 · gemma3-27b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-2 --job categorization-categorization-2-d9cd9b8346e1
```

2026-12-23 · gemma3-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-1 --job categorization-categorization-1-c86503113d01
```

2026-12-23 · gemma3-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-2 --job categorization-categorization-2-c86503113d01
```

2026-12-23 · gemma3-27b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-1 --job categorization-categorization-1-8963b6bf850d
```

2026-12-23 · gemma3-27b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-2 --job categorization-categorization-2-8963b6bf850d
```

2026-12-23 · gemma3-27b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-1 --job categorization-categorization-1-2e946280bd5c
```

2026-12-23 · gemma3-27b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-2 --job categorization-categorization-2-2e946280bd5c
```

2026-12-23 · gemma3-27b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-1 --job categorization-categorization-1-b5396015f004
```

2026-12-23 · gemma3-27b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-2 --job categorization-categorization-2-b5396015f004
```

2026-12-23 · gemma3-27b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-1 --job categorization-categorization-1-a85d8a68f07e
```

2026-12-23 · gemma3-27b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-2 --job categorization-categorization-2-a85d8a68f07e
```

2026-12-23 · mistral-small3.1-24b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-1 --job categorization-categorization-1-510b0461fdf4
```

2026-12-23 · mistral-small3.1-24b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-2 --job categorization-categorization-2-510b0461fdf4
```

2026-12-23 · mistral-small3.1-24b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-1 --job categorization-categorization-1-c394090ff1bd
```

2026-12-23 · mistral-small3.1-24b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-2 --job categorization-categorization-2-c394090ff1bd
```

2026-12-23 · mistral-small3.1-24b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-1 --job categorization-categorization-1-d84e7b116c0e
```

2026-12-23 · mistral-small3.1-24b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-2 --job categorization-categorization-2-d84e7b116c0e
```

2026-12-23 · mistral-small3.1-24b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-1 --job categorization-categorization-1-6930f3a371f2
```

2026-12-23 · mistral-small3.1-24b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-2 --job categorization-categorization-2-6930f3a371f2
```

2026-12-23 · mistral-small3.1-24b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-1 --job categorization-categorization-1-94b9f59fa55f
```

2026-12-23 · mistral-small3.1-24b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-2 --job categorization-categorization-2-94b9f59fa55f
```

2026-12-23 · mistral-small3.1-24b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-1 --job categorization-categorization-1-d8f2ea6dc6bb
```

2026-12-23 · mistral-small3.1-24b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-2 --job categorization-categorization-2-d8f2ea6dc6bb
```

2026-12-23 · mistral-small3.1-24b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-1 --job categorization-categorization-1-92706ff4f1d1
```

2026-12-23 · mistral-small3.1-24b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-2 --job categorization-categorization-2-92706ff4f1d1
```

2026-12-23 · mistral-small3.1-24b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-1 --job categorization-categorization-1-01820ba43de8
```

2026-12-23 · mistral-small3.1-24b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-2 --job categorization-categorization-2-01820ba43de8
```

2026-12-23 · medgemma2-e4b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-1 --job categorization-categorization-1-19682b9e98b6
```

2026-12-23 · medgemma2-e4b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-2 --job categorization-categorization-2-19682b9e98b6
```

2026-12-23 · medgemma2-e4b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-1 --job categorization-categorization-1-9367d356cda2
```

2026-12-23 · medgemma2-e4b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-2 --job categorization-categorization-2-9367d356cda2
```

2026-12-23 · medgemma2-e4b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-1 --job categorization-categorization-1-a9088b897693
```

2026-12-23 · medgemma2-e4b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-2 --job categorization-categorization-2-a9088b897693
```

2026-12-23 · medgemma2-e4b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-1 --job categorization-categorization-1-f80bb8ce0161
```

2026-12-23 · medgemma2-e4b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-2 --job categorization-categorization-2-f80bb8ce0161
```

2026-12-20 · gpt-oss-safeguard-20b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-1 --job categorization-categorization-1-a8eefdca41d5
```

2026-12-20 · gpt-oss-safeguard-20b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-2 --job categorization-categorization-2-a8eefdca41d5
```

2026-12-20 · gpt-oss-safeguard-20b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-1 --job categorization-categorization-1-57d8d5515848
```

2026-12-20 · gpt-oss-safeguard-20b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-2 --job categorization-categorization-2-57d8d5515848
```

2026-12-20 · gpt-oss-safeguard-20b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-1 --job categorization-categorization-1-dd891e065385
```

2026-12-20 · gpt-oss-safeguard-20b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-2 --job categorization-categorization-2-dd891e065385
```

2026-12-20 · gpt-oss-safeguard-20b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-1 --job categorization-categorization-1-0f503577826b
```

2026-12-20 · gpt-oss-safeguard-20b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-2 --job categorization-categorization-2-0f503577826b
```

2026-12-20 · gpt-oss-safeguard-20b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-1 --job categorization-categorization-1-9a01464617f5
```

2026-12-20 · gpt-oss-safeguard-20b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-2 --job categorization-categorization-2-9a01464617f5
```

2026-12-20 · gpt-oss-safeguard-20b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-1 --job categorization-categorization-1-1ff2ec65755e
```

2026-12-20 · gpt-oss-safeguard-20b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-2 --job categorization-categorization-2-1ff2ec65755e
```

2026-12-20 · gpt-oss-safeguard-20b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-1 --job categorization-categorization-1-03d677f4304d
```

2026-12-20 · gpt-oss-safeguard-20b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-2 --job categorization-categorization-2-03d677f4304d
```

2026-12-20 · gpt-oss-safeguard-20b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-1 --job categorization-categorization-1-e153b2d0ad1e
```

2026-12-20 · gpt-oss-safeguard-20b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-2 --job categorization-categorization-2-e153b2d0ad1e
```

2026-12-20 · laguna-xs-2.1-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-1 --job categorization-categorization-1-69cf4fede291
```

2026-12-20 · laguna-xs-2.1-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-2 --job categorization-categorization-2-69cf4fede291
```

2026-12-20 · laguna-xs-2.1-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-1 --job categorization-categorization-1-64e27b8cc59c
```

2026-12-20 · laguna-xs-2.1-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-2 --job categorization-categorization-2-64e27b8cc59c
```

2026-12-20 · laguna-xs-2.1-latest · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-1 --job categorization-categorization-1-b3cb6b6c3846
```

2026-12-20 · laguna-xs-2.1-latest · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-2 --job categorization-categorization-2-b3cb6b6c3846
```

2026-12-20 · laguna-xs-2.1-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-1 --job categorization-categorization-1-c7d1b5476167
```

2026-12-20 · laguna-xs-2.1-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-2 --job categorization-categorization-2-c7d1b5476167
```

2026-12-20 · laguna-xs-2.1-latest · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-1 --job categorization-categorization-1-a1f6b7df9fb8
```

2026-12-20 · laguna-xs-2.1-latest · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-2 --job categorization-categorization-2-a1f6b7df9fb8
```

2026-12-20 · laguna-xs-2.1-latest-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-1 --job categorization-categorization-1-2a1b044e50e6
```

2026-12-20 · laguna-xs-2.1-latest-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-2 --job categorization-categorization-2-2a1b044e50e6
```

2026-12-20 · laguna-xs-2.1-latest · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-1 --job categorization-categorization-1-f17cb5a753df
```

2026-12-20 · laguna-xs-2.1-latest · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-2 --job categorization-categorization-2-f17cb5a753df
```

2026-12-20 · laguna-xs-2.1-latest-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-1 --job categorization-categorization-1-219aa0cfedb1
```

2026-12-20 · laguna-xs-2.1-latest-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-2 --job categorization-categorization-2-219aa0cfedb1
```

2026-12-20 · phi4-reasoning-plus · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-1 --job categorization-categorization-1-19fcb5091075
```

2026-12-20 · phi4-reasoning-plus · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-2 --job categorization-categorization-2-19fcb5091075
```

2026-12-20 · phi4-reasoning-plus-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-1 --job categorization-categorization-1-349936c5d877
```

2026-12-20 · phi4-reasoning-plus-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-2 --job categorization-categorization-2-349936c5d877
```

2026-12-20 · phi4-reasoning-plus · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-1 --job categorization-categorization-1-e0229489e410
```

2026-12-20 · phi4-reasoning-plus · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-2 --job categorization-categorization-2-e0229489e410
```

2026-12-20 · phi4-reasoning-plus-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-1 --job categorization-categorization-1-c6851c35ee2f
```

2026-12-20 · phi4-reasoning-plus-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-2 --job categorization-categorization-2-c6851c35ee2f
```

2026-12-20 · phi4-reasoning-plus · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-1 --job categorization-categorization-1-955473e00085
```

2026-12-20 · phi4-reasoning-plus · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-2 --job categorization-categorization-2-955473e00085
```

2026-12-20 · phi4-reasoning-plus-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-1 --job categorization-categorization-1-4e4eecbebd1e
```

2026-12-20 · phi4-reasoning-plus-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-2 --job categorization-categorization-2-4e4eecbebd1e
```

2026-12-20 · phi4-reasoning-plus · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-1 --job categorization-categorization-1-b9c641590335
```

2026-12-20 · phi4-reasoning-plus · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-2 --job categorization-categorization-2-b9c641590335
```

2026-12-20 · phi4-reasoning-plus-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-1 --job categorization-categorization-1-d0e5cc902953
```

2026-12-20 · phi4-reasoning-plus-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-2 --job categorization-categorization-2-d0e5cc902953
```

2026-12-20 · medgemma2-e4b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-1 --job categorization-categorization-1-a8cffeb2399f
```

2026-12-20 · medgemma2-e4b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-2 --job categorization-categorization-2-a8cffeb2399f
```

2026-12-20 · medgemma2-e4b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-1 --job categorization-categorization-1-8aef1789ab83
```

2026-12-20 · medgemma2-e4b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-2 --job categorization-categorization-2-8aef1789ab83
```

2026-12-20 · medgemma2-e4b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-1 --job categorization-categorization-1-e2f8533d3568
```

2026-12-20 · medgemma2-e4b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-2 --job categorization-categorization-2-e2f8533d3568
```

2026-12-20 · medgemma2-e4b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-1 --job categorization-categorization-1-093918ded06a
```

2026-12-20 · medgemma2-e4b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-2 --job categorization-categorization-2-093918ded06a
```

2026-12-20 · kimi-vl-a3b-thinking-2506 · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-1 --job categorization-categorization-1-45c21d7299d7
```

2026-12-20 · kimi-vl-a3b-thinking-2506 · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-2 --job categorization-categorization-2-45c21d7299d7
```

2026-12-20 · kimi-vl-a3b-thinking-2506-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-1 --job categorization-categorization-1-4ba75677bcf9
```

2026-12-20 · kimi-vl-a3b-thinking-2506-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-2 --job categorization-categorization-2-4ba75677bcf9
```

2026-12-20 · kimi-vl-a3b-thinking-2506 · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-1 --job categorization-categorization-1-46cb4851020e
```

2026-12-20 · kimi-vl-a3b-thinking-2506 · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-2 --job categorization-categorization-2-46cb4851020e
```

2026-12-20 · kimi-vl-a3b-thinking-2506-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-1 --job categorization-categorization-1-549e7468d157
```

2026-12-20 · kimi-vl-a3b-thinking-2506-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-2 --job categorization-categorization-2-549e7468d157
```

2026-12-20 · kimi-vl-a3b-thinking-2506 · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-1 --job categorization-categorization-1-9b2d77869f72
```

2026-12-20 · kimi-vl-a3b-thinking-2506 · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-2 --job categorization-categorization-2-9b2d77869f72
```

2026-12-20 · kimi-vl-a3b-thinking-2506-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-1 --job categorization-categorization-1-93f0b0688dfc
```

2026-12-20 · kimi-vl-a3b-thinking-2506-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-2 --job categorization-categorization-2-93f0b0688dfc
```

2026-12-20 · kimi-vl-a3b-thinking-2506 · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-1 --job categorization-categorization-1-a2f5dd6be057
```

2026-12-20 · kimi-vl-a3b-thinking-2506 · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-2 --job categorization-categorization-2-a2f5dd6be057
```

2026-12-20 · kimi-vl-a3b-thinking-2506-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-1 --job categorization-categorization-1-a0e82d17d6b2
```

2026-12-20 · kimi-vl-a3b-thinking-2506-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-2 --job categorization-categorization-2-a0e82d17d6b2
```

2026-12-20 · rwkv7-g1m-13.3b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-1 --job categorization-categorization-1-593f6ed88c6f
```

2026-12-20 · rwkv7-g1m-13.3b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-2 --job categorization-categorization-2-593f6ed88c6f
```

2026-12-20 · rwkv7-g1m-13.3b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-1 --job categorization-categorization-1-7e5f26872394
```

2026-12-20 · rwkv7-g1m-13.3b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-2 --job categorization-categorization-2-7e5f26872394
```

2026-12-20 · rwkv7-g1m-13.3b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-1 --job categorization-categorization-1-87a1de136e72
```

2026-12-20 · rwkv7-g1m-13.3b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-2 --job categorization-categorization-2-87a1de136e72
```

2026-12-20 · rwkv7-g1m-13.3b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-1 --job categorization-categorization-1-8d70cb2c4121
```

2026-12-20 · rwkv7-g1m-13.3b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-2 --job categorization-categorization-2-8d70cb2c4121
```

2026-12-20 · rwkv7-g1m-13.3b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-1 --job categorization-categorization-1-2f185f8d67e9
```

2026-12-20 · rwkv7-g1m-13.3b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-2 --job categorization-categorization-2-2f185f8d67e9
```

2026-12-20 · rwkv7-g1m-13.3b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-1 --job categorization-categorization-1-185968eafe17
```

2026-12-20 · rwkv7-g1m-13.3b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-2 --job categorization-categorization-2-185968eafe17
```

2026-12-20 · ternary-bonsai-2.5-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-1 --job categorization-categorization-1-a878778ef680
```

2026-12-20 · ternary-bonsai-2.5-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-2 --job categorization-categorization-2-a878778ef680
```

2026-12-20 · ternary-bonsai-2.5-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-1 --job categorization-categorization-1-4e4d2c121e5d
```

2026-12-20 · ternary-bonsai-2.5-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-2 --job categorization-categorization-2-4e4d2c121e5d
```

2026-12-20 · ternary-bonsai-2.5-27b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-1 --job categorization-categorization-1-0ae5e8a50d27
```

2026-12-20 · ternary-bonsai-2.5-27b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-2 --job categorization-categorization-2-0ae5e8a50d27
```

2026-12-20 · ternary-bonsai-2.5-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-1 --job categorization-categorization-1-fe32a6f997e7
```

2026-12-20 · ternary-bonsai-2.5-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-2 --job categorization-categorization-2-fe32a6f997e7
```

2026-12-20 · ternary-bonsai-2.5-27b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-1 --job categorization-categorization-1-259b31f8bafc
```

2026-12-20 · ternary-bonsai-2.5-27b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-2 --job categorization-categorization-2-259b31f8bafc
```

2026-12-20 · ternary-bonsai-2.5-27b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-1 --job categorization-categorization-1-cc29357f5b48
```

2026-12-20 · ternary-bonsai-2.5-27b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-2 --job categorization-categorization-2-cc29357f5b48
```

2026-12-20 · ternary-bonsai-2.5-27b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-1 --job categorization-categorization-1-156c6e5e082f
```

2026-12-20 · ternary-bonsai-2.5-27b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-2 --job categorization-categorization-2-156c6e5e082f
```

2026-12-20 · ternary-bonsai-2.5-27b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-1 --job categorization-categorization-1-224a62267b2e
```

2026-12-20 · ternary-bonsai-2.5-27b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-2 --job categorization-categorization-2-224a62267b2e
```

2026-12-20 · halos-safety-reasoner · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-1 --job categorization-categorization-1-639e48895f7a
```

2026-12-20 · halos-safety-reasoner · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-2 --job categorization-categorization-2-639e48895f7a
```

2026-12-20 · halos-safety-reasoner-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-1 --job categorization-categorization-1-3e4ea5e41a89
```

2026-12-20 · halos-safety-reasoner-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-2 --job categorization-categorization-2-3e4ea5e41a89
```

2026-12-20 · halos-safety-reasoner · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-1 --job categorization-categorization-1-882bf845d817
```

2026-12-20 · halos-safety-reasoner · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-2 --job categorization-categorization-2-882bf845d817
```

2026-12-20 · halos-safety-reasoner-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-1 --job categorization-categorization-1-eb482e262c59
```

2026-12-20 · halos-safety-reasoner-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-2 --job categorization-categorization-2-eb482e262c59
```

2026-12-20 · halos-safety-reasoner · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T170920Z-63239861-categorization-categorization-1 --job categorization-categorization-1-1e236265a49a
```

2026-12-20 · halos-safety-reasoner · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T170920Z-63239861-categorization-categorization-2 --job categorization-categorization-2-1e236265a49a
```

2026-12-20 · halos-safety-reasoner-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T170920Z-63239861-categorization-categorization-1 --job categorization-categorization-1-84a09bce8907
```

2026-12-20 · halos-safety-reasoner-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T170920Z-63239861-categorization-categorization-2 --job categorization-categorization-2-84a09bce8907
```

2026-12-20 · wemm-ecom-9b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-1 --job categorization-categorization-1-8683079083dc
```

2026-12-20 · wemm-ecom-9b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-2 --job categorization-categorization-2-8683079083dc
```

2026-12-20 · wemm-ecom-9b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-1 --job categorization-categorization-1-3251dd57380c
```

2026-12-20 · wemm-ecom-9b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-2 --job categorization-categorization-2-3251dd57380c
```

2026-12-20 · wemm-ecom-9b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-1 --job categorization-categorization-1-aedf75b57066
```

2026-12-20 · wemm-ecom-9b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-2 --job categorization-categorization-2-aedf75b57066
```

2026-12-20 · wemm-ecom-9b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-1 --job categorization-categorization-1-c4a8c7eb7e23
```

2026-12-20 · wemm-ecom-9b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-2 --job categorization-categorization-2-c4a8c7eb7e23
```

2026-12-20 · wemm-ecom-9b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-1 --job categorization-categorization-1-d5666471d468
```

2026-12-20 · wemm-ecom-9b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-2 --job categorization-categorization-2-d5666471d468
```

2026-12-20 · wemm-ecom-9b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-1 --job categorization-categorization-1-1ed98a4b77c0
```

2026-12-20 · wemm-ecom-9b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-2 --job categorization-categorization-2-1ed98a4b77c0
```

2026-12-20 · dr-tulu2-4b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-1 --job categorization-categorization-1-fb38be0c58a8
```

2026-12-20 · dr-tulu2-4b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-2 --job categorization-categorization-2-fb38be0c58a8
```

2026-12-20 · dr-tulu2-4b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-1 --job categorization-categorization-1-ae09865cdad5
```

2026-12-20 · dr-tulu2-4b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-2 --job categorization-categorization-2-ae09865cdad5
```

2026-12-20 · dr-tulu2-4b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-1 --job categorization-categorization-1-038efa0237c3
```

2026-12-20 · dr-tulu2-4b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-2 --job categorization-categorization-2-038efa0237c3
```

2026-12-20 · dr-tulu2-4b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-1 --job categorization-categorization-1-204e270f911e
```

2026-12-20 · dr-tulu2-4b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-2 --job categorization-categorization-2-204e270f911e
```

2026-12-20 · dr-tulu2-4b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-1 --job categorization-categorization-1-b4ad37e695d5
```

2026-12-20 · dr-tulu2-4b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-2 --job categorization-categorization-2-b4ad37e695d5
```

2026-12-20 · dr-tulu2-4b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-1 --job categorization-categorization-1-5be3064bb0ab
```

2026-12-20 · dr-tulu2-4b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-2 --job categorization-categorization-2-5be3064bb0ab
```

2026-12-20 · inkling-2-mini-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-1 --job categorization-categorization-1-698cacb34cb9
```

2026-12-20 · inkling-2-mini-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-2 --job categorization-categorization-2-698cacb34cb9
```

2026-12-20 · inkling-2-mini-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-1 --job categorization-categorization-1-27cacf5f0fc5
```

2026-12-20 · inkling-2-mini-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-2 --job categorization-categorization-2-27cacf5f0fc5
```

2026-12-20 · inkling-2-mini-latest · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-1 --job categorization-categorization-1-360a0e692b41
```

2026-12-20 · inkling-2-mini-latest · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-2 --job categorization-categorization-2-360a0e692b41
```

2026-12-20 · inkling-2-mini-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-1 --job categorization-categorization-1-3dfbb39b535b
```

2026-12-20 · inkling-2-mini-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-2 --job categorization-categorization-2-3dfbb39b535b
```

2026-12-20 · inkling-2-mini-latest · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-1 --job categorization-categorization-1-5f4f5c1b5828
```

2026-12-20 · inkling-2-mini-latest · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-2 --job categorization-categorization-2-5f4f5c1b5828
```

2026-12-20 · inkling-2-mini-latest-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-1 --job categorization-categorization-1-8be678af3890
```

2026-12-20 · inkling-2-mini-latest-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-2 --job categorization-categorization-2-8be678af3890
```

2026-12-20 · inkling-2-mini-latest · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-1 --job categorization-categorization-1-5d21e0a799c6
```

2026-12-20 · inkling-2-mini-latest · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-2 --job categorization-categorization-2-5d21e0a799c6
```

2026-12-20 · inkling-2-mini-latest-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-1 --job categorization-categorization-1-44bce688c0a1
```

2026-12-20 · inkling-2-mini-latest-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-2 --job categorization-categorization-2-44bce688c0a1
```

2026-12-20 · nemotron-3-nano-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-1 --job categorization-categorization-1-8fd37b79076d
```

2026-12-20 · nemotron-3-nano-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-2 --job categorization-categorization-2-8fd37b79076d
```

2026-12-20 · nemotron-3-nano-30b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-1 --job categorization-categorization-1-618a7402ff69
```

2026-12-20 · nemotron-3-nano-30b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-2 --job categorization-categorization-2-618a7402ff69
```

2026-12-20 · nemotron-3-nano-30b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-1 --job categorization-categorization-1-f20b721547f1
```

2026-12-20 · nemotron-3-nano-30b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-2 --job categorization-categorization-2-f20b721547f1
```

2026-12-20 · nemotron-3-nano-30b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-1 --job categorization-categorization-1-89fb89f1c80b
```

2026-12-20 · nemotron-3-nano-30b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-2 --job categorization-categorization-2-89fb89f1c80b
```

2026-12-20 · nemotron-3-nano-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-1 --job categorization-categorization-1-fdaff086acd3
```

2026-12-20 · nemotron-3-nano-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-2 --job categorization-categorization-2-fdaff086acd3
```

2026-12-20 · nemotron-3-nano-30b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-1 --job categorization-categorization-1-1fa81532ea26
```

2026-12-20 · nemotron-3-nano-30b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-2 --job categorization-categorization-2-1fa81532ea26
```

2026-12-20 · nemotron-3-nano-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T141847Z-baade433-categorization-categorization-1 --job categorization-categorization-1-a665a37a4ad2
```

2026-12-20 · nemotron-3-nano-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T141847Z-baade433-categorization-categorization-2 --job categorization-categorization-2-a665a37a4ad2
```

2026-12-20 · nemotron-3-nano-30b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T141847Z-baade433-categorization-categorization-1 --job categorization-categorization-1-f326653bbd7b
```

2026-12-20 · nemotron-3-nano-30b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T141847Z-baade433-categorization-categorization-2 --job categorization-categorization-2-f326653bbd7b
```

2026-12-20 · gpt-oss-20b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-1 --job categorization-categorization-1-7252b2328b78
```

2026-12-20 · gpt-oss-20b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-2 --job categorization-categorization-2-7252b2328b78
```

2026-12-20 · gpt-oss-20b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-1 --job categorization-categorization-1-1823df842ddb
```

2026-12-20 · gpt-oss-20b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-2 --job categorization-categorization-2-1823df842ddb
```

2026-12-20 · gpt-oss-20b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-1 --job categorization-categorization-1-5b58ea53e36b
```

2026-12-20 · gpt-oss-20b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-2 --job categorization-categorization-2-5b58ea53e36b
```

2026-12-20 · gpt-oss-20b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-1 --job categorization-categorization-1-07c252ee8d9b
```

2026-12-20 · gpt-oss-20b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-2 --job categorization-categorization-2-07c252ee8d9b
```

2026-12-20 · gpt-oss-20b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-1 --job categorization-categorization-1-a80c19d56541
```

2026-12-20 · gpt-oss-20b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-2 --job categorization-categorization-2-a80c19d56541
```

2026-12-20 · gpt-oss-20b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-1 --job categorization-categorization-1-68f796dc5135
```

2026-12-20 · gpt-oss-20b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-2 --job categorization-categorization-2-68f796dc5135
```

2026-12-20 · gpt-oss-20b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-1 --job categorization-categorization-1-dcbaa6a1bffb
```

2026-12-20 · gpt-oss-20b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-2 --job categorization-categorization-2-dcbaa6a1bffb
```

2026-12-20 · gpt-oss-20b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-1 --job categorization-categorization-1-9d1b8660ddd2
```

2026-12-20 · gpt-oss-20b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-2 --job categorization-categorization-2-9d1b8660ddd2
```

2026-12-19 · gemma4-31b-swa-compress · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1 --job categorization-categorization-1-cfffedcae3c8
```

2026-12-19 · gemma4-31b-swa-compress · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2 --job categorization-categorization-2-cfffedcae3c8
```

2026-12-19 · gemma4-31b-swa-compress-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1 --job categorization-categorization-1-920b09d658dc
```

2026-12-19 · gemma4-31b-swa-compress-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2 --job categorization-categorization-2-920b09d658dc
```

2026-12-19 · nemotron3-33b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1 --job categorization-categorization-1-8842755d14bb
```

2026-12-19 · nemotron3-33b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2 --job categorization-categorization-2-8842755d14bb
```

2026-12-19 · nemotron3-33b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1 --job categorization-categorization-1-8a7dd9ded893
```

2026-12-19 · nemotron3-33b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2 --job categorization-categorization-2-8a7dd9ded893
```

2026-12-19 · nemotron-3.5-lightning-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1 --job categorization-categorization-1-ed59a8c30508
```

2026-12-19 · nemotron-3.5-lightning-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2 --job categorization-categorization-2-ed59a8c30508
```

2026-12-19 · nemotron-3.5-lightning-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1 --job categorization-categorization-1-d1a140474ff5
```

2026-12-19 · nemotron-3.5-lightning-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2 --job categorization-categorization-2-d1a140474ff5
```

2026-12-19 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1 --job categorization-categorization-1-7b51d95e10a5
```

2026-12-19 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2 --job categorization-categorization-2-7b51d95e10a5
```

2026-12-19 · gemma4-31b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1 --job categorization-categorization-1-9c1c0556f7dc
```

2026-12-19 · gemma4-31b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2 --job categorization-categorization-2-9c1c0556f7dc
```

2026-12-19 · muse-glimmer-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-1 --job categorization-categorization-1-87beda8cabd6
```

2026-12-19 · muse-glimmer-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-2 --job categorization-categorization-2-87beda8cabd6
```

2026-12-19 · llama3.1-8b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1 --job categorization-categorization-1-7d41a087f7d1
```

2026-12-19 · llama3.1-8b · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2 --job categorization-categorization-2-7d41a087f7d1
```

2026-12-19 · llama3.1-8b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1 --job categorization-categorization-1-dd253c032439
```

2026-12-19 · llama3.1-8b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2 --job categorization-categorization-2-dd253c032439
```

2026-12-19 · muse-glimmer-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-1 --job categorization-categorization-1-667db5b62ed6
```

2026-12-19 · muse-glimmer-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-2 --job categorization-categorization-2-667db5b62ed6
```

2026-12-18 · nemotron3-33b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1 --job categorization-categorization-1-3d09aaf966f5
```

2026-12-18 · nemotron3-33b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2 --job categorization-categorization-2-3d09aaf966f5
```

2026-12-18 · nemotron3-33b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1 --job categorization-categorization-1-312dc4a0d22c
```

2026-12-18 · nemotron3-33b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2 --job categorization-categorization-2-312dc4a0d22c
```

2026-12-18 · nemotron-3.5-lightning-latest · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1 --job categorization-categorization-1-4cdd0b094b8d
```

2026-12-18 · nemotron-3.5-lightning-latest · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2 --job categorization-categorization-2-4cdd0b094b8d
```

2026-12-18 · nemotron-3.5-lightning-latest-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1 --job categorization-categorization-1-0916187a843d
```

2026-12-18 · nemotron-3.5-lightning-latest-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2 --job categorization-categorization-2-0916187a843d
```

2026-12-18 · llama3.1-8b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1 --job categorization-categorization-1-8526e91d7b2c
```

2026-12-18 · llama3.1-8b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2 --job categorization-categorization-2-8526e91d7b2c
```

2026-12-18 · llama3.1-8b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1 --job categorization-categorization-1-71af6035335e
```

2026-12-18 · llama3.1-8b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2 --job categorization-categorization-2-71af6035335e
```

2026-12-18 · gemma4-31b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1 --job categorization-categorization-1-391eac914092
```

2026-12-18 · gemma4-31b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2 --job categorization-categorization-2-391eac914092
```

2026-12-18 · gemma4-31b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1 --job categorization-categorization-1-1a3609edc1ac
```

2026-12-18 · gemma4-31b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2 --job categorization-categorization-2-1a3609edc1ac
```

2026-12-18 · muse-glimmer-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-1 --job categorization-categorization-1-1f5e8f62452a
```

2026-12-18 · muse-glimmer-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-2 --job categorization-categorization-2-1f5e8f62452a
```

2026-12-18 · muse-glimmer-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-1 --job categorization-categorization-1-7d56040a78ff
```

2026-12-18 · muse-glimmer-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-2 --job categorization-categorization-2-7d56040a78ff
```

2026-12-18 · nemotron3-33b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1 --job categorization-categorization-1-878d3f79fe92
```

2026-12-18 · nemotron3-33b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2 --job categorization-categorization-2-878d3f79fe92
```

2026-12-18 · nemotron3-33b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1 --job categorization-categorization-1-9e7f9f19c2a6
```

2026-12-18 · nemotron3-33b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2 --job categorization-categorization-2-9e7f9f19c2a6
```

2026-12-18 · nemotron3-33b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1 --job categorization-categorization-1-bcb86c0b4520
```

2026-12-18 · nemotron3-33b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2 --job categorization-categorization-2-bcb86c0b4520
```

2026-12-18 · nemotron3-33b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1 --job categorization-categorization-1-928c8e43c82c
```

2026-12-18 · nemotron3-33b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2 --job categorization-categorization-2-928c8e43c82c
```

2026-12-18 · nemotron-3.5-lightning-latest · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1 --job categorization-categorization-1-a099af39fc91
```

2026-12-18 · nemotron-3.5-lightning-latest · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2 --job categorization-categorization-2-a099af39fc91
```

2026-12-18 · nemotron-3.5-lightning-latest-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1 --job categorization-categorization-1-f889e6315a44
```

2026-12-18 · nemotron-3.5-lightning-latest-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2 --job categorization-categorization-2-f889e6315a44
```

2026-12-18 · nemotron-3.5-lightning-latest · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1 --job categorization-categorization-1-2bc489417784
```

2026-12-18 · nemotron-3.5-lightning-latest · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2 --job categorization-categorization-2-2bc489417784
```

2026-12-18 · nemotron-3.5-lightning-latest-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1 --job categorization-categorization-1-6c30db5f4700
```

2026-12-18 · nemotron-3.5-lightning-latest-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2 --job categorization-categorization-2-6c30db5f4700
```

2026-12-18 · llama3.1-8b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1 --job categorization-categorization-1-6a0ea99fb72c
```

2026-12-18 · llama3.1-8b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2 --job categorization-categorization-2-6a0ea99fb72c
```

2026-12-18 · llama3.1-8b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1 --job categorization-categorization-1-54e0f3b8e366
```

2026-12-18 · llama3.1-8b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2 --job categorization-categorization-2-54e0f3b8e366
```

2026-12-18 · llama3.1-8b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1 --job categorization-categorization-1-96134358ca54
```

2026-12-18 · llama3.1-8b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2 --job categorization-categorization-2-96134358ca54
```

2026-12-18 · llama3.1-8b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1 --job categorization-categorization-1-347f340931c0
```

2026-12-18 · llama3.1-8b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2 --job categorization-categorization-2-347f340931c0
```

2026-12-18 · gemma4-31b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1 --job categorization-categorization-1-1a78ed272536
```

2026-12-18 · gemma4-31b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2 --job categorization-categorization-2-1a78ed272536
```

2026-12-18 · gemma4-31b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1 --job categorization-categorization-1-f788e00fe367
```

2026-12-18 · gemma4-31b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2 --job categorization-categorization-2-f788e00fe367
```

2026-12-18 · gemma4-31b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1 --job categorization-categorization-1-e69615aff628
```

2026-12-18 · gemma4-31b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2 --job categorization-categorization-2-e69615aff628
```

2026-12-18 · gemma4-31b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1 --job categorization-categorization-1-81e1275f8a45
```

2026-12-18 · gemma4-31b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2 --job categorization-categorization-2-81e1275f8a45
```

2026-12-18 · nemotron3-33b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1 --job categorization-categorization-1-c693d1f8938e
```

2026-12-18 · nemotron3-33b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2 --job categorization-categorization-2-c693d1f8938e
```

2026-12-18 · nemotron3-33b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1 --job categorization-categorization-1-dcadbd47ced5
```

2026-12-18 · nemotron3-33b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2 --job categorization-categorization-2-dcadbd47ced5
```

2026-12-18 · nemotron-3.5-lightning-latest · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1 --job categorization-categorization-1-a974d0749c90
```

2026-12-18 · nemotron-3.5-lightning-latest · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2 --job categorization-categorization-2-a974d0749c90
```

2026-12-18 · nemotron-3.5-lightning-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1 --job categorization-categorization-1-94cfc5610806
```

2026-12-18 · nemotron-3.5-lightning-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2 --job categorization-categorization-2-94cfc5610806
```

2026-12-18 · gemma4-31b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1 --job categorization-categorization-1-94e6d3310ec5
```

2026-12-18 · gemma4-31b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2 --job categorization-categorization-2-94e6d3310ec5
```

2026-12-18 · gemma4-31b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1 --job categorization-categorization-1-7e98cb478519
```

2026-12-18 · gemma4-31b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2 --job categorization-categorization-2-7e98cb478519
```

2026-12-18 · muse-glimmer-30b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-1 --job categorization-categorization-1-877d6746fbe8
```

2026-12-18 · muse-glimmer-30b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-2 --job categorization-categorization-2-877d6746fbe8
```

2026-12-18 · llama3.1-8b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1 --job categorization-categorization-1-4c8a87d7946b
```

2026-12-18 · llama3.1-8b · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2 --job categorization-categorization-2-4c8a87d7946b
```

2026-12-18 · llama3.1-8b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1 --job categorization-categorization-1-1e42f373a5a3
```

2026-12-18 · llama3.1-8b-json · ollama

```sh
llm-eval result-inputs --input docs/results/categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2 --job categorization-categorization-2-1e42f373a5a3
```

</details>

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Task quality | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-24 | muse-glimmer-1.5-30b-effort-low · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 1.52 | 1.18 | 41 | [Report](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-effort-low · ik_llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 12/18 | exact set 66.67% on 6 tasks, macro-F1 74.44%, accepted 66.67% | 1.41 | 0.99 | 41.1 | [Report](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-effort-low-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.631 | 0.261 | 38.3 | [Report](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-effort-low-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.722 | 0.263 | 38.4 | [Report](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261224T031418Z-0b8f8621-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.576 | 0.523 | not recorded | [Report](../../../categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b · koboldcpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.668 | 0.523 | not recorded | [Report](../../../categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-json · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.596 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-json · koboldcpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.686 | 0.523 | not recorded | [Report](../../../categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261224T014939Z-5bbec17c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-json · ik_llama.cpp | single-label · failed (2 failed warmups) | 8 tasks × 3 measured attempts | 18/24 | correct label 62.50% on 8 tasks, macro-F1 55.56%, accepted 75.00% | 0.728 | 0.285 | 38 | [Report](../../../categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-json · ik_llama.cpp | multi-label · failed (2 failed warmups) | 6 tasks × 3 measured attempts | 9/18 | exact set 50.00% on 6 tasks, macro-F1 63.89%, accepted 50.00% | 2.65 | 1.89 | 28.3 | [Report](../../../categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261224T012426Z-4e0f4c76-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-effort-low · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 1.55 | 1.21 | 41.5 | [Report](../../../categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-effort-low · llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 12/18 | exact set 66.67% on 6 tasks, macro-F1 74.44%, accepted 66.67% | 1.43 | 1.01 | 41.6 | [Report](../../../categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-effort-low-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 1.55 | 1.21 | 41.5 | [Report](../../../categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-effort-low-json · llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 12/18 | exact set 66.67% on 6 tasks, macro-F1 74.44%, accepted 66.67% | 1.43 | 1.01 | 41.6 | [Report](../../../categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T212409Z-2bb9e0b4-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T200935Z-804be65c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 1.58 | 1.24 | 41.2 | [Report](../../../categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · ollama | multi-label · failed (2 failed warmups) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 1.47 | 1.03 | 41.4 | [Report](../../../categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 1.56 | 1.22 | 41.3 | [Report](../../../categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · ollama | multi-label · failed (2 failed warmups) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 1.48 | 1.03 | 41.4 | [Report](../../../categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T195812Z-186df01e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.605 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · koboldcpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.707 | 0.523 | not recorded | [Report](../../../categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.616 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · koboldcpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.708 | 0.523 | not recorded | [Report](../../../categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T194845Z-a4b3ecc4-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T191553Z-54f779dd-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b · lmstudio | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.136 | 0.0347 | not recorded | [Report](../../../categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b · lmstudio | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 36.11%, accepted 33.33% | 0.144 | 0.0332 | not recorded | [Report](../../../categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b-json · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 3/24 | correct label 12.50% on 8 tasks, macro-F1 11.11%, accepted 12.50% | 0.236 | 0.0865 | not recorded | [Report](../../../categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b-json · lmstudio | multi-label · failed (5 failed warmups) | 6 tasks × 3 measured attempts | 3/18 | exact set 16.67% on 6 tasks, macro-F1 22.22%, accepted 16.67% | 0.313 | 0.0659 | not recorded | [Report](../../../categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T165320Z-f48d4637-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b-json · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b-json · lmstudio | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 3/18 | exact set 16.67% on 6 tasks, macro-F1 19.44%, accepted 16.67% | 3.71 | 3.02 | not recorded | [Report](../../../categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T163231Z-85efc23a-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b · ollama | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b · ollama | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b-json · ollama | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b-json · ollama | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T160455Z-6b123628-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b-json · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b-json · ik_llama.cpp | multi-label · failed (5 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T154006Z-a40511f8-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b · llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b-json · llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b-json · llama.cpp | multi-label · failed (5 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 35.56%, accepted 33.33% | 3.78 | 3.11 | 32.4 | [Report](../../../categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T152105Z-995affa5-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.177 | 0.0805 | not recorded | [Report](../../../categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.204 | 0.0804 | not recorded | [Report](../../../categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.228 | 0.128 | not recorded | [Report](../../../categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.255 | 0.129 | not recorded | [Report](../../../categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T143337Z-85bb8beb-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.165 | 0.0723 | 142 | [Report](../../../categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.198 | 0.0709 | 140 | [Report](../../../categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.169 | 0.0746 | 141 | [Report](../../../categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.199 | 0.072 | 140 | [Report](../../../categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T142945Z-f81825fd-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.0879 | 0.00982 | 174 | [Report](../../../categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.108 | 0.00966 | 173 | [Report](../../../categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.135 | 0.0452 | 166 | [Report](../../../categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.159 | 0.0451 | 164 | [Report](../../../categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T142122Z-1bd8c142-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.149 | 0.0692 | 171 | [Report](../../../categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.173 | 0.0688 | 170 | [Report](../../../categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.198 | 0.112 | 169 | [Report](../../../categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.218 | 0.112 | 169 | [Report](../../../categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T141749Z-f0d5021d-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.189 | 0.0804 | not recorded | [Report](../../../categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · lmstudio | multi-label · failed (3 failed warmups) | 6 tasks × 3 measured attempts | 9/18 | exact set 33.33% on 6 tasks, macro-F1 36.11%, accepted 33.33% | 0.222 | 0.0821 | not recorded | [Report](../../../categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.25 | 0.13 | not recorded | [Report](../../../categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.368 | 0.125 | not recorded | [Report](../../../categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T140325Z-f5ac7da9-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.165 | 0.0728 | 145 | [Report](../../../categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · ollama | multi-label · failed (3 failed warmups) | 6 tasks × 3 measured attempts | 9/18 | exact set 50.00% on 6 tasks, macro-F1 52.22%, accepted 50.00% | 0.184 | 0.074 | 142 | [Report](../../../categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.167 | 0.0733 | 144 | [Report](../../../categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.203 | 0.0815 | 142 | [Report](../../../categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T135919Z-8a79b0a5-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.0977 | 0.0108 | 150 | [Report](../../../categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · ik_llama.cpp | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 16.67% on 6 tasks, macro-F1 19.44%, accepted 16.67% | 0.108 | 0.0106 | 150 | [Report](../../../categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.16 | 0.0493 | 144 | [Report](../../../categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.27 | 0.0337 | 139 | [Report](../../../categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T135045Z-902514e6-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.161 | 0.07 | 148 | [Report](../../../categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · llama.cpp | multi-label · failed (2 failed warmups) | 6 tasks × 3 measured attempts | 12/18 | exact set 50.00% on 6 tasks, macro-F1 63.89%, accepted 50.00% | 0.194 | 0.0705 | 147 | [Report](../../../categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.223 | 0.115 | 147 | [Report](../../../categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.33 | 0.113 | 144 | [Report](../../../categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T134647Z-b95186a5-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.784 | 0.1 | not recorded | [Report](../../../categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.933 | 0.101 | not recorded | [Report](../../../categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.786 | 0.101 | not recorded | [Report](../../../categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.933 | 0.102 | not recorded | [Report](../../../categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T132921Z-1c4e73e4-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.769 | 0.0957 | 39.3 | [Report](../../../categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.911 | 0.0936 | 39.1 | [Report](../../../categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.772 | 0.0967 | 39.4 | [Report](../../../categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.912 | 0.0936 | 39.1 | [Report](../../../categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T132243Z-fb258cc0-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.819 | 0.128 | 38.8 | [Report](../../../categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.985 | 0.126 | 37.2 | [Report](../../../categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.824 | 0.128 | 38.6 | [Report](../../../categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.973 | 0.129 | 37 | [Report](../../../categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T131140Z-83ceab60-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.771 | 0.093 | 39.2 | [Report](../../../categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.91 | 0.0908 | 39 | [Report](../../../categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.768 | 0.0916 | 39.2 | [Report](../../../categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.913 | 0.0918 | 38.9 | [Report](../../../categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T130431Z-ca1abe97-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.647 | 0.254 | not recorded | [Report](../../../categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.757 | 0.251 | not recorded | [Report](../../../categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T124201Z-6f51dafd-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · ollama | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · ollama | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.515 | 0.178 | 39.6 | [Report](../../../categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.61 | 0.175 | 39.1 | [Report](../../../categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T123519Z-4106dae2-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.548 | 0.124 | 35.1 | [Report](../../../categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.667 | 0.124 | 34.8 | [Report](../../../categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T121641Z-bc25baf5-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.637 | 0.243 | 37.8 | [Report](../../../categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.75 | 0.24 | 37.6 | [Report](../../../categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T121011Z-dc937722-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · lmstudio | single-label · failed (4 failed warmups) | 8 tasks × 3 measured attempts | 12/24 | correct label 50.00% on 8 tasks, macro-F1 55.56%, accepted 50.00% | 0.34 | 0.029 | not recorded | [Report](../../../categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · lmstudio | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 12/18 | exact set 66.67% on 6 tasks, macro-F1 74.44%, accepted 66.67% | 0.508 | 0.0289 | not recorded | [Report](../../../categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.417 | 0.0614 | not recorded | [Report](../../../categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.506 | 0.029 | not recorded | [Report](../../../categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T114118Z-5446939c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · ollama | single-label · failed (5 failed warmups) | 8 tasks × 3 measured attempts | 12/24 | correct label 50.00% on 8 tasks, macro-F1 55.56%, accepted 50.00% | 0.327 | 0.0249 | 49.4 | [Report](../../../categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · ollama | multi-label · failed (2 failed warmups) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 0.491 | 0.0252 | 47.2 | [Report](../../../categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.339 | 0.0336 | 48.7 | [Report](../../../categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.491 | 0.0252 | 47.3 | [Report](../../../categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T113531Z-22d29063-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · ik_llama.cpp | single-label · failed (3 failed warmups) | 8 tasks × 3 measured attempts | 12/24 | correct label 50.00% on 8 tasks, macro-F1 55.56%, accepted 50.00% | 0.339 | 0.0248 | 47.7 | [Report](../../../categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · ik_llama.cpp | multi-label · failed (2 failed warmups) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 0.497 | 0.0251 | 46.6 | [Report](../../../categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.418 | 0.0582 | 47.1 | [Report](../../../categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.507 | 0.0257 | 46.6 | [Report](../../../categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T112536Z-78a905fa-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · llama.cpp | single-label · failed (4 failed warmups) | 8 tasks × 3 measured attempts | 15/24 | correct label 62.50% on 8 tasks, macro-F1 72.22%, accepted 62.50% | 0.345 | 0.0242 | 46.9 | [Report](../../../categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 12/18 | exact set 66.67% on 6 tasks, macro-F1 74.44%, accepted 66.67% | 0.516 | 0.0244 | 45.9 | [Report](../../../categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.413 | 0.0253 | 46.4 | [Report](../../../categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.515 | 0.0254 | 45.9 | [Report](../../../categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T111948Z-f8d68b6f-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b · ik_llama.cpp | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 18/24 | correct label 75.00% on 8 tasks, macro-F1 88.89%, accepted 75.00% | 0.152 | 0.0147 | 99.2 | [Report](../../../categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b · ik_llama.cpp | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 9/18 | exact set 50.00% on 6 tasks, macro-F1 63.89%, accepted 50.00% | 0.179 | 0.0146 | 98.2 | [Report](../../../categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b-json · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b-json · ik_llama.cpp | multi-label · failed (5 failed warmups) | 6 tasks × 3 measured attempts | 3/18 | exact set 16.67% on 6 tasks, macro-F1 22.22%, accepted 16.67% | 0.428 | 0.0481 | 89.7 | [Report](../../../categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T110224Z-e22302f2-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b · llama.cpp | single-label · failed (2 failed warmups) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.124 | 0.0289 | 144 | [Report](../../../categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b · llama.cpp | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 36.11%, accepted 33.33% | 0.136 | 0.0313 | 141 | [Report](../../../categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b-json · llama.cpp | single-label · failed (7 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b-json · llama.cpp | multi-label · failed (5 failed warmups) | 6 tasks × 3 measured attempts | 3/18 | exact set 16.67% on 6 tasks, macro-F1 22.22%, accepted 16.67% | 0.292 | 0.056 | 141 | [Report](../../../categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261223T105746Z-a739adca-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b · lmstudio | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.511 | 0.438 | not recorded | [Report](../../../categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b · lmstudio | multi-label · failed (2 failed warmups) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 0.617 | 0.534 | not recorded | [Report](../../../categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b-json · lmstudio | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.514 | 0.44 | not recorded | [Report](../../../categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b-json · lmstudio | multi-label · failed (2 failed warmups) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 0.623 | 0.549 | not recorded | [Report](../../../categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T204040Z-4712ce9a-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.302 | 0.221 | 157 | [Report](../../../categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.428 | 0.326 | 153 | [Report](../../../categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.304 | 0.222 | 156 | [Report](../../../categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.446 | 0.342 | 152 | [Report](../../../categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T203847Z-3b988e08-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b · ik_llama.cpp | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.45 | 0.386 | 198 | [Report](../../../categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b · ik_llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 12/18 | exact set 66.67% on 6 tasks, macro-F1 80.56%, accepted 66.67% | 0.558 | 0.49 | 196 | [Report](../../../categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b-json · ik_llama.cpp | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.442 | 0.379 | 197 | [Report](../../../categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b-json · ik_llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 12/18 | exact set 66.67% on 6 tasks, macro-F1 80.56%, accepted 66.67% | 0.593 | 0.513 | 196 | [Report](../../../categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T203104Z-9a126677-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b · llama.cpp | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.439 | 0.372 | 194 | [Report](../../../categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b · llama.cpp | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 35.56%, accepted 33.33% | 0.542 | 0.466 | 196 | [Report](../../../categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b-json · llama.cpp | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.438 | 0.377 | 195 | [Report](../../../categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-safeguard-20b-json · llama.cpp | multi-label · failed (3 failed warmups) | 6 tasks × 3 measured attempts | 9/18 | exact set 50.00% on 6 tasks, macro-F1 57.78%, accepted 50.00% | 0.619 | 0.547 | 195 | [Report](../../../categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T202913Z-16ece031-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.441 | 0.333 | not recorded | [Report](../../../categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.478 | 0.361 | not recorded | [Report](../../../categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.427 | 0.32 | not recorded | [Report](../../../categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.499 | 0.387 | not recorded | [Report](../../../categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T201634Z-885f245c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.314 | 0.231 | 179 | [Report](../../../categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.352 | 0.247 | 174 | [Report](../../../categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.332 | 0.246 | 174 | [Report](../../../categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.377 | 0.28 | 174 | [Report](../../../categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T201308Z-640bb32f-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.081 | 0.0118 | 216 | [Report](../../../categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.0971 | 0.0119 | 212 | [Report](../../../categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.083 | 0.0124 | 212 | [Report](../../../categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.0987 | 0.0124 | 209 | [Report](../../../categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T201014Z-6fc445fc-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.419 | 0.336 | 174 | [Report](../../../categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.395 | 0.295 | 176 | [Report](../../../categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.389 | 0.306 | 167 | [Report](../../../categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.412 | 0.31 | 168 | [Report](../../../categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T200701Z-bf4943ab-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus-json · lmstudio | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.285 | 0.0731 | not recorded | [Report](../../../categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.311 | 0.0547 | not recorded | [Report](../../../categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T194558Z-60e6b665-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus · ollama | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus · ollama | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.313 | 0.0798 | 64.4 | [Report](../../../categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.379 | 0.0798 | 63.6 | [Report](../../../categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T193736Z-8f996079-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus-json · ik_llama.cpp | single-label · failed | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.261 | 0.0308 | 66 | [Report](../../../categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.342 | 0.0752 | 65.2 | [Report](../../../categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T192532Z-fbb8ed4c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus · llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus-json · llama.cpp | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.234 | 0.029 | 73 | [Report](../../../categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.303 | 0.0485 | 73 | [Report](../../../categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T191815Z-efaec4ae-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b · lmstudio | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.415 | 0.281 | not recorded | [Report](../../../categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b · lmstudio | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 36.11%, accepted 33.33% | 0.464 | 0.342 | not recorded | [Report](../../../categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b-json · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 3/24 | correct label 12.50% on 8 tasks, macro-F1 11.11%, accepted 12.50% | 0.553 | 0.404 | not recorded | [Report](../../../categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b-json · lmstudio | multi-label · failed (5 failed warmups) | 6 tasks × 3 measured attempts | 3/18 | exact set 16.67% on 6 tasks, macro-F1 22.22%, accepted 16.67% | 0.712 | 0.444 | not recorded | [Report](../../../categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T185344Z-b5619c5f-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b · ollama | single-label · failed (4 failed warmups) | 8 tasks × 3 measured attempts | 12/24 | correct label 50.00% on 8 tasks, macro-F1 66.67%, accepted 50.00% | 0.308 | 0.192 | 135 | [Report](../../../categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b · ollama | multi-label · failed (5 failed warmups) | 6 tasks × 3 measured attempts | 3/18 | exact set 16.67% on 6 tasks, macro-F1 16.67%, accepted 16.67% | 0.32 | 0.234 | 150 | [Report](../../../categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.352 | 0.237 | 122 | [Report](../../../categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.373 | 0.239 | 123 | [Report](../../../categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T184847Z-e7524935-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506 · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506 · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 88.89%, accepted 100.00% | 0.144 | 0.0352 | not recorded | [Report](../../../categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506-json · lmstudio | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 0.159 | 0.0347 | not recorded | [Report](../../../categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T182815Z-6c7d62b7-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506 · ollama | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506 · ollama | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 75.00% on 8 tasks, macro-F1 75.00%, accepted 100.00% | 0.115 | 0.027 | 213 | [Report](../../../categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506-json · ollama | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 0.131 | 0.0275 | 219 | [Report](../../../categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T182423Z-bab0056e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506 · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506 · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506-json · ik_llama.cpp | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 88.89%, accepted 100.00% | 0.12 | 0.0232 | 194 | [Report](../../../categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506-json · ik_llama.cpp | multi-label · failed | 6 tasks × 3 measured attempts | 15/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 0.14 | 0.024 | 192 | [Report](../../../categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T181811Z-6f91559e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506 · llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506 · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 88.89%, accepted 100.00% | 0.137 | 0.0427 | 186 | [Report](../../../categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506-json · llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 0.127 | 0.0238 | 220 | [Report](../../../categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T181321Z-31dd26c9-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | rwkv7-g1m-13.3b · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | rwkv7-g1m-13.3b · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | rwkv7-g1m-13.3b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.807 | 0.153 | not recorded | [Report](../../../categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | rwkv7-g1m-13.3b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 94.44%, accepted 100.00% | 0.933 | 0.235 | not recorded | [Report](../../../categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T175713Z-0948900e-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | rwkv7-g1m-13.3b · ollama | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | rwkv7-g1m-13.3b · ollama | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | rwkv7-g1m-13.3b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.739 | 0.136 | 57.2 | [Report](../../../categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | rwkv7-g1m-13.3b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 94.44%, accepted 100.00% | 0.764 | 0.127 | 57.3 | [Report](../../../categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T175326Z-47edf4db-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | rwkv7-g1m-13.3b · llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | rwkv7-g1m-13.3b · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | rwkv7-g1m-13.3b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 88.89%, accepted 100.00% | 0.725 | 0.11 | 57 | [Report](../../../categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | rwkv7-g1m-13.3b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 94.44%, accepted 100.00% | 0.762 | 0.109 | 57 | [Report](../../../categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T174833Z-bf3d5e27-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.8 | 0.41 | not recorded | [Report](../../../categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.914 | 0.447 | not recorded | [Report](../../../categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.746 | 0.387 | not recorded | [Report](../../../categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.867 | 0.392 | not recorded | [Report](../../../categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T173817Z-2cd34a08-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.508 | 0.235 | 73.3 | [Report](../../../categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.613 | 0.217 | 72.7 | [Report](../../../categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.577 | 0.242 | 73.1 | [Report](../../../categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.553 | 0.179 | 72.7 | [Report](../../../categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T173556Z-32a72271-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b-json · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b-json · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T172848Z-8bd1703d-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.487 | 0.233 | 73.8 | [Report](../../../categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.585 | 0.201 | 73.3 | [Report](../../../categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.604 | 0.26 | 73.6 | [Report](../../../categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | ternary-bonsai-2.5-27b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.649 | 0.228 | 73.1 | [Report](../../../categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T172648Z-2301ac73-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | halos-safety-reasoner · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.42 | 0.278 | not recorded | [Report](../../../categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | halos-safety-reasoner · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 94.44%, accepted 100.00% | 0.425 | 0.284 | not recorded | [Report](../../../categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | halos-safety-reasoner-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.466 | 0.329 | not recorded | [Report](../../../categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | halos-safety-reasoner-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 94.44%, accepted 100.00% | 0.433 | 0.28 | not recorded | [Report](../../../categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T171336Z-f9a0a0cd-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | halos-safety-reasoner · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.326 | 0.211 | 123 | [Report](../../../categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | halos-safety-reasoner · ollama | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 0.323 | 0.214 | 109 | [Report](../../../categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | halos-safety-reasoner-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.286 | 0.177 | 99.9 | [Report](../../../categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | halos-safety-reasoner-json · ollama | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 0.329 | 0.216 | 110 | [Report](../../../categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T171157Z-b06910ce-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | halos-safety-reasoner · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.272 | 0.176 | 112 | [Report](../../../categorization/campaign-20261220T170920Z-63239861-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T170920Z-63239861-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T170920Z-63239861-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T170920Z-63239861-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T170920Z-63239861-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | halos-safety-reasoner · llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 0.302 | 0.178 | 121 | [Report](../../../categorization/campaign-20261220T170920Z-63239861-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T170920Z-63239861-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T170920Z-63239861-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T170920Z-63239861-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T170920Z-63239861-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | halos-safety-reasoner-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.281 | 0.173 | 115 | [Report](../../../categorization/campaign-20261220T170920Z-63239861-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T170920Z-63239861-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T170920Z-63239861-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T170920Z-63239861-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T170920Z-63239861-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | halos-safety-reasoner-json · llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 0.314 | 0.193 | 119 | [Report](../../../categorization/campaign-20261220T170920Z-63239861-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T170920Z-63239861-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T170920Z-63239861-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T170920Z-63239861-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T170920Z-63239861-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | wemm-ecom-9b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.435 | 0.295 | not recorded | [Report](../../../categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | wemm-ecom-9b · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.441 | 0.287 | not recorded | [Report](../../../categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | wemm-ecom-9b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.484 | 0.318 | not recorded | [Report](../../../categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | wemm-ecom-9b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.54 | 0.341 | not recorded | [Report](../../../categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T170316Z-690b84ef-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | wemm-ecom-9b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.33 | 0.195 | 123 | [Report](../../../categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | wemm-ecom-9b · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.33 | 0.184 | 118 | [Report](../../../categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | wemm-ecom-9b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.349 | 0.219 | 111 | [Report](../../../categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | wemm-ecom-9b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.335 | 0.193 | 121 | [Report](../../../categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T170125Z-116fb9ff-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | wemm-ecom-9b · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.291 | 0.174 | 123 | [Report](../../../categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | wemm-ecom-9b · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.353 | 0.205 | 111 | [Report](../../../categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | wemm-ecom-9b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.278 | 0.155 | 115 | [Report](../../../categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | wemm-ecom-9b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.351 | 0.199 | 114 | [Report](../../../categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T165824Z-32bb35a1-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.377 | 0.256 | not recorded | [Report](../../../categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.471 | 0.304 | not recorded | [Report](../../../categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.373 | 0.254 | not recorded | [Report](../../../categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.578 | 0.377 | not recorded | [Report](../../../categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T163658Z-82f39372-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.265 | 0.184 | 198 | [Report](../../../categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.352 | 0.18 | 189 | [Report](../../../categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.261 | 0.164 | 154 | [Report](../../../categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.307 | 0.177 | 189 | [Report](../../../categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T163400Z-e0c0866d-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.252 | 0.152 | 175 | [Report](../../../categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.314 | 0.165 | 184 | [Report](../../../categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.264 | 0.186 | 166 | [Report](../../../categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.303 | 0.15 | 190 | [Report](../../../categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T162857Z-f491a1ae-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T160351Z-e7009c97-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · ollama | single-label · failed (6 failed warmups) | 8 tasks × 3 measured attempts | 6/24 | correct label 25.00% on 8 tasks, macro-F1 27.78%, accepted 25.00% | 1.34 | 1.13 | 95.3 | [Report](../../../categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · ollama | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · ollama | single-label · failed (3 failed warmups) | 8 tasks × 3 measured attempts | 15/24 | correct label 62.50% on 8 tasks, macro-F1 61.11%, accepted 62.50% | 0.511 | 0.261 | 81.2 | [Report](../../../categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · ollama | multi-label · failed (3 failed warmups) | 6 tasks × 3 measured attempts | 9/18 | exact set 50.00% on 6 tasks, macro-F1 52.22%, accepted 50.00% | 0.605 | 0.302 | 87.5 | [Report](../../../categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T155413Z-7c60f32f-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T154209Z-fbe85a38-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T153240Z-710faa72-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.883 | 0.123 | not recorded | [Report](../../../categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 1.01 | 0.122 | not recorded | [Report](../../../categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.881 | 0.124 | not recorded | [Report](../../../categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 1.03 | 0.128 | not recorded | [Report](../../../categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T150516Z-17aa2ba2-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 1.18 | 0.092 | 17.1 | [Report](../../../categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 1.34 | 0.0958 | 17.2 | [Report](../../../categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 1.21 | 0.0916 | 16.6 | [Report](../../../categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 1.29 | 0.101 | 17.4 | [Report](../../../categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T145418Z-753bc99c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 2.69 | 0.289 | 7.83 | [Report](../../../categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 3.2 | 0.293 | 7.81 | [Report](../../../categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 2.69 | 0.295 | 7.83 | [Report](../../../categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 3.13 | 0.287 | 7.79 | [Report](../../../categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T143309Z-39ae6729-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 2.25 | 0.227 | 9.37 | [Report](../../../categorization/campaign-20261220T141847Z-baade433-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T141847Z-baade433-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T141847Z-baade433-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T141847Z-baade433-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T141847Z-baade433-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 2.81 | 0.239 | 8.57 | [Report](../../../categorization/campaign-20261220T141847Z-baade433-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T141847Z-baade433-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T141847Z-baade433-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T141847Z-baade433-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T141847Z-baade433-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 2.39 | 0.247 | 8.22 | [Report](../../../categorization/campaign-20261220T141847Z-baade433-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T141847Z-baade433-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T141847Z-baade433-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T141847Z-baade433-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T141847Z-baade433-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 66.67% on 6 tasks, macro-F1 77.78%, accepted 83.33% | 2.79 | 0.243 | 8.57 | [Report](../../../categorization/campaign-20261220T141847Z-baade433-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T141847Z-baade433-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T141847Z-baade433-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T141847Z-baade433-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T141847Z-baade433-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b · lmstudio | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.512 | 0.44 | not recorded | [Report](../../../categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b · lmstudio | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 50.00%, accepted 33.33% | 0.643 | 0.556 | not recorded | [Report](../../../categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b-json · lmstudio | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.511 | 0.441 | not recorded | [Report](../../../categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b-json · lmstudio | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 36.11%, accepted 33.33% | 0.694 | 0.606 | not recorded | [Report](../../../categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T132720Z-a36a12d6-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.21 | 0.148 | 202 | [Report](../../../categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.303 | 0.222 | 196 | [Report](../../../categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.22 | 0.157 | 199 | [Report](../../../categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.285 | 0.204 | 197 | [Report](../../../categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T132436Z-b44c888d-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b · ik_llama.cpp | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.474 | 0.405 | 201 | [Report](../../../categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b · ik_llama.cpp | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 3/18 | exact set 16.67% on 6 tasks, macro-F1 22.22%, accepted 16.67% | 0.519 | 0.444 | 202 | [Report](../../../categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b-json · ik_llama.cpp | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.475 | 0.407 | 198 | [Report](../../../categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b-json · ik_llama.cpp | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 50.00%, accepted 33.33% | 0.513 | 0.434 | 198 | [Report](../../../categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T131845Z-7cde8253-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b · llama.cpp | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.497 | 0.435 | 195 | [Report](../../../categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b-json · llama.cpp | single-label · failed (1 failed warmup) | 8 tasks × 3 measured attempts | 21/24 | correct label 87.50% on 8 tasks, macro-F1 94.44%, accepted 87.50% | 0.51 | 0.449 | 196 | [Report](../../../categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b-json · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261220T131415Z-450c7904-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b-swa-compress · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.646 | 0.218 | 31.8 | [Report](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b-swa-compress · ik_llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 0.764 | 0.219 | 31.3 | [Report](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b-swa-compress-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.853 | 0.342 | 31 | [Report](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b-swa-compress-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.952 | 0.338 | 30.7 | [Report](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T014219Z-bf67ee6b-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron3-33b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.135 | 0.0478 | not recorded | [Report](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron3-33b · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.156 | 0.048 | not recorded | [Report](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron3-33b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.135 | 0.0492 | not recorded | [Report](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron3-33b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.156 | 0.0485 | not recorded | [Report](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T010204Z-306962bc-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron-3.5-lightning-latest · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.114 | 0.0394 | not recorded | [Report](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron-3.5-lightning-latest · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.153 | 0.0389 | not recorded | [Report](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron-3.5-lightning-latest-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.114 | 0.0397 | not recorded | [Report](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron-3.5-lightning-latest-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.152 | 0.0393 | not recorded | [Report](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T010036Z-f6e38bee-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.63 | 0.245 | not recorded | [Report](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.776 | 0.245 | not recorded | [Report](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.808 | 0.359 | not recorded | [Report](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.953 | 0.359 | not recorded | [Report](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T005734Z-6b869aa3-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b · lmstudio | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b · lmstudio | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T005247Z-f63c47b4-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-19 | llama3.1-8b · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.126 | 0.0135 | not recorded | [Report](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | llama3.1-8b · lmstudio | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 36.11%, accepted 33.33% | 0.166 | 0.0137 | not recorded | [Report](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-19 | llama3.1-8b-json · lmstudio | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.125 | 0.0136 | not recorded | [Report](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | llama3.1-8b-json · lmstudio | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.212 | 0.0368 | not recorded | [Report](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T005116Z-4d4b0065-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.585 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b · koboldcpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.645 | 0.523 | not recorded | [Report](../../../categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261219T000302Z-545a7055-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · koboldcpp | single-label · failed (2 failed warmups) | 8 tasks × 3 measured attempts | 18/24 | correct label 75.00% on 8 tasks, macro-F1 88.89%, accepted 75.00% | 0.972 | 0.817 | not recorded | [Report](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · koboldcpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.524 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · koboldcpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.524 | 0.523 | not recorded | [Report](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T232203Z-ed8da1fc-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.524 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · koboldcpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.524 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.524 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · koboldcpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.524 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T231808Z-40ba6e76-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.524 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · koboldcpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.523 | 0.523 | not recorded | [Report](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.524 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · koboldcpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.524 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T231414Z-d661c768-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.636 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · koboldcpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 0.746 | 0.523 | not recorded | [Report](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · koboldcpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.647 | 0.524 | not recorded | [Report](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · koboldcpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.788 | 0.523 | not recorded | [Report](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T230634Z-61930e35-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T224757Z-03e8f4b9-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T223533Z-a236d7bb-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T223236Z-de2a1358-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.126 | 0.0434 | 213 | [Report](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.143 | 0.0425 | 212 | [Report](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.126 | 0.0433 | 213 | [Report](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.143 | 0.0427 | 212 | [Report](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T222903Z-f7e909ee-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · ik_llama.cpp | single-label · failed (8 failed warmups) | 8 tasks × 3 measured attempts | 0/24 | correct label 0.00% on 8 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · ik_llama.cpp | multi-label · failed (6 failed warmups) | 6 tasks × 3 measured attempts | 0/18 | exact set 0.00% on 6 tasks, macro-F1 0.00%, accepted 0.00% | not recorded | not recorded | not recorded | [Report](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T222638Z-a968ee5c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.103 | 0.0338 | 213 | [Report](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.139 | 0.0337 | 210 | [Report](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.104 | 0.0344 | 213 | [Report](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.139 | 0.0348 | 213 | [Report](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T222415Z-cc4c0f4b-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.123 | 0.0115 | 134 | [Report](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · ik_llama.cpp | multi-label · failed (5 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 36.11%, accepted 33.33% | 0.148 | 0.0115 | 132 | [Report](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.125 | 0.0119 | 133 | [Report](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.21 | 0.0356 | 129 | [Report](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T222147Z-5deddab2-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.12 | 0.00942 | 136 | [Report](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · llama.cpp | multi-label · failed (4 failed warmups) | 6 tasks × 3 measured attempts | 6/18 | exact set 33.33% on 6 tasks, macro-F1 36.11%, accepted 33.33% | 0.143 | 0.0094 | 135 | [Report](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.12 | 0.00954 | 135 | [Report](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.205 | 0.0329 | 131 | [Report](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T221930Z-ae86685a-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 2.28 | 0.18 | 6.25 | [Report](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · ik_llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 2.83 | 0.171 | 6.25 | [Report](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · ik_llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 3.15 | 0.702 | 6.17 | [Report](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · ik_llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 3.78 | 0.696 | 6.06 | [Report](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T215449Z-88b48f0b-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.612 | 0.236 | 34.9 | [Report](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · llama.cpp | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 91.11%, accepted 83.33% | 0.717 | 0.234 | 34.4 | [Report](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · llama.cpp | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.792 | 0.35 | 34.2 | [Report](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · llama.cpp | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.927 | 0.347 | 33.9 | [Report](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T214744Z-a0201019-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.747 | 0.0846 | 27.9 | [Report](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.758 | 0.0798 | 32.8 | [Report](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 87.50% on 8 tasks, macro-F1 83.33%, accepted 87.50% | 0.559 | 0.073 | 30.6 | [Report](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.582 | 0.0773 | 30.1 | [Report](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T214410Z-2eaafdaa-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.295 | 0.0494 | 60.4 | [Report](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.376 | 0.0496 | 74.1 | [Report](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.227 | 0.0522 | 84.9 | [Report](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.36 | 0.0511 | 74.8 | [Report](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T212529Z-a37b8049-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.65 | 0.244 | 34.9 | [Report](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · ollama | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.754 | 0.238 | 34.3 | [Report](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.646 | 0.25 | 34.8 | [Report](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · ollama | multi-label · succeeded | 6 tasks × 3 measured attempts | 18/18 | exact set 100.00% on 6 tasks, macro-F1 100.00%, accepted 100.00% | 0.741 | 0.242 | 34.4 | [Report](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T211058Z-69e1e325-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 2.54 | 2.23 | 38.7 | [Report](../../../categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · ollama | multi-label · failed (2 failed warmups) | 6 tasks × 3 measured attempts | 12/18 | exact set 66.67% on 6 tasks, macro-F1 68.89%, accepted 66.67% | 3.09 | 2.76 | 38.7 | [Report](../../../categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T205206Z-3ba7687a-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.118 | 0.0103 | 139 | [Report](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · ollama | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.176 | 0.0107 | 133 | [Report](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · ollama | single-label · succeeded | 8 tasks × 3 measured attempts | 24/24 | correct label 100.00% on 8 tasks, macro-F1 100.00%, accepted 100.00% | 0.12 | 0.0105 | 137 | [Report](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1/README.md) · [Config](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1/manifest.json) · [CSV](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1/summary.csv) · [Raw](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · ollama | multi-label · failed (1 failed warmup) | 6 tasks × 3 measured attempts | 15/18 | exact set 83.33% on 6 tasks, macro-F1 83.33%, accepted 83.33% | 0.169 | 0.0106 | 133 | [Report](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2/README.md) · [Config](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2/resolved-config.json) · [Manifest](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2/manifest.json) · [CSV](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2/summary.csv) · [Raw](../../../categorization/campaign-20261218T203535Z-88403e0c-categorization-categorization-2/raw/measurements.jsonl.gz) |
