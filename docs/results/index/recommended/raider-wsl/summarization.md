# summarization on raider-wsl

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-12-24 · muse-glimmer-1.5-30b-effort-low on ik_llama.cpp. 4 tasks × 3 measured attempts. 12/12 measured requests completed. 1/4 proxy passes, 4 awaiting human review.

[Report](../../../summarization/campaign-20261224T031940Z-4023f86c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261224T031940Z-4023f86c-summarization-summarization-1/resolved-config.json) · [CSV](../../../summarization/campaign-20261224T031940Z-4023f86c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261224T031940Z-4023f86c-summarization-summarization-1/raw/measurements.jsonl.gz)

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](summarization.json).

For the newest listed job (ik_llama.cpp-muse-glimmer-1.5-30b-effort-low) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261224T031940Z-4023f86c-summarization-summarization-1 --job summarization-summarization-1-ced2ba920444
```

<details><summary>Copy the input command for another job</summary>

2026-12-24 · muse-glimmer-1.5-30b-effort-low-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261224T031940Z-4023f86c-summarization-summarization-1 --job summarization-summarization-1-7952f70b5293
```

2026-12-24 · muse-glimmer-1.5-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261224T015401Z-d26855f5-summarization-summarization-1 --job summarization-summarization-1-bde8d873dabd
```

2026-12-24 · muse-glimmer-1.5-30b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261224T015401Z-d26855f5-summarization-summarization-1 --job summarization-summarization-1-eaeb4e3c4dd8
```

2026-12-24 · muse-glimmer-1.5-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261224T013206Z-bd437804-summarization-summarization-1 --job summarization-summarization-1-c290aff9a887
```

2026-12-24 · muse-glimmer-1.5-30b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261224T013206Z-bd437804-summarization-summarization-1 --job summarization-summarization-1-4ff7c1d8bc6d
```

2026-12-23 · muse-glimmer-1.5-30b-effort-low · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T213030Z-e9978a4e-summarization-summarization-1 --job summarization-summarization-1-7b893f606c31
```

2026-12-23 · muse-glimmer-1.5-30b-effort-low-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T213030Z-e9978a4e-summarization-summarization-1 --job summarization-summarization-1-900de721497c
```

2026-12-23 · muse-glimmer-1.5-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T201649Z-fe164449-summarization-summarization-1 --job summarization-summarization-1-274cc7bc658a
```

2026-12-23 · muse-glimmer-1.5-30b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T201649Z-fe164449-summarization-summarization-1 --job summarization-summarization-1-63cd9605812e
```

2026-12-23 · muse-glimmer-1.5-30b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T200233Z-6280ac05-summarization-summarization-1 --job summarization-summarization-1-5ece498b7481
```

2026-12-23 · muse-glimmer-1.5-30b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T200233Z-6280ac05-summarization-summarization-1 --job summarization-summarization-1-c6fc856c777f
```

2026-12-23 · muse-glimmer-1.5-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T195107Z-9ec4300e-summarization-summarization-1 --job summarization-summarization-1-bde8d873dabd
```

2026-12-23 · muse-glimmer-1.5-30b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T195107Z-9ec4300e-summarization-summarization-1 --job summarization-summarization-1-eaeb4e3c4dd8
```

2026-12-23 · muse-glimmer-1.5-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T192450Z-3baaa1ff-summarization-summarization-1 --job summarization-summarization-1-b667f463f69a
```

2026-12-23 · muse-glimmer-1.5-30b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T192450Z-3baaa1ff-summarization-summarization-1 --job summarization-summarization-1-e9ecb0f48ad8
```

2026-12-23 · medgemma2-e4b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T165536Z-8920c194-summarization-summarization-1 --job summarization-summarization-1-a8cffeb2399f
```

2026-12-23 · medgemma2-e4b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T165536Z-8920c194-summarization-summarization-1 --job summarization-summarization-1-8aef1789ab83
```

2026-12-23 · deepseek-r1-32b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T164118Z-0de2f148-summarization-summarization-1 --job summarization-summarization-1-8577b3feadad
```

2026-12-23 · deepseek-r1-32b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T164118Z-0de2f148-summarization-summarization-1 --job summarization-summarization-1-ada5422fbd31
```

2026-12-23 · deepseek-r1-32b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T161317Z-36b7df5a-summarization-summarization-1 --job summarization-summarization-1-465b0ba4de1a
```

2026-12-23 · deepseek-r1-32b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T161317Z-36b7df5a-summarization-summarization-1 --job summarization-summarization-1-a768d0b77bd6
```

2026-12-23 · deepseek-r1-32b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T154910Z-eec10909-summarization-summarization-1 --job summarization-summarization-1-72ffd9c8bd8c
```

2026-12-23 · deepseek-r1-32b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T154910Z-eec10909-summarization-summarization-1 --job summarization-summarization-1-01d81f51c18f
```

2026-12-23 · deepseek-r1-32b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T152931Z-a6ea55c7-summarization-summarization-1 --job summarization-summarization-1-557caabe9a1d
```

2026-12-23 · deepseek-r1-32b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T152931Z-a6ea55c7-summarization-summarization-1 --job summarization-summarization-1-32fa788b471c
```

2026-12-23 · gemma4-26b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T143510Z-c92d6166-summarization-summarization-1 --job summarization-summarization-1-a6e0fda2a9ab
```

2026-12-23 · gemma4-26b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T143510Z-c92d6166-summarization-summarization-1 --job summarization-summarization-1-5e0d947fc4cd
```

2026-12-23 · gemma4-26b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T143100Z-3f03d1ad-summarization-summarization-1 --job summarization-summarization-1-807833cbef73
```

2026-12-23 · gemma4-26b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T143100Z-3f03d1ad-summarization-summarization-1 --job summarization-summarization-1-a8fa950da679
```

2026-12-23 · gemma4-26b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T142238Z-feafd03e-summarization-summarization-1 --job summarization-summarization-1-88f53436b00b
```

2026-12-23 · gemma4-26b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T142238Z-feafd03e-summarization-summarization-1 --job summarization-summarization-1-296136743a90
```

2026-12-23 · gemma4-26b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T141900Z-7f6d28d4-summarization-summarization-1 --job summarization-summarization-1-f2226e5d89f2
```

2026-12-23 · gemma4-26b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T141900Z-7f6d28d4-summarization-summarization-1 --job summarization-summarization-1-80a8847613a1
```

2026-12-23 · medgemma2-26b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T140505Z-a822ba0c-summarization-summarization-1 --job summarization-summarization-1-e0e2b1a7f4ea
```

2026-12-23 · medgemma2-26b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T140505Z-a822ba0c-summarization-summarization-1 --job summarization-summarization-1-6c02679353b9
```

2026-12-23 · medgemma2-26b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T140035Z-5a353a00-summarization-summarization-1 --job summarization-summarization-1-6f6cf512693f
```

2026-12-23 · medgemma2-26b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T140035Z-5a353a00-summarization-summarization-1 --job summarization-summarization-1-bb5f8c405666
```

2026-12-23 · medgemma2-26b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T135158Z-9a27f062-summarization-summarization-1 --job summarization-summarization-1-002436b970cf
```

2026-12-23 · medgemma2-26b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T135158Z-9a27f062-summarization-summarization-1 --job summarization-summarization-1-a1b959b37969
```

2026-12-23 · medgemma2-26b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T134803Z-dd40ca17-summarization-summarization-1 --job summarization-summarization-1-74aceeca1d7b
```

2026-12-23 · medgemma2-26b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T134803Z-dd40ca17-summarization-summarization-1 --job summarization-summarization-1-63964871c1e3
```

2026-12-23 · qwen3.8-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T133201Z-14b042ec-summarization-summarization-1 --job summarization-summarization-1-2aaf2029bf62
```

2026-12-23 · qwen3.8-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T133201Z-14b042ec-summarization-summarization-1 --job summarization-summarization-1-d622afcb43a2
```

2026-12-23 · qwen3.8-27b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T132511Z-75c6e088-summarization-summarization-1 --job summarization-summarization-1-40dd45bf1e14
```

2026-12-23 · qwen3.8-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T132511Z-75c6e088-summarization-summarization-1 --job summarization-summarization-1-1dac9143a133
```

2026-12-23 · qwen3.8-27b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T131426Z-d8597459-summarization-summarization-1 --job summarization-summarization-1-39677bc63be3
```

2026-12-23 · qwen3.8-27b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T131426Z-d8597459-summarization-summarization-1 --job summarization-summarization-1-b9d139e73f42
```

2026-12-23 · qwen3.8-27b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T130743Z-a8059a4a-summarization-summarization-1 --job summarization-summarization-1-7191e39826ba
```

2026-12-23 · qwen3.8-27b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T130743Z-a8059a4a-summarization-summarization-1 --job summarization-summarization-1-a3152c4f521c
```

2026-12-23 · gemma3-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T124428Z-6898a110-summarization-summarization-1 --job summarization-summarization-1-2f77bc6e06d3
```

2026-12-23 · gemma3-27b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T124428Z-6898a110-summarization-summarization-1 --job summarization-summarization-1-2a0ac6989b85
```

2026-12-23 · gemma3-27b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T123727Z-c2a3dbd2-summarization-summarization-1 --job summarization-summarization-1-d9cd9b8346e1
```

2026-12-23 · gemma3-27b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T123727Z-c2a3dbd2-summarization-summarization-1 --job summarization-summarization-1-c86503113d01
```

2026-12-23 · gemma3-27b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T121853Z-57c998d5-summarization-summarization-1 --job summarization-summarization-1-8963b6bf850d
```

2026-12-23 · gemma3-27b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T121853Z-57c998d5-summarization-summarization-1 --job summarization-summarization-1-2e946280bd5c
```

2026-12-23 · gemma3-27b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T121221Z-94570d1c-summarization-summarization-1 --job summarization-summarization-1-b5396015f004
```

2026-12-23 · gemma3-27b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T121221Z-94570d1c-summarization-summarization-1 --job summarization-summarization-1-a85d8a68f07e
```

2026-12-23 · mistral-small3.1-24b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T114314Z-2d77c720-summarization-summarization-1 --job summarization-summarization-1-510b0461fdf4
```

2026-12-23 · mistral-small3.1-24b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T114314Z-2d77c720-summarization-summarization-1 --job summarization-summarization-1-c394090ff1bd
```

2026-12-23 · mistral-small3.1-24b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T113709Z-1a9d6bdd-summarization-summarization-1 --job summarization-summarization-1-d84e7b116c0e
```

2026-12-23 · mistral-small3.1-24b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T113709Z-1a9d6bdd-summarization-summarization-1 --job summarization-summarization-1-6930f3a371f2
```

2026-12-23 · mistral-small3.1-24b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T112728Z-d934eedb-summarization-summarization-1 --job summarization-summarization-1-94b9f59fa55f
```

2026-12-23 · mistral-small3.1-24b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T112728Z-d934eedb-summarization-summarization-1 --job summarization-summarization-1-d8f2ea6dc6bb
```

2026-12-23 · mistral-small3.1-24b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T112131Z-21d2a42e-summarization-summarization-1 --job summarization-summarization-1-92706ff4f1d1
```

2026-12-23 · mistral-small3.1-24b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T112131Z-21d2a42e-summarization-summarization-1 --job summarization-summarization-1-01820ba43de8
```

2026-12-23 · medgemma2-e4b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T110510Z-cf103437-summarization-summarization-1 --job summarization-summarization-1-19682b9e98b6
```

2026-12-23 · medgemma2-e4b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T110510Z-cf103437-summarization-summarization-1 --job summarization-summarization-1-9367d356cda2
```

2026-12-23 · medgemma2-e4b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T105944Z-0238ef60-summarization-summarization-1 --job summarization-summarization-1-a9088b897693
```

2026-12-23 · medgemma2-e4b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261223T105944Z-0238ef60-summarization-summarization-1 --job summarization-summarization-1-f80bb8ce0161
```

2026-12-20 · laguna-xs-2.1-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T201836Z-e155b8a6-summarization-summarization-1 --job summarization-summarization-1-69cf4fede291
```

2026-12-20 · laguna-xs-2.1-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T201836Z-e155b8a6-summarization-summarization-1 --job summarization-summarization-1-64e27b8cc59c
```

2026-12-20 · laguna-xs-2.1-latest · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T201455Z-f875afcc-summarization-summarization-1 --job summarization-summarization-1-b3cb6b6c3846
```

2026-12-20 · laguna-xs-2.1-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T201455Z-f875afcc-summarization-summarization-1 --job summarization-summarization-1-c7d1b5476167
```

2026-12-20 · laguna-xs-2.1-latest · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T201132Z-04c63987-summarization-summarization-1 --job summarization-summarization-1-a1f6b7df9fb8
```

2026-12-20 · laguna-xs-2.1-latest-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T201132Z-04c63987-summarization-summarization-1 --job summarization-summarization-1-2a1b044e50e6
```

2026-12-20 · laguna-xs-2.1-latest · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T200853Z-3efb2fe1-summarization-summarization-1 --job summarization-summarization-1-f17cb5a753df
```

2026-12-20 · laguna-xs-2.1-latest-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T200853Z-3efb2fe1-summarization-summarization-1 --job summarization-summarization-1-219aa0cfedb1
```

2026-12-20 · phi4-reasoning-plus · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T194922Z-27e57181-summarization-summarization-1 --job summarization-summarization-1-19fcb5091075
```

2026-12-20 · phi4-reasoning-plus-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T194922Z-27e57181-summarization-summarization-1 --job summarization-summarization-1-349936c5d877
```

2026-12-20 · phi4-reasoning-plus · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T194057Z-bf8822d9-summarization-summarization-1 --job summarization-summarization-1-e0229489e410
```

2026-12-20 · phi4-reasoning-plus-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T194057Z-bf8822d9-summarization-summarization-1 --job summarization-summarization-1-c6851c35ee2f
```

2026-12-20 · phi4-reasoning-plus · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T192836Z-7d1f3ede-summarization-summarization-1 --job summarization-summarization-1-955473e00085
```

2026-12-20 · phi4-reasoning-plus-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T192836Z-7d1f3ede-summarization-summarization-1 --job summarization-summarization-1-4e4eecbebd1e
```

2026-12-20 · phi4-reasoning-plus · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T192116Z-0b116cbf-summarization-summarization-1 --job summarization-summarization-1-b9c641590335
```

2026-12-20 · phi4-reasoning-plus-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T192116Z-0b116cbf-summarization-summarization-1 --job summarization-summarization-1-d0e5cc902953
```

2026-12-20 · medgemma2-e4b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T185648Z-dd4ab2aa-summarization-summarization-1 --job summarization-summarization-1-a8cffeb2399f
```

2026-12-20 · medgemma2-e4b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T185648Z-dd4ab2aa-summarization-summarization-1 --job summarization-summarization-1-8aef1789ab83
```

2026-12-20 · medgemma2-e4b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T185037Z-c86f4bbf-summarization-summarization-1 --job summarization-summarization-1-e2f8533d3568
```

2026-12-20 · medgemma2-e4b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T185037Z-c86f4bbf-summarization-summarization-1 --job summarization-summarization-1-093918ded06a
```

2026-12-20 · kimi-vl-a3b-thinking-2506 · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T183014Z-d550cffd-summarization-summarization-1 --job summarization-summarization-1-45c21d7299d7
```

2026-12-20 · kimi-vl-a3b-thinking-2506-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T183014Z-d550cffd-summarization-summarization-1 --job summarization-summarization-1-4ba75677bcf9
```

2026-12-20 · kimi-vl-a3b-thinking-2506 · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T182606Z-f82ade81-summarization-summarization-1 --job summarization-summarization-1-46cb4851020e
```

2026-12-20 · kimi-vl-a3b-thinking-2506-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T182606Z-f82ade81-summarization-summarization-1 --job summarization-summarization-1-549e7468d157
```

2026-12-20 · kimi-vl-a3b-thinking-2506 · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T181959Z-1305418d-summarization-summarization-1 --job summarization-summarization-1-9b2d77869f72
```

2026-12-20 · kimi-vl-a3b-thinking-2506-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T181959Z-1305418d-summarization-summarization-1 --job summarization-summarization-1-93f0b0688dfc
```

2026-12-20 · kimi-vl-a3b-thinking-2506 · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T181514Z-a3761d41-summarization-summarization-1 --job summarization-summarization-1-a2f5dd6be057
```

2026-12-20 · kimi-vl-a3b-thinking-2506-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T181514Z-a3761d41-summarization-summarization-1 --job summarization-summarization-1-a0e82d17d6b2
```

2026-12-20 · summllama3.1-8b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T165244Z-75835927-summarization-summarization-1 --job summarization-summarization-1-ebf04e0b2d46
```

2026-12-20 · summllama3.1-8b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T165244Z-75835927-summarization-summarization-1 --job summarization-summarization-1-c2e158102505
```

2026-12-20 · summllama3.1-8b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T165044Z-ef1e1c25-summarization-summarization-1 --job summarization-summarization-1-3964c2d39a7f
```

2026-12-20 · summllama3.1-8b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T165044Z-ef1e1c25-summarization-summarization-1 --job summarization-summarization-1-bd06a2fd3116
```

2026-12-20 · summllama3.1-8b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T164743Z-6265886d-summarization-summarization-1 --job summarization-summarization-1-8036be2897e1
```

2026-12-20 · summllama3.1-8b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T164743Z-6265886d-summarization-summarization-1 --job summarization-summarization-1-6555d6988803
```

2026-12-20 · summllama3.1-8b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T164552Z-951b4a90-summarization-summarization-1 --job summarization-summarization-1-24ae730764ad
```

2026-12-20 · summllama3.1-8b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T164552Z-951b4a90-summarization-summarization-1 --job summarization-summarization-1-9022ca0cf257
```

2026-12-20 · dr-tulu2-4b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T163851Z-e7addf3f-summarization-summarization-1 --job summarization-summarization-1-fb38be0c58a8
```

2026-12-20 · dr-tulu2-4b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T163851Z-e7addf3f-summarization-summarization-1 --job summarization-summarization-1-ae09865cdad5
```

2026-12-20 · dr-tulu2-4b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T163531Z-3883cfa9-summarization-summarization-1 --job summarization-summarization-1-038efa0237c3
```

2026-12-20 · dr-tulu2-4b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T163531Z-3883cfa9-summarization-summarization-1 --job summarization-summarization-1-204e270f911e
```

2026-12-20 · dr-tulu2-4b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T163013Z-2f5fd775-summarization-summarization-1 --job summarization-summarization-1-b4ad37e695d5
```

2026-12-20 · dr-tulu2-4b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T163013Z-2f5fd775-summarization-summarization-1 --job summarization-summarization-1-5be3064bb0ab
```

2026-12-20 · summllama3.2-3b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T162311Z-a63337ce-summarization-summarization-1 --job summarization-summarization-1-86c5549baaa0
```

2026-12-20 · summllama3.2-3b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T162311Z-a63337ce-summarization-summarization-1 --job summarization-summarization-1-9200a1d1865b
```

2026-12-20 · summllama3.2-3b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T162133Z-96154491-summarization-summarization-1 --job summarization-summarization-1-8a6c12921b2e
```

2026-12-20 · summllama3.2-3b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T162133Z-96154491-summarization-summarization-1 --job summarization-summarization-1-4f00de80bd24
```

2026-12-20 · summllama3.2-3b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T161958Z-ce883092-summarization-summarization-1 --job summarization-summarization-1-a7c42fba99f4
```

2026-12-20 · summllama3.2-3b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T161958Z-ce883092-summarization-summarization-1 --job summarization-summarization-1-0e8b8c19771a
```

2026-12-20 · summllama3.2-3b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T161821Z-db6f82f7-summarization-summarization-1 --job summarization-summarization-1-34279eff9f4b
```

2026-12-20 · summllama3.2-3b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T161821Z-db6f82f7-summarization-summarization-1 --job summarization-summarization-1-627e50d2ac27
```

2026-12-20 · inkling-2-mini-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T160843Z-89e19adf-summarization-summarization-1 --job summarization-summarization-1-698cacb34cb9
```

2026-12-20 · inkling-2-mini-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T160843Z-89e19adf-summarization-summarization-1 --job summarization-summarization-1-27cacf5f0fc5
```

2026-12-20 · inkling-2-mini-latest · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T155726Z-7d2b5b89-summarization-summarization-1 --job summarization-summarization-1-360a0e692b41
```

2026-12-20 · inkling-2-mini-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T155726Z-7d2b5b89-summarization-summarization-1 --job summarization-summarization-1-3dfbb39b535b
```

2026-12-20 · inkling-2-mini-latest · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T154603Z-16557f24-summarization-summarization-1 --job summarization-summarization-1-5f4f5c1b5828
```

2026-12-20 · inkling-2-mini-latest-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T154603Z-16557f24-summarization-summarization-1 --job summarization-summarization-1-8be678af3890
```

2026-12-20 · inkling-2-mini-latest · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T153620Z-1e6f2929-summarization-summarization-1 --job summarization-summarization-1-5d21e0a799c6
```

2026-12-20 · inkling-2-mini-latest-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T153620Z-1e6f2929-summarization-summarization-1 --job summarization-summarization-1-44bce688c0a1
```

2026-12-20 · nemotron-3-nano-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T150902Z-9bbbc734-summarization-summarization-1 --job summarization-summarization-1-8fd37b79076d
```

2026-12-20 · nemotron-3-nano-30b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T150902Z-9bbbc734-summarization-summarization-1 --job summarization-summarization-1-618a7402ff69
```

2026-12-20 · nemotron-3-nano-30b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T145833Z-fa17b71f-summarization-summarization-1 --job summarization-summarization-1-f20b721547f1
```

2026-12-20 · nemotron-3-nano-30b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T145833Z-fa17b71f-summarization-summarization-1 --job summarization-summarization-1-89fb89f1c80b
```

2026-12-20 · nemotron-3-nano-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T144050Z-927c7606-summarization-summarization-1 --job summarization-summarization-1-fdaff086acd3
```

2026-12-20 · nemotron-3-nano-30b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T144050Z-927c7606-summarization-summarization-1 --job summarization-summarization-1-1fa81532ea26
```

2026-12-20 · nemotron-3-nano-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T142519Z-33689a7c-summarization-summarization-1 --job summarization-summarization-1-a665a37a4ad2
```

2026-12-20 · nemotron-3-nano-30b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T142519Z-33689a7c-summarization-summarization-1 --job summarization-summarization-1-f326653bbd7b
```

2026-12-20 · gpt-oss-20b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T132935Z-81081287-summarization-summarization-1 --job summarization-summarization-1-7252b2328b78
```

2026-12-20 · gpt-oss-20b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T132935Z-81081287-summarization-summarization-1 --job summarization-summarization-1-1823df842ddb
```

2026-12-20 · gpt-oss-20b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T132555Z-07274d68-summarization-summarization-1 --job summarization-summarization-1-5b58ea53e36b
```

2026-12-20 · gpt-oss-20b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T132555Z-07274d68-summarization-summarization-1 --job summarization-summarization-1-07c252ee8d9b
```

2026-12-20 · gpt-oss-20b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T132046Z-d42ced3d-summarization-summarization-1 --job summarization-summarization-1-a80c19d56541
```

2026-12-20 · gpt-oss-20b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T132046Z-d42ced3d-summarization-summarization-1 --job summarization-summarization-1-68f796dc5135
```

2026-12-20 · gpt-oss-20b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T131623Z-87aebbeb-summarization-summarization-1 --job summarization-summarization-1-dcbaa6a1bffb
```

2026-12-20 · gpt-oss-20b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261220T131623Z-87aebbeb-summarization-summarization-1 --job summarization-summarization-1-9d1b8660ddd2
```

2026-12-19 · gemma4-31b-swa-compress · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1 --job summarization-summarization-1-cfffedcae3c8
```

2026-12-19 · gemma4-31b-swa-compress-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1 --job summarization-summarization-1-920b09d658dc
```

2026-12-19 · nemotron3-33b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1 --job summarization-summarization-1-8842755d14bb
```

2026-12-19 · nemotron3-33b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1 --job summarization-summarization-1-8a7dd9ded893
```

2026-12-19 · nemotron-3.5-lightning-latest · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1 --job summarization-summarization-1-ed59a8c30508
```

2026-12-19 · nemotron-3.5-lightning-latest-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1 --job summarization-summarization-1-d1a140474ff5
```

2026-12-19 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1 --job summarization-summarization-1-7b51d95e10a5
```

2026-12-19 · gemma4-31b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1 --job summarization-summarization-1-9c1c0556f7dc
```

2026-12-19 · muse-glimmer-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T010514Z-252762e9-summarization-summarization-1 --job summarization-summarization-1-87beda8cabd6
```

2026-12-19 · llama3.1-8b · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1 --job summarization-summarization-1-7d41a087f7d1
```

2026-12-19 · llama3.1-8b-json · lmstudio

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1 --job summarization-summarization-1-dd253c032439
```

2026-12-19 · muse-glimmer-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261219T000453Z-8a4c9c32-summarization-summarization-1 --job summarization-summarization-1-667db5b62ed6
```

2026-12-18 · nemotron3-33b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1 --job summarization-summarization-1-3d09aaf966f5
```

2026-12-18 · nemotron3-33b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1 --job summarization-summarization-1-312dc4a0d22c
```

2026-12-18 · nemotron-3.5-lightning-latest · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1 --job summarization-summarization-1-4cdd0b094b8d
```

2026-12-18 · nemotron-3.5-lightning-latest-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1 --job summarization-summarization-1-0916187a843d
```

2026-12-18 · llama3.1-8b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1 --job summarization-summarization-1-8526e91d7b2c
```

2026-12-18 · llama3.1-8b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1 --job summarization-summarization-1-71af6035335e
```

2026-12-18 · gemma4-31b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1 --job summarization-summarization-1-391eac914092
```

2026-12-18 · gemma4-31b-json · koboldcpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1 --job summarization-summarization-1-1a3609edc1ac
```

2026-12-18 · muse-glimmer-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T225218Z-ba72da2b-summarization-summarization-1 --job summarization-summarization-1-1f5e8f62452a
```

2026-12-18 · muse-glimmer-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T223938Z-143f76b3-summarization-summarization-1 --job summarization-summarization-1-7d56040a78ff
```

2026-12-18 · nemotron3-33b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1 --job summarization-summarization-1-878d3f79fe92
```

2026-12-18 · nemotron3-33b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1 --job summarization-summarization-1-9e7f9f19c2a6
```

2026-12-18 · nemotron3-33b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1 --job summarization-summarization-1-bcb86c0b4520
```

2026-12-18 · nemotron3-33b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1 --job summarization-summarization-1-928c8e43c82c
```

2026-12-18 · nemotron-3.5-lightning-latest · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1 --job summarization-summarization-1-a099af39fc91
```

2026-12-18 · nemotron-3.5-lightning-latest-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1 --job summarization-summarization-1-f889e6315a44
```

2026-12-18 · nemotron-3.5-lightning-latest · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1 --job summarization-summarization-1-2bc489417784
```

2026-12-18 · nemotron-3.5-lightning-latest-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1 --job summarization-summarization-1-6c30db5f4700
```

2026-12-18 · llama3.1-8b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1 --job summarization-summarization-1-6a0ea99fb72c
```

2026-12-18 · llama3.1-8b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1 --job summarization-summarization-1-54e0f3b8e366
```

2026-12-18 · llama3.1-8b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1 --job summarization-summarization-1-96134358ca54
```

2026-12-18 · llama3.1-8b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1 --job summarization-summarization-1-347f340931c0
```

2026-12-18 · gemma4-31b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1 --job summarization-summarization-1-1a78ed272536
```

2026-12-18 · gemma4-31b-json · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1 --job summarization-summarization-1-f788e00fe367
```

2026-12-18 · gemma4-31b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1 --job summarization-summarization-1-e69615aff628
```

2026-12-18 · gemma4-31b-json · llama.cpp

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1 --job summarization-summarization-1-81e1275f8a45
```

2026-12-18 · nemotron3-33b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1 --job summarization-summarization-1-c693d1f8938e
```

2026-12-18 · nemotron3-33b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1 --job summarization-summarization-1-dcadbd47ced5
```

2026-12-18 · nemotron-3.5-lightning-latest · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1 --job summarization-summarization-1-a974d0749c90
```

2026-12-18 · nemotron-3.5-lightning-latest-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1 --job summarization-summarization-1-94cfc5610806
```

2026-12-18 · gemma4-31b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1 --job summarization-summarization-1-94e6d3310ec5
```

2026-12-18 · gemma4-31b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1 --job summarization-summarization-1-7e98cb478519
```

2026-12-18 · muse-glimmer-30b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T204848Z-82117b91-summarization-summarization-1 --job summarization-summarization-1-877d6746fbe8
```

2026-12-18 · llama3.1-8b · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1 --job summarization-summarization-1-4c8a87d7946b
```

2026-12-18 · llama3.1-8b-json · ollama

```sh
llm-eval result-inputs --input docs/results/summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1 --job summarization-summarization-1-1e42f373a5a3
```

</details>

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Task quality | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-24 | muse-glimmer-1.5-30b-effort-low · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 5.52 | 2.6 | 40.6 | [Report](../../../summarization/campaign-20261224T031940Z-4023f86c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261224T031940Z-4023f86c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261224T031940Z-4023f86c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261224T031940Z-4023f86c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261224T031940Z-4023f86c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-effort-low-json · ik_llama.cpp | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 1/4 proxy passes, 4 awaiting human review | 3.04 | 0.148 | 39.9 | [Report](../../../summarization/campaign-20261224T031940Z-4023f86c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261224T031940Z-4023f86c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261224T031940Z-4023f86c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261224T031940Z-4023f86c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261224T031940Z-4023f86c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b · koboldcpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.62 | 0.523 | not recorded | [Report](../../../summarization/campaign-20261224T015401Z-d26855f5-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261224T015401Z-d26855f5-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261224T015401Z-d26855f5-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261224T015401Z-d26855f5-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261224T015401Z-d26855f5-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-json · koboldcpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.71 | 0.523 | not recorded | [Report](../../../summarization/campaign-20261224T015401Z-d26855f5-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261224T015401Z-d26855f5-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261224T015401Z-d26855f5-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261224T015401Z-d26855f5-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261224T015401Z-d26855f5-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b · ik_llama.cpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 1/4 proxy passes, 4 awaiting human review | 17.2 | 14.2 | 40.4 | [Report](../../../summarization/campaign-20261224T013206Z-bd437804-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261224T013206Z-bd437804-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261224T013206Z-bd437804-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261224T013206Z-bd437804-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261224T013206Z-bd437804-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | muse-glimmer-1.5-30b-json · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261224T013206Z-bd437804-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261224T013206Z-bd437804-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261224T013206Z-bd437804-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261224T013206Z-bd437804-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261224T013206Z-bd437804-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-effort-low · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 5.49 | 2.59 | 41.1 | [Report](../../../summarization/campaign-20261223T213030Z-e9978a4e-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T213030Z-e9978a4e-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T213030Z-e9978a4e-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T213030Z-e9978a4e-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T213030Z-e9978a4e-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-effort-low-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 5.49 | 2.59 | 41.1 | [Report](../../../summarization/campaign-20261223T213030Z-e9978a4e-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T213030Z-e9978a4e-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T213030Z-e9978a4e-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T213030Z-e9978a4e-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T213030Z-e9978a4e-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · lmstudio | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 6/12 | 1/4 proxy passes, 4 awaiting human review | 15.4 | 12.6 | not recorded | [Report](../../../summarization/campaign-20261223T201649Z-fe164449-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T201649Z-fe164449-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T201649Z-fe164449-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T201649Z-fe164449-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T201649Z-fe164449-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · lmstudio | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 1/4 proxy passes, 4 awaiting human review | 15.4 | 12.6 | not recorded | [Report](../../../summarization/campaign-20261223T201649Z-fe164449-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T201649Z-fe164449-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T201649Z-fe164449-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T201649Z-fe164449-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T201649Z-fe164449-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 5.51 | 2.61 | 41.2 | [Report](../../../summarization/campaign-20261223T200233Z-6280ac05-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T200233Z-6280ac05-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T200233Z-6280ac05-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T200233Z-6280ac05-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T200233Z-6280ac05-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 5.5 | 2.6 | 41.2 | [Report](../../../summarization/campaign-20261223T200233Z-6280ac05-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T200233Z-6280ac05-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T200233Z-6280ac05-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T200233Z-6280ac05-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T200233Z-6280ac05-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · koboldcpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.76 | 0.523 | not recorded | [Report](../../../summarization/campaign-20261223T195107Z-9ec4300e-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T195107Z-9ec4300e-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T195107Z-9ec4300e-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T195107Z-9ec4300e-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T195107Z-9ec4300e-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · koboldcpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.84 | 0.523 | not recorded | [Report](../../../summarization/campaign-20261223T195107Z-9ec4300e-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T195107Z-9ec4300e-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T195107Z-9ec4300e-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T195107Z-9ec4300e-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T195107Z-9ec4300e-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b · llama.cpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 1/4 proxy passes, 4 awaiting human review | 16.9 | 14 | 40.8 | [Report](../../../summarization/campaign-20261223T192450Z-3baaa1ff-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T192450Z-3baaa1ff-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T192450Z-3baaa1ff-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T192450Z-3baaa1ff-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T192450Z-3baaa1ff-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | muse-glimmer-1.5-30b-json · llama.cpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 1/4 proxy passes, 4 awaiting human review | 16.9 | 14 | 40.8 | [Report](../../../summarization/campaign-20261223T192450Z-3baaa1ff-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T192450Z-3baaa1ff-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T192450Z-3baaa1ff-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T192450Z-3baaa1ff-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T192450Z-3baaa1ff-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T165536Z-8920c194-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T165536Z-8920c194-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T165536Z-8920c194-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T165536Z-8920c194-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T165536Z-8920c194-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.45 | 0.0613 | not recorded | [Report](../../../summarization/campaign-20261223T165536Z-8920c194-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T165536Z-8920c194-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T165536Z-8920c194-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T165536Z-8920c194-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T165536Z-8920c194-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T164118Z-0de2f148-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T164118Z-0de2f148-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T164118Z-0de2f148-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T164118Z-0de2f148-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T164118Z-0de2f148-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b-json · lmstudio | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 0/4 proxy passes, 4 awaiting human review | 20.2 | 15.4 | not recorded | [Report](../../../summarization/campaign-20261223T164118Z-0de2f148-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T164118Z-0de2f148-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T164118Z-0de2f148-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T164118Z-0de2f148-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T164118Z-0de2f148-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T161317Z-36b7df5a-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T161317Z-36b7df5a-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T161317Z-36b7df5a-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T161317Z-36b7df5a-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T161317Z-36b7df5a-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 34.3 | 23.2 | 12.2 | [Report](../../../summarization/campaign-20261223T161317Z-36b7df5a-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T161317Z-36b7df5a-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T161317Z-36b7df5a-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T161317Z-36b7df5a-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T161317Z-36b7df5a-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T154910Z-eec10909-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T154910Z-eec10909-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T154910Z-eec10909-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T154910Z-eec10909-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T154910Z-eec10909-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b-json · ik_llama.cpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 0/4 proxy passes, 4 awaiting human review | 14 | 9.31 | 29.6 | [Report](../../../summarization/campaign-20261223T154910Z-eec10909-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T154910Z-eec10909-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T154910Z-eec10909-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T154910Z-eec10909-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T154910Z-eec10909-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T152931Z-a6ea55c7-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T152931Z-a6ea55c7-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T152931Z-a6ea55c7-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T152931Z-a6ea55c7-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T152931Z-a6ea55c7-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | deepseek-r1-32b-json · llama.cpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 0/4 proxy passes, 4 awaiting human review | 12.8 | 8.61 | 32.1 | [Report](../../../summarization/campaign-20261223T152931Z-a6ea55c7-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T152931Z-a6ea55c7-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T152931Z-a6ea55c7-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T152931Z-a6ea55c7-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T152931Z-a6ea55c7-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T143510Z-c92d6166-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T143510Z-c92d6166-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T143510Z-c92d6166-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T143510Z-c92d6166-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T143510Z-c92d6166-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 0.946 | 0.0981 | not recorded | [Report](../../../summarization/campaign-20261223T143510Z-c92d6166-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T143510Z-c92d6166-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T143510Z-c92d6166-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T143510Z-c92d6166-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T143510Z-c92d6166-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T143100Z-3f03d1ad-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T143100Z-3f03d1ad-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T143100Z-3f03d1ad-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T143100Z-3f03d1ad-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T143100Z-3f03d1ad-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 0.969 | 0.0787 | 136 | [Report](../../../summarization/campaign-20261223T143100Z-3f03d1ad-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T143100Z-3f03d1ad-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T143100Z-3f03d1ad-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T143100Z-3f03d1ad-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T143100Z-3f03d1ad-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T142238Z-feafd03e-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T142238Z-feafd03e-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T142238Z-feafd03e-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T142238Z-feafd03e-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T142238Z-feafd03e-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 0.806 | 0.029 | 157 | [Report](../../../summarization/campaign-20261223T142238Z-feafd03e-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T142238Z-feafd03e-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T142238Z-feafd03e-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T142238Z-feafd03e-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T142238Z-feafd03e-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T141900Z-7f6d28d4-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T141900Z-7f6d28d4-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T141900Z-7f6d28d4-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T141900Z-7f6d28d4-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T141900Z-7f6d28d4-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma4-26b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 0.805 | 0.0844 | 166 | [Report](../../../summarization/campaign-20261223T141900Z-7f6d28d4-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T141900Z-7f6d28d4-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T141900Z-7f6d28d4-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T141900Z-7f6d28d4-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T141900Z-7f6d28d4-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T140505Z-a822ba0c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T140505Z-a822ba0c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T140505Z-a822ba0c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T140505Z-a822ba0c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T140505Z-a822ba0c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 1.55 | 0.102 | not recorded | [Report](../../../summarization/campaign-20261223T140505Z-a822ba0c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T140505Z-a822ba0c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T140505Z-a822ba0c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T140505Z-a822ba0c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T140505Z-a822ba0c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T140035Z-5a353a00-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T140035Z-5a353a00-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T140035Z-5a353a00-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T140035Z-5a353a00-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T140035Z-5a353a00-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 1.37 | 0.0789 | 139 | [Report](../../../summarization/campaign-20261223T140035Z-5a353a00-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T140035Z-5a353a00-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T140035Z-5a353a00-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T140035Z-5a353a00-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T140035Z-5a353a00-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T135158Z-9a27f062-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T135158Z-9a27f062-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T135158Z-9a27f062-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T135158Z-9a27f062-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T135158Z-9a27f062-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 1.37 | 0.0333 | 136 | [Report](../../../summarization/campaign-20261223T135158Z-9a27f062-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T135158Z-9a27f062-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T135158Z-9a27f062-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T135158Z-9a27f062-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T135158Z-9a27f062-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T134803Z-dd40ca17-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T134803Z-dd40ca17-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T134803Z-dd40ca17-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T134803Z-dd40ca17-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T134803Z-dd40ca17-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-26b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 1.36 | 0.0872 | 143 | [Report](../../../summarization/campaign-20261223T134803Z-dd40ca17-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T134803Z-dd40ca17-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T134803Z-dd40ca17-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T134803Z-dd40ca17-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T134803Z-dd40ca17-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.34 | 0.101 | not recorded | [Report](../../../summarization/campaign-20261223T133201Z-14b042ec-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T133201Z-14b042ec-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T133201Z-14b042ec-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T133201Z-14b042ec-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T133201Z-14b042ec-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.34 | 0.104 | not recorded | [Report](../../../summarization/campaign-20261223T133201Z-14b042ec-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T133201Z-14b042ec-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T133201Z-14b042ec-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T133201Z-14b042ec-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T133201Z-14b042ec-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.28 | 0.0932 | 38.2 | [Report](../../../summarization/campaign-20261223T132511Z-75c6e088-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T132511Z-75c6e088-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T132511Z-75c6e088-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T132511Z-75c6e088-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T132511Z-75c6e088-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.28 | 0.0945 | 38.1 | [Report](../../../summarization/campaign-20261223T132511Z-75c6e088-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T132511Z-75c6e088-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T132511Z-75c6e088-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T132511Z-75c6e088-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T132511Z-75c6e088-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.43 | 0.141 | 37.5 | [Report](../../../summarization/campaign-20261223T131426Z-d8597459-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T131426Z-d8597459-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T131426Z-d8597459-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T131426Z-d8597459-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T131426Z-d8597459-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.38 | 0.14 | 37.4 | [Report](../../../summarization/campaign-20261223T131426Z-d8597459-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T131426Z-d8597459-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T131426Z-d8597459-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T131426Z-d8597459-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T131426Z-d8597459-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.28 | 0.0928 | 38 | [Report](../../../summarization/campaign-20261223T130743Z-a8059a4a-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T130743Z-a8059a4a-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T130743Z-a8059a4a-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T130743Z-a8059a4a-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T130743Z-a8059a4a-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | qwen3.8-27b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.28 | 0.096 | 38.1 | [Report](../../../summarization/campaign-20261223T130743Z-a8059a4a-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T130743Z-a8059a4a-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T130743Z-a8059a4a-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T130743Z-a8059a4a-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T130743Z-a8059a4a-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T124428Z-6898a110-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T124428Z-6898a110-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T124428Z-6898a110-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T124428Z-6898a110-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T124428Z-6898a110-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 4.31 | 0.228 | not recorded | [Report](../../../summarization/campaign-20261223T124428Z-6898a110-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T124428Z-6898a110-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T124428Z-6898a110-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T124428Z-6898a110-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T124428Z-6898a110-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T123727Z-c2a3dbd2-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T123727Z-c2a3dbd2-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T123727Z-c2a3dbd2-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T123727Z-c2a3dbd2-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T123727Z-c2a3dbd2-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.86 | 0.151 | 36.9 | [Report](../../../summarization/campaign-20261223T123727Z-c2a3dbd2-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T123727Z-c2a3dbd2-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T123727Z-c2a3dbd2-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T123727Z-c2a3dbd2-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T123727Z-c2a3dbd2-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T121853Z-57c998d5-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T121853Z-57c998d5-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T121853Z-57c998d5-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T121853Z-57c998d5-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T121853Z-57c998d5-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 18.6 | 0.539 | 7.78 | [Report](../../../summarization/campaign-20261223T121853Z-57c998d5-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T121853Z-57c998d5-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T121853Z-57c998d5-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T121853Z-57c998d5-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T121853Z-57c998d5-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T121221Z-94570d1c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T121221Z-94570d1c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T121221Z-94570d1c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T121221Z-94570d1c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T121221Z-94570d1c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | gemma3-27b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 4.24 | 0.216 | 36.8 | [Report](../../../summarization/campaign-20261223T121221Z-94570d1c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T121221Z-94570d1c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T121221Z-94570d1c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T121221Z-94570d1c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T121221Z-94570d1c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T114314Z-2d77c720-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T114314Z-2d77c720-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T114314Z-2d77c720-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T114314Z-2d77c720-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T114314Z-2d77c720-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.82 | 0.0937 | not recorded | [Report](../../../summarization/campaign-20261223T114314Z-2d77c720-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T114314Z-2d77c720-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T114314Z-2d77c720-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T114314Z-2d77c720-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T114314Z-2d77c720-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T113709Z-1a9d6bdd-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T113709Z-1a9d6bdd-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T113709Z-1a9d6bdd-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T113709Z-1a9d6bdd-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T113709Z-1a9d6bdd-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.27 | 0.0342 | 45.4 | [Report](../../../summarization/campaign-20261223T113709Z-1a9d6bdd-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T113709Z-1a9d6bdd-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T113709Z-1a9d6bdd-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T113709Z-1a9d6bdd-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T113709Z-1a9d6bdd-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T112728Z-d934eedb-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T112728Z-d934eedb-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T112728Z-d934eedb-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T112728Z-d934eedb-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T112728Z-d934eedb-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.88 | 0.0919 | 44.7 | [Report](../../../summarization/campaign-20261223T112728Z-d934eedb-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T112728Z-d934eedb-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T112728Z-d934eedb-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T112728Z-d934eedb-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T112728Z-d934eedb-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T112131Z-21d2a42e-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T112131Z-21d2a42e-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T112131Z-21d2a42e-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T112131Z-21d2a42e-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T112131Z-21d2a42e-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | mistral-small3.1-24b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.98 | 0.0924 | 44.2 | [Report](../../../summarization/campaign-20261223T112131Z-21d2a42e-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T112131Z-21d2a42e-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T112131Z-21d2a42e-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T112131Z-21d2a42e-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T112131Z-21d2a42e-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T110510Z-cf103437-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T110510Z-cf103437-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T110510Z-cf103437-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T110510Z-cf103437-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T110510Z-cf103437-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 2.1 | 0.0482 | 89.7 | [Report](../../../summarization/campaign-20261223T110510Z-cf103437-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T110510Z-cf103437-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T110510Z-cf103437-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T110510Z-cf103437-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T110510Z-cf103437-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261223T105944Z-0238ef60-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T105944Z-0238ef60-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T105944Z-0238ef60-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T105944Z-0238ef60-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T105944Z-0238ef60-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-23 | medgemma2-e4b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.35 | 0.0537 | 142 | [Report](../../../summarization/campaign-20261223T105944Z-0238ef60-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261223T105944Z-0238ef60-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261223T105944Z-0238ef60-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261223T105944Z-0238ef60-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261223T105944Z-0238ef60-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.39 | 0.669 | not recorded | [Report](../../../summarization/campaign-20261220T201836Z-e155b8a6-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T201836Z-e155b8a6-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T201836Z-e155b8a6-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T201836Z-e155b8a6-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T201836Z-e155b8a6-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.25 | 0.548 | not recorded | [Report](../../../summarization/campaign-20261220T201836Z-e155b8a6-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T201836Z-e155b8a6-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T201836Z-e155b8a6-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T201836Z-e155b8a6-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T201836Z-e155b8a6-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.02 | 0.408 | 204 | [Report](../../../summarization/campaign-20261220T201455Z-f875afcc-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T201455Z-f875afcc-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T201455Z-f875afcc-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T201455Z-f875afcc-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T201455Z-f875afcc-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.938 | 0.31 | 202 | [Report](../../../summarization/campaign-20261220T201455Z-f875afcc-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T201455Z-f875afcc-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T201455Z-f875afcc-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T201455Z-f875afcc-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T201455Z-f875afcc-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 2/4 proxy passes, 4 awaiting human review | 0.657 | 0.013 | 181 | [Report](../../../summarization/campaign-20261220T201132Z-04c63987-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T201132Z-04c63987-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T201132Z-04c63987-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T201132Z-04c63987-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T201132Z-04c63987-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 2/4 proxy passes, 4 awaiting human review | 0.623 | 0.0126 | 191 | [Report](../../../summarization/campaign-20261220T201132Z-04c63987-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T201132Z-04c63987-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T201132Z-04c63987-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T201132Z-04c63987-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T201132Z-04c63987-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.972 | 0.406 | 203 | [Report](../../../summarization/campaign-20261220T200853Z-3efb2fe1-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T200853Z-3efb2fe1-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T200853Z-3efb2fe1-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T200853Z-3efb2fe1-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T200853Z-3efb2fe1-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | laguna-xs-2.1-latest-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.838 | 0.263 | 206 | [Report](../../../summarization/campaign-20261220T200853Z-3efb2fe1-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T200853Z-3efb2fe1-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T200853Z-3efb2fe1-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T200853Z-3efb2fe1-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T200853Z-3efb2fe1-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261220T194922Z-27e57181-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T194922Z-27e57181-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T194922Z-27e57181-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T194922Z-27e57181-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T194922Z-27e57181-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.64 | 0.0359 | not recorded | [Report](../../../summarization/campaign-20261220T194922Z-27e57181-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T194922Z-27e57181-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T194922Z-27e57181-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T194922Z-27e57181-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T194922Z-27e57181-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261220T194057Z-bf8822d9-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T194057Z-bf8822d9-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T194057Z-bf8822d9-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T194057Z-bf8822d9-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T194057Z-bf8822d9-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.85 | 0.036 | 60.6 | [Report](../../../summarization/campaign-20261220T194057Z-bf8822d9-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T194057Z-bf8822d9-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T194057Z-bf8822d9-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T194057Z-bf8822d9-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T194057Z-bf8822d9-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261220T192836Z-7d1f3ede-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T192836Z-7d1f3ede-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T192836Z-7d1f3ede-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T192836Z-7d1f3ede-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T192836Z-7d1f3ede-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.79 | 0.0306 | 62.2 | [Report](../../../summarization/campaign-20261220T192836Z-7d1f3ede-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T192836Z-7d1f3ede-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T192836Z-7d1f3ede-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T192836Z-7d1f3ede-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T192836Z-7d1f3ede-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261220T192116Z-0b116cbf-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T192116Z-0b116cbf-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T192116Z-0b116cbf-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T192116Z-0b116cbf-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T192116Z-0b116cbf-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | phi4-reasoning-plus-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.61 | 0.0303 | 69.2 | [Report](../../../summarization/campaign-20261220T192116Z-0b116cbf-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T192116Z-0b116cbf-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T192116Z-0b116cbf-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T192116Z-0b116cbf-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T192116Z-0b116cbf-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261220T185648Z-dd4ab2aa-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T185648Z-dd4ab2aa-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T185648Z-dd4ab2aa-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T185648Z-dd4ab2aa-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T185648Z-dd4ab2aa-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.9 | 0.496 | not recorded | [Report](../../../summarization/campaign-20261220T185648Z-dd4ab2aa-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T185648Z-dd4ab2aa-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T185648Z-dd4ab2aa-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T185648Z-dd4ab2aa-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T185648Z-dd4ab2aa-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261220T185037Z-c86f4bbf-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T185037Z-c86f4bbf-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T185037Z-c86f4bbf-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T185037Z-c86f4bbf-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T185037Z-c86f4bbf-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | medgemma2-e4b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.32 | 0.0462 | 143 | [Report](../../../summarization/campaign-20261220T185037Z-c86f4bbf-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T185037Z-c86f4bbf-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T185037Z-c86f4bbf-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T185037Z-c86f4bbf-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T185037Z-c86f4bbf-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506 · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261220T183014Z-d550cffd-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T183014Z-d550cffd-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T183014Z-d550cffd-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T183014Z-d550cffd-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T183014Z-d550cffd-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.759 | 0.0575 | not recorded | [Report](../../../summarization/campaign-20261220T183014Z-d550cffd-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T183014Z-d550cffd-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T183014Z-d550cffd-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T183014Z-d550cffd-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T183014Z-d550cffd-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506 · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261220T182606Z-f82ade81-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T182606Z-f82ade81-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T182606Z-f82ade81-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T182606Z-f82ade81-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T182606Z-f82ade81-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.652 | 0.051 | 228 | [Report](../../../summarization/campaign-20261220T182606Z-f82ade81-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T182606Z-f82ade81-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T182606Z-f82ade81-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T182606Z-f82ade81-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T182606Z-f82ade81-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506 · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261220T181959Z-1305418d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T181959Z-1305418d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T181959Z-1305418d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T181959Z-1305418d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T181959Z-1305418d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.692 | 0.0247 | 207 | [Report](../../../summarization/campaign-20261220T181959Z-1305418d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T181959Z-1305418d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T181959Z-1305418d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T181959Z-1305418d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T181959Z-1305418d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506 · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261220T181514Z-a3761d41-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T181514Z-a3761d41-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T181514Z-a3761d41-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T181514Z-a3761d41-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T181514Z-a3761d41-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | kimi-vl-a3b-thinking-2506-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.623 | 0.0287 | 236 | [Report](../../../summarization/campaign-20261220T181514Z-a3761d41-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T181514Z-a3761d41-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T181514Z-a3761d41-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T181514Z-a3761d41-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T181514Z-a3761d41-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.1-8b · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261220T165244Z-75835927-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T165244Z-75835927-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T165244Z-75835927-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T165244Z-75835927-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T165244Z-75835927-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.1-8b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.03 | 0.014 | not recorded | [Report](../../../summarization/campaign-20261220T165244Z-75835927-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T165244Z-75835927-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T165244Z-75835927-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T165244Z-75835927-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T165244Z-75835927-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.1-8b · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261220T165044Z-ef1e1c25-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T165044Z-ef1e1c25-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T165044Z-ef1e1c25-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T165044Z-ef1e1c25-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T165044Z-ef1e1c25-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.1-8b-json · ollama | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 1/4 proxy passes, 4 awaiting human review | 0.334 | 0.0117 | 125 | [Report](../../../summarization/campaign-20261220T165044Z-ef1e1c25-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T165044Z-ef1e1c25-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T165044Z-ef1e1c25-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T165044Z-ef1e1c25-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T165044Z-ef1e1c25-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.1-8b · ik_llama.cpp | evaluate · failed (3 failed warmups) | 4 tasks × 3 measured attempts | 3/12 | 0/4 proxy passes, 4 awaiting human review | 1.02 | 0.0116 | 124 | [Report](../../../summarization/campaign-20261220T164743Z-6265886d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T164743Z-6265886d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T164743Z-6265886d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T164743Z-6265886d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T164743Z-6265886d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.1-8b-json · ik_llama.cpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 1/4 proxy passes, 4 awaiting human review | 0.35 | 0.0123 | 120 | [Report](../../../summarization/campaign-20261220T164743Z-6265886d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T164743Z-6265886d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T164743Z-6265886d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T164743Z-6265886d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T164743Z-6265886d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.1-8b · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 3/12 | 0/4 proxy passes, 4 awaiting human review | 0.999 | 0.00923 | 126 | [Report](../../../summarization/campaign-20261220T164552Z-951b4a90-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T164552Z-951b4a90-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T164552Z-951b4a90-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T164552Z-951b4a90-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T164552Z-951b4a90-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.1-8b-json · llama.cpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 1/4 proxy passes, 4 awaiting human review | 0.339 | 0.00958 | 124 | [Report](../../../summarization/campaign-20261220T164552Z-951b4a90-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T164552Z-951b4a90-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T164552Z-951b4a90-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T164552Z-951b4a90-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T164552Z-951b4a90-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261220T163851Z-e7addf3f-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T163851Z-e7addf3f-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T163851Z-e7addf3f-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T163851Z-e7addf3f-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T163851Z-e7addf3f-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.17 | 0.359 | not recorded | [Report](../../../summarization/campaign-20261220T163851Z-e7addf3f-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T163851Z-e7addf3f-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T163851Z-e7addf3f-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T163851Z-e7addf3f-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T163851Z-e7addf3f-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261220T163531Z-3883cfa9-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T163531Z-3883cfa9-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T163531Z-3883cfa9-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T163531Z-3883cfa9-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T163531Z-3883cfa9-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.933 | 0.0969 | 174 | [Report](../../../summarization/campaign-20261220T163531Z-3883cfa9-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T163531Z-3883cfa9-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T163531Z-3883cfa9-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T163531Z-3883cfa9-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T163531Z-3883cfa9-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261220T163013Z-2f5fd775-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T163013Z-2f5fd775-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T163013Z-2f5fd775-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T163013Z-2f5fd775-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T163013Z-2f5fd775-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | dr-tulu2-4b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.872 | 0.0795 | 176 | [Report](../../../summarization/campaign-20261220T163013Z-2f5fd775-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T163013Z-2f5fd775-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T163013Z-2f5fd775-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T163013Z-2f5fd775-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T163013Z-2f5fd775-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.2-3b · lmstudio | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 3/12 | 0/4 proxy passes, 4 awaiting human review | 0.533 | 0.00976 | not recorded | [Report](../../../summarization/campaign-20261220T162311Z-a63337ce-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T162311Z-a63337ce-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T162311Z-a63337ce-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T162311Z-a63337ce-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T162311Z-a63337ce-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.2-3b-json · lmstudio | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 0/4 proxy passes, 4 awaiting human review | 0.651 | 0.00977 | not recorded | [Report](../../../summarization/campaign-20261220T162311Z-a63337ce-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T162311Z-a63337ce-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T162311Z-a63337ce-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T162311Z-a63337ce-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T162311Z-a63337ce-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.2-3b · ollama | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 0/4 proxy passes, 4 awaiting human review | 0.566 | 0.00703 | 249 | [Report](../../../summarization/campaign-20261220T162133Z-96154491-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T162133Z-96154491-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T162133Z-96154491-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T162133Z-96154491-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T162133Z-96154491-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.2-3b-json · ollama | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 0/4 proxy passes, 4 awaiting human review | 0.569 | 0.00725 | 246 | [Report](../../../summarization/campaign-20261220T162133Z-96154491-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T162133Z-96154491-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T162133Z-96154491-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T162133Z-96154491-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T162133Z-96154491-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.2-3b · ik_llama.cpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 6/12 | 0/4 proxy passes, 4 awaiting human review | 0.547 | 0.00753 | 258 | [Report](../../../summarization/campaign-20261220T161958Z-ce883092-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T161958Z-ce883092-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T161958Z-ce883092-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T161958Z-ce883092-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T161958Z-ce883092-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.2-3b-json · ik_llama.cpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 6/12 | 0/4 proxy passes, 4 awaiting human review | 0.564 | 0.00783 | 253 | [Report](../../../summarization/campaign-20261220T161958Z-ce883092-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T161958Z-ce883092-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T161958Z-ce883092-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T161958Z-ce883092-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T161958Z-ce883092-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.2-3b · llama.cpp | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 0/4 proxy passes, 4 awaiting human review | 0.604 | 0.00533 | 250 | [Report](../../../summarization/campaign-20261220T161821Z-db6f82f7-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T161821Z-db6f82f7-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T161821Z-db6f82f7-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T161821Z-db6f82f7-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T161821Z-db6f82f7-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | summllama3.2-3b-json · llama.cpp | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 0/4 proxy passes, 4 awaiting human review | 0.6 | 0.00536 | 255 | [Report](../../../summarization/campaign-20261220T161821Z-db6f82f7-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T161821Z-db6f82f7-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T161821Z-db6f82f7-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T161821Z-db6f82f7-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T161821Z-db6f82f7-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 5.93 | 4.2 | not recorded | [Report](../../../summarization/campaign-20261220T160843Z-89e19adf-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T160843Z-89e19adf-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T160843Z-89e19adf-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T160843Z-89e19adf-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T160843Z-89e19adf-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 5.72 | 4.01 | not recorded | [Report](../../../summarization/campaign-20261220T160843Z-89e19adf-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T160843Z-89e19adf-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T160843Z-89e19adf-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T160843Z-89e19adf-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T160843Z-89e19adf-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 5.22 | 3.49 | 96.3 | [Report](../../../summarization/campaign-20261220T155726Z-7d2b5b89-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T155726Z-7d2b5b89-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T155726Z-7d2b5b89-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T155726Z-7d2b5b89-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T155726Z-7d2b5b89-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261220T155726Z-7d2b5b89-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T155726Z-7d2b5b89-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T155726Z-7d2b5b89-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T155726Z-7d2b5b89-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T155726Z-7d2b5b89-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 6.78 | 4.76 | 84.1 | [Report](../../../summarization/campaign-20261220T154603Z-16557f24-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T154603Z-16557f24-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T154603Z-16557f24-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T154603Z-16557f24-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T154603Z-16557f24-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 6.94 | 4.8 | 82.2 | [Report](../../../summarization/campaign-20261220T154603Z-16557f24-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T154603Z-16557f24-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T154603Z-16557f24-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T154603Z-16557f24-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T154603Z-16557f24-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 6.02 | 4.4 | 97.8 | [Report](../../../summarization/campaign-20261220T153620Z-1e6f2929-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T153620Z-1e6f2929-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T153620Z-1e6f2929-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T153620Z-1e6f2929-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T153620Z-1e6f2929-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | inkling-2-mini-latest-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 5.99 | 4.38 | 98 | [Report](../../../summarization/campaign-20261220T153620Z-1e6f2929-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T153620Z-1e6f2929-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T153620Z-1e6f2929-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T153620Z-1e6f2929-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T153620Z-1e6f2929-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 6.52 | 0.129 | not recorded | [Report](../../../summarization/campaign-20261220T150902Z-9bbbc734-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T150902Z-9bbbc734-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T150902Z-9bbbc734-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T150902Z-9bbbc734-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T150902Z-9bbbc734-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 6.44 | 0.127 | not recorded | [Report](../../../summarization/campaign-20261220T150902Z-9bbbc734-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T150902Z-9bbbc734-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T150902Z-9bbbc734-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T150902Z-9bbbc734-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T150902Z-9bbbc734-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 9.58 | 0.0938 | 16.5 | [Report](../../../summarization/campaign-20261220T145833Z-fa17b71f-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T145833Z-fa17b71f-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T145833Z-fa17b71f-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T145833Z-fa17b71f-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T145833Z-fa17b71f-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 9.54 | 0.0842 | 16.1 | [Report](../../../summarization/campaign-20261220T145833Z-fa17b71f-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T145833Z-fa17b71f-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T145833Z-fa17b71f-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T145833Z-fa17b71f-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T145833Z-fa17b71f-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 20.6 | 0.319 | 7.1 | [Report](../../../summarization/campaign-20261220T144050Z-927c7606-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T144050Z-927c7606-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T144050Z-927c7606-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T144050Z-927c7606-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T144050Z-927c7606-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 20.8 | 0.321 | 6.88 | [Report](../../../summarization/campaign-20261220T144050Z-927c7606-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T144050Z-927c7606-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T144050Z-927c7606-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T144050Z-927c7606-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T144050Z-927c7606-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 11.8 | 0.183 | 13.3 | [Report](../../../summarization/campaign-20261220T142519Z-33689a7c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T142519Z-33689a7c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T142519Z-33689a7c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T142519Z-33689a7c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T142519Z-33689a7c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | nemotron-3-nano-30b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 12.2 | 0.189 | 12.8 | [Report](../../../summarization/campaign-20261220T142519Z-33689a7c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T142519Z-33689a7c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T142519Z-33689a7c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T142519Z-33689a7c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T142519Z-33689a7c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b · lmstudio | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.39 | 2.8 | not recorded | [Report](../../../summarization/campaign-20261220T132935Z-81081287-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T132935Z-81081287-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T132935Z-81081287-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T132935Z-81081287-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T132935Z-81081287-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.5 | 2.92 | not recorded | [Report](../../../summarization/campaign-20261220T132935Z-81081287-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T132935Z-81081287-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T132935Z-81081287-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T132935Z-81081287-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T132935Z-81081287-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.65 | 0.0926 | 193 | [Report](../../../summarization/campaign-20261220T132555Z-07274d68-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T132555Z-07274d68-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T132555Z-07274d68-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T132555Z-07274d68-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T132555Z-07274d68-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.649 | 0.102 | 193 | [Report](../../../summarization/campaign-20261220T132555Z-07274d68-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T132555Z-07274d68-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T132555Z-07274d68-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T132555Z-07274d68-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T132555Z-07274d68-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.2 | 2.7 | 198 | [Report](../../../summarization/campaign-20261220T132046Z-d42ced3d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T132046Z-d42ced3d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T132046Z-d42ced3d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T132046Z-d42ced3d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T132046Z-d42ced3d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 3.25 | 2.73 | 194 | [Report](../../../summarization/campaign-20261220T132046Z-d42ced3d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T132046Z-d42ced3d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T132046Z-d42ced3d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T132046Z-d42ced3d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T132046Z-d42ced3d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b · llama.cpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.06 | 2.51 | 192 | [Report](../../../summarization/campaign-20261220T131623Z-87aebbeb-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T131623Z-87aebbeb-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T131623Z-87aebbeb-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T131623Z-87aebbeb-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T131623Z-87aebbeb-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-20 | gpt-oss-20b-json · llama.cpp | evaluate · failed | 4 tasks × 3 measured attempts | 11/12 | 0/4 proxy passes, 4 awaiting human review | 3.07 | 2.61 | 192 | [Report](../../../summarization/campaign-20261220T131623Z-87aebbeb-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261220T131623Z-87aebbeb-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261220T131623Z-87aebbeb-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261220T131623Z-87aebbeb-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261220T131623Z-87aebbeb-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b-swa-compress · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b-swa-compress-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 4.44 | 0.35 | 29.6 | [Report](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T014500Z-f2894762-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron3-33b · lmstudio | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 1/4 proxy passes, 4 awaiting human review | 0.682 | 0.0478 | not recorded | [Report](../../../summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron3-33b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.679 | 0.0485 | not recorded | [Report](../../../summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T011632Z-f89e8464-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron-3.5-lightning-latest · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.687 | 0.0393 | not recorded | [Report](../../../summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | nemotron-3.5-lightning-latest-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.685 | 0.0388 | not recorded | [Report](../../../summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T011502Z-844d5b9d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-31b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 4.1 | 0.303 | not recorded | [Report](../../../summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T011141Z-8746a485-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b · lmstudio | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 1/4 proxy passes, 4 awaiting human review | 18.7 | 15.7 | not recorded | [Report](../../../summarization/campaign-20261219T010514Z-252762e9-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T010514Z-252762e9-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T010514Z-252762e9-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T010514Z-252762e9-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T010514Z-252762e9-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | llama3.1-8b · lmstudio | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | llama3.1-8b-json · lmstudio | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.01 | 0.0132 | not recorded | [Report](../../../summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T010335Z-117c2c19-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b · koboldcpp | evaluate · failed (3 failed warmups) | 4 tasks × 3 measured attempts | 3/12 | 0/4 proxy passes, 4 awaiting human review | 3.29 | 0.523 | not recorded | [Report](../../../summarization/campaign-20261219T000453Z-8a4c9c32-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261219T000453Z-8a4c9c32-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261219T000453Z-8a4c9c32-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261219T000453Z-8a4c9c32-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261219T000453Z-8a4c9c32-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · koboldcpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 1/4 proxy passes, 4 awaiting human review | 5.5 | 4.23 | not recorded | [Report](../../../summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · koboldcpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.54 | 0.523 | not recorded | [Report](../../../summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T232446Z-e7e484d8-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · koboldcpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.33 | 0.523 | not recorded | [Report](../../../summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · koboldcpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.4 | 0.523 | not recorded | [Report](../../../summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T232013Z-02dc2c64-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · koboldcpp | evaluate · failed (3 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · koboldcpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1 | 0.523 | not recorded | [Report](../../../summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T231610Z-eb5c798d-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · koboldcpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · koboldcpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 4.4 | 0.523 | not recorded | [Report](../../../summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T230904Z-931ad0b0-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261218T225218Z-ba72da2b-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T225218Z-ba72da2b-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T225218Z-ba72da2b-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T225218Z-ba72da2b-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T225218Z-ba72da2b-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · llama.cpp | evaluate · failed (3 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 1/4 proxy passes, 4 awaiting human review | 18.2 | 15.2 | 38.1 | [Report](../../../summarization/campaign-20261218T223938Z-143f76b3-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T223938Z-143f76b3-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T223938Z-143f76b3-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T223938Z-143f76b3-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T223938Z-143f76b3-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · ik_llama.cpp | evaluate · failed (1 failed warmup) | 4 tasks × 3 measured attempts | 9/12 | 1/4 proxy passes, 4 awaiting human review | 1.26 | 0.15 | 110 | [Report](../../../summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.27 | 0.149 | 110 | [Report](../../../summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T223331Z-5e4457e5-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · llama.cpp | evaluate · failed (2 failed warmups) | 4 tasks × 3 measured attempts | 6/12 | 1/4 proxy passes, 4 awaiting human review | 0.641 | 0.0423 | 205 | [Report](../../../summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.647 | 0.0487 | 203 | [Report](../../../summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T223013Z-372f2263-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.17 | 0.0755 | 111 | [Report](../../../summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.16 | 0.0752 | 111 | [Report](../../../summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T222732Z-473e8266-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.64 | 0.034 | 206 | [Report](../../../summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.645 | 0.0335 | 205 | [Report](../../../summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T222525Z-2c8596d1-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · ik_llama.cpp | evaluate · failed (3 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1.02 | 0.0123 | 123 | [Report](../../../summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T222251Z-7ef97cfe-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 1 | 0.00948 | 125 | [Report](../../../summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T222033Z-b569e700-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · ik_llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · ik_llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 22.6 | 0.715 | 5.55 | [Report](../../../summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T220222Z-59e970c5-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · llama.cpp | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · llama.cpp | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 4.01 | 0.29 | 32.5 | [Report](../../../summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T215014Z-bde61de1-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 5.14 | 0.0789 | 25.8 | [Report](../../../summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron3-33b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 6.91 | 0.0856 | 20.6 | [Report](../../../summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T213953Z-b5306645-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 2.72 | 0.0479 | 46.3 | [Report](../../../summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | nemotron-3.5-lightning-latest-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 3.16 | 0.0498 | 39.3 | [Report](../../../summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T212238Z-a0a4e026-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b · ollama | evaluate · failed (4 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | gemma4-31b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 0/4 proxy passes, 4 awaiting human review | 3.88 | 0.216 | 32.6 | [Report](../../../summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T210757Z-0fa777da-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | muse-glimmer-30b · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 9.33 | 5.57 | 38.3 | [Report](../../../summarization/campaign-20261218T204848Z-82117b91-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T204848Z-82117b91-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T204848Z-82117b91-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T204848Z-82117b91-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T204848Z-82117b91-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b · ollama | evaluate · failed (3 failed warmups) | 4 tasks × 3 measured attempts | 0/12 | 0/4 proxy passes, 4 awaiting human review | not recorded | not recorded | not recorded | [Report](../../../summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1/raw/measurements.jsonl.gz) |
| 2026-12-18 | llama3.1-8b-json · ollama | evaluate · succeeded | 4 tasks × 3 measured attempts | 12/12 | 1/4 proxy passes, 4 awaiting human review | 0.632 | 0.0134 | 126 | [Report](../../../summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1/README.md) · [Config](../../../summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1/resolved-config.json) · [Manifest](../../../summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1/manifest.json) · [CSV](../../../summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1/summary.csv) · [Raw](../../../summarization/campaign-20261218T203427Z-cbfe490c-summarization-summarization-1/raw/measurements.jsonl.gz) |
