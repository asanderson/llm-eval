# model-offloading on raider-windows

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-12-05 · glm45-air on koboldcpp. 9 tasks × 3 measured attempts. 27/27 requests completed and 9/27 checks passed.

The median time until text appeared was 21.9 s. The observed prompts used 20–44 tokens and the outputs used 89–1178 tokens. The deterministic checks cover the short answers in this workload.

Requested context 4096 tokens, output cap 2048 tokens. Requested GPU layers 18, GPU share not recorded. Observed placement: layer placement unknown.

[Report](../../../model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/resolved-config.json) · [CSV](../../../model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/raw/measurements.jsonl.gz)

## Matched model comparisons

A group changes the model package within one publication on one hardware configuration and runtime. The suite hashes, exact prompts, measured repetitions, scorer code and recorded request settings must match. The package includes its tokenizer and template. Failed jobs and runs with incomplete controls remain in the run history.

No two successful model packages have complete matching controls in these bundles.

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](model-offloading.json).

For the newest listed job (glm45-air-koboldcpp) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1 --job offload-model-offloading-1-dce5411f982c
```

<details><summary>Copy the input command for another job</summary>

2026-12-05 · glm45-air · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1 --job offload-model-offloading-1-1bf6aee4763f
```

2026-12-05 · glm45-air · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1 --job offload-model-offloading-1-c0b9eb6e4e0e
```

2026-12-05 · qwen35-122b-moe · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1 --job offload-model-offloading-1-2ca5ded77df1
```

2026-12-05 · qwen35-122b-moe · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1 --job offload-model-offloading-1-02b8e8db0a72
```

2026-12-05 · qwen35-122b-moe · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1 --job offload-model-offloading-1-d1e240148b2f
```

2026-12-05 · gpt-oss-120b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1 --job offload-model-offloading-1-6cf98a937665
```

2026-12-05 · gpt-oss-120b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1 --job offload-model-offloading-1-28d96b9a8665
```

2026-12-05 · gpt-oss-120b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1 --job offload-model-offloading-1-24cd3302ecb9
```

2026-12-04 · qwen4-35b-moe · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1 --job offload-model-offloading-1-d9cdcd4bc318
```

2026-12-04 · qwen4-35b-moe · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1 --job offload-model-offloading-1-13f18504a3fa
```

2026-12-04 · qwen4-35b-moe · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1 --job offload-model-offloading-1-f8423907224f
```

2026-12-04 · muse-glimmer-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1 --job offload-model-offloading-1-1cdda96dd020
```

2026-12-04 · muse-glimmer-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1 --job offload-model-offloading-1-8b6c78ec4977
```

2026-12-04 · muse-glimmer-30b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1 --job offload-model-offloading-1-644ff6254d23
```

2026-12-04 · inkling2-mini-26b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1 --job offload-model-offloading-1-8ae344a3999b
```

2026-12-04 · inkling2-mini-26b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1 --job offload-model-offloading-1-43d615bb4763
```

2026-12-04 · inkling2-mini-26b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1 --job offload-model-offloading-1-0846483be630
```

2026-12-04 · medgemma2-26b-moe · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1 --job offload-model-offloading-1-c552cf9ecb5f
```

2026-12-04 · medgemma2-26b-moe · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1 --job offload-model-offloading-1-678e365a89fa
```

2026-12-04 · medgemma2-26b-moe · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1 --job offload-model-offloading-1-84fd8f928b2a
```

2026-11-16 · nemotron-super-49b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1 --job offload-model-offloading-1-e10f80682fcb
```

2026-11-16 · nemotron-super-49b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1 --job offload-model-offloading-1-39784eb03258
```

2026-11-16 · nemotron-super-49b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1 --job offload-model-offloading-1-f8f3b4e3e15b
```

2026-11-16 · phi4-reasoning-plus · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1 --job offload-model-offloading-1-daebf80475d1
```

2026-11-16 · phi4-reasoning-plus · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1 --job offload-model-offloading-1-dbb471ed01d8
```

2026-11-16 · phi4-reasoning-plus · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1 --job offload-model-offloading-1-7f239688f788
```

2026-11-16 · kimi-dev-72b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1 --job offload-model-offloading-1-7274223fc38b
```

2026-11-16 · kimi-dev-72b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1 --job offload-model-offloading-1-d23d1c519653
```

2026-11-16 · kimi-dev-72b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1 --job offload-model-offloading-1-d5ee683b6c7c
```

2026-11-16 · deepseek-r1-70b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1 --job offload-model-offloading-1-0bb8048f47a6
```

2026-11-16 · deepseek-r1-70b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1 --job offload-model-offloading-1-f3eeb54d9350
```

2026-11-16 · deepseek-r1-70b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1 --job offload-model-offloading-1-7a0671b05227
```

2026-11-15 · deepseek-r1-32b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1 --job offload-model-offloading-1-f98a74d7c1d6
```

2026-11-15 · deepseek-r1-32b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1 --job offload-model-offloading-1-8cd707175ee0
```

2026-11-15 · deepseek-r1-32b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1 --job offload-model-offloading-1-a5f32470b1c5
```

2026-11-15 · qwen38-27b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1 --job offload-model-offloading-1-a9c9aeebbc4d
```

2026-11-15 · qwen38-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1 --job offload-model-offloading-1-fac3127225ae
```

2026-11-15 · qwen38-27b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1 --job offload-model-offloading-1-e1feb0ce918f
```

2026-11-15 · llama3-70b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1 --job offload-model-offloading-1-c2e750a5613c
```

2026-11-15 · llama3-70b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1 --job offload-model-offloading-1-efa5ea7463d1
```

2026-11-15 · llama3-70b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1 --job offload-model-offloading-1-fcb1df403f7f
```

2026-11-15 · llama31-70b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1 --job offload-model-offloading-1-b9f131a1a9c3
```

2026-11-15 · llama31-70b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1 --job offload-model-offloading-1-c10fd55e6c38
```

2026-11-15 · llama31-70b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1 --job offload-model-offloading-1-ca78ec6a2979
```

2026-11-15 · llama33-70b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1 --job offload-model-offloading-1-2974ef96487f
```

2026-11-15 · llama33-70b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1 --job offload-model-offloading-1-0390c62a7124
```

2026-11-15 · llama33-70b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1 --job offload-model-offloading-1-691c92382f24
```

2026-11-15 · gemma3-27b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1 --job offload-model-offloading-1-0eaa61bbc9e3
```

2026-11-15 · gemma3-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1 --job offload-model-offloading-1-ad850e1a7450
```

2026-11-15 · gemma3-27b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1 --job offload-model-offloading-1-9a75229f3b0d
```

2026-11-15 · mistral-small31 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1 --job offload-model-offloading-1-129abf22eb9d
```

2026-11-15 · mistral-small31 · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1 --job offload-model-offloading-1-d7be41a213b0
```

2026-11-15 · mistral-small31 · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1 --job offload-model-offloading-1-7fe65a7e7e83
```

2026-11-15 · qwen35-35b-moe · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1 --job offload-model-offloading-1-3440c611be06
```

2026-11-15 · qwen35-35b-moe · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1 --job offload-model-offloading-1-dccf5345b081
```

2026-11-15 · qwen35-35b-moe · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1 --job offload-model-offloading-1-11dcd9c81ae3
```

2026-11-15 · nemotron-nano-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1 --job offload-model-offloading-1-d181c9d1571a
```

2026-11-15 · nemotron-nano-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1 --job offload-model-offloading-1-efb881da8017
```

2026-11-15 · nemotron-nano-30b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1 --job offload-model-offloading-1-0ea783c16fdf
```

2026-11-15 · laguna-xs21 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1 --job offload-model-offloading-1-935056637371
```

2026-11-15 · laguna-xs21 · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1 --job offload-model-offloading-1-de7260ca9c77
```

2026-11-15 · laguna-xs21 · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1 --job offload-model-offloading-1-2506bfe7a950
```

2026-11-15 · gemma4-26b-moe · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1 --job offload-model-offloading-1-38ffad82cecc
```

2026-11-15 · gemma4-26b-moe · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1 --job offload-model-offloading-1-a02fb7d85449
```

2026-11-15 · gemma4-26b-moe · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1 --job offload-model-offloading-1-f39ebde89ef6
```

2026-11-15 · gemma4-31b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1 --job offload-model-offloading-1-44feab011446
```

2026-11-15 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1 --job offload-model-offloading-1-814628ba9504
```

2026-11-15 · gemma4-31b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1 --job offload-model-offloading-1-19937807a7ec
```

2026-11-15 · kimi-linear-48b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1 --job offload-model-offloading-1-82c7918309af
```

2026-11-15 · kimi-linear-48b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1 --job offload-model-offloading-1-fdca39ed8f98
```

2026-11-15 · kimi-linear-48b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1 --job offload-model-offloading-1-400d91c422e5
```

2026-11-11 · gemma4-26b-moe · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1 --job offload-model-offloading-1-38ffad82cecc
```

2026-11-11 · gemma4-26b-moe · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1 --job offload-model-offloading-1-a02fb7d85449
```

2026-11-11 · gemma4-26b-moe · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1 --job offload-model-offloading-1-f39ebde89ef6
```

2026-11-10 · kimi-dev-72b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1 --job offload-model-offloading-1-7274223fc38b
```

2026-11-10 · kimi-dev-72b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1 --job offload-model-offloading-1-d23d1c519653
```

2026-11-10 · kimi-dev-72b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1 --job offload-model-offloading-1-d5ee683b6c7c
```

2026-11-10 · deepseek-r1-70b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1 --job offload-model-offloading-1-0bb8048f47a6
```

2026-11-10 · deepseek-r1-70b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1 --job offload-model-offloading-1-f3eeb54d9350
```

2026-11-10 · deepseek-r1-70b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1 --job offload-model-offloading-1-7a0671b05227
```

2026-11-10 · llama3-70b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1 --job offload-model-offloading-1-c2e750a5613c
```

2026-11-10 · llama3-70b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1 --job offload-model-offloading-1-efa5ea7463d1
```

2026-11-10 · llama3-70b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1 --job offload-model-offloading-1-fcb1df403f7f
```

2026-11-10 · llama31-70b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1 --job offload-model-offloading-1-b9f131a1a9c3
```

2026-11-10 · llama31-70b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1 --job offload-model-offloading-1-c10fd55e6c38
```

2026-11-10 · llama31-70b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1 --job offload-model-offloading-1-ca78ec6a2979
```

2026-11-10 · llama33-70b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1 --job offload-model-offloading-1-2974ef96487f
```

2026-11-10 · llama33-70b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1 --job offload-model-offloading-1-0390c62a7124
```

2026-11-10 · llama33-70b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1 --job offload-model-offloading-1-691c92382f24
```

2026-11-10 · kimi-linear-48b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1 --job offload-model-offloading-1-82c7918309af
```

2026-11-10 · kimi-linear-48b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1 --job offload-model-offloading-1-fdca39ed8f98
```

2026-11-10 · kimi-linear-48b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1 --job offload-model-offloading-1-400d91c422e5
```

2026-11-10 · laguna-xs21 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1 --job offload-model-offloading-1-935056637371
```

2026-11-10 · laguna-xs21 · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1 --job offload-model-offloading-1-de7260ca9c77
```

2026-11-10 · laguna-xs21 · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1 --job offload-model-offloading-1-2506bfe7a950
```

2026-11-10 · qwen35-35b-moe · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1 --job offload-model-offloading-1-3440c611be06
```

2026-11-10 · qwen35-35b-moe · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1 --job offload-model-offloading-1-dccf5345b081
```

2026-11-10 · qwen35-35b-moe · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1 --job offload-model-offloading-1-11dcd9c81ae3
```

2026-11-10 · mistral-small31 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1 --job offload-model-offloading-1-129abf22eb9d
```

2026-11-10 · mistral-small31 · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1 --job offload-model-offloading-1-d7be41a213b0
```

2026-11-10 · mistral-small31 · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1 --job offload-model-offloading-1-7fe65a7e7e83
```

2026-11-10 · phi4-reasoning-plus · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1 --job offload-model-offloading-1-daebf80475d1
```

2026-11-10 · phi4-reasoning-plus · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1 --job offload-model-offloading-1-dbb471ed01d8
```

2026-11-10 · phi4-reasoning-plus · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1 --job offload-model-offloading-1-7f239688f788
```

2026-11-09 · nemotron-super-49b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1 --job offload-model-offloading-1-e10f80682fcb
```

2026-11-09 · nemotron-super-49b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1 --job offload-model-offloading-1-39784eb03258
```

2026-11-09 · nemotron-super-49b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1 --job offload-model-offloading-1-f8f3b4e3e15b
```

2026-11-09 · gemma4-31b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261109T180247Z-c38f462b-offload-model-offloading-1 --job offload-model-offloading-1-19937807a7ec
```

2026-11-09 · nemotron-nano-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1 --job offload-model-offloading-1-d181c9d1571a
```

2026-11-09 · nemotron-nano-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1 --job offload-model-offloading-1-efb881da8017
```

2026-11-09 · nemotron-nano-30b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1 --job offload-model-offloading-1-0ea783c16fdf
```

2026-11-09 · gemma3-27b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1 --job offload-model-offloading-1-0eaa61bbc9e3
```

2026-11-09 · gemma3-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1 --job offload-model-offloading-1-ad850e1a7450
```

2026-11-09 · gemma3-27b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1 --job offload-model-offloading-1-9a75229f3b0d
```

2026-11-09 · gemma4-31b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1 --job offload-model-offloading-1-44feab011446
```

2026-11-09 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1 --job offload-model-offloading-1-814628ba9504
```

2026-11-09 · gemma4-31b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1 --job offload-model-offloading-1-19937807a7ec
```

2026-11-09 · qwen38-27b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1 --job offload-model-offloading-1-a9c9aeebbc4d
```

2026-11-09 · qwen38-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1 --job offload-model-offloading-1-fac3127225ae
```

2026-11-09 · qwen38-27b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1 --job offload-model-offloading-1-e1feb0ce918f
```

2026-11-09 · deepseek-r1-32b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1 --job offload-model-offloading-1-f98a74d7c1d6
```

2026-11-09 · deepseek-r1-32b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1 --job offload-model-offloading-1-8cd707175ee0
```

2026-11-09 · deepseek-r1-32b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1 --job offload-model-offloading-1-a5f32470b1c5
```

2026-11-08 · deepseek-r1-32b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261108T140651Z-a0b0cfdf-offload-model-offloading-1 --job offload-model-offloading-1-db17c5930ec0
```

2026-11-08 · deepseek-r1-32b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261108T035738Z-332b0246-offload-model-offloading-1 --job offload-model-offloading-1-db17c5930ec0
```

2026-11-08 · deepseek-r1-32b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261108T035331Z-833eafe8-offload-model-offloading-1 --job offload-model-offloading-1-db17c5930ec0
```

</details>

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Checks passed | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-05 | glm45-air · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 9/27 | 27.6 | 21.9 | not recorded | [Report](../../../model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | glm45-air · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 9/27 | 35.2 | 23.2 | not recorded | [Report](../../../model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | glm45-air · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 42.1 | 22.2 | 13.6 | [Report](../../../model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261205T081429Z-9b435c9f-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen35-122b-moe · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 1.3 | 1.1 | not recorded | [Report](../../../model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen35-122b-moe · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 23.7 | 23.5 | not recorded | [Report](../../../model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen35-122b-moe · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 27.3 | 23.5 | 14.6 | [Report](../../../model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261205T063937Z-e5b963f8-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | gpt-oss-120b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.576 | 0.574 | not recorded | [Report](../../../model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | gpt-oss-120b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 3.01 | 2.96 | not recorded | [Report](../../../model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | gpt-oss-120b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 2.57 | 2.53 | 28.4 | [Report](../../../model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261205T060248Z-9043a5de-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-04 | qwen4-35b-moe · koboldcpp | category-smoke · failed | not recorded | not recorded | unscored | not recorded | not recorded | not recorded | [Report](../../../model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-04 | qwen4-35b-moe · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 12/27 | 1.41 | 1.26 | not recorded | [Report](../../../model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-04 | qwen4-35b-moe · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.67 | 1.17 | 32.9 | [Report](../../../model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261204T173915Z-2821e3c3-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-04 | muse-glimmer-30b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 0.74 | 0.582 | not recorded | [Report](../../../model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-04 | muse-glimmer-30b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 45.7 | 45.3 | not recorded | [Report](../../../model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-04 | muse-glimmer-30b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 33.3 | 33.1 | 4.14 | [Report](../../../model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261204T162833Z-08666272-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-04 | inkling2-mini-26b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 27 | 8.68 | not recorded | [Report](../../../model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-04 | inkling2-mini-26b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 12.3 | 11.6 | not recorded | [Report](../../../model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-04 | inkling2-mini-26b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 10.7 | 10.4 | 8.54 | [Report](../../../model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261204T142552Z-8f7bcee0-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-04 | medgemma2-26b-moe · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 0.579 | 0.579 | not recorded | [Report](../../../model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-04 | medgemma2-26b-moe · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 5.52 | 5.47 | not recorded | [Report](../../../model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-04 | medgemma2-26b-moe · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 4.72 | 4.67 | 40.6 | [Report](../../../model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261204T140352Z-de5f7fa8-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-16 | nemotron-super-49b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 183 | 181 | not recorded | [Report](../../../model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-16 | nemotron-super-49b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 9/27 | 240 | 192 | not recorded | [Report](../../../model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-16 | nemotron-super-49b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 12/27 | 160 | 144 | 3.08 | [Report](../../../model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261116T201001Z-56cd5073-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-16 | phi4-reasoning-plus · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.596 | 0.574 | not recorded | [Report](../../../model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-16 | phi4-reasoning-plus · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 68.1 | 0.488 | not recorded | [Report](../../../model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-16 | phi4-reasoning-plus · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 391 | 0.404 | 5.24 | [Report](../../../model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261116T133213Z-8dbe93fd-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-16 | kimi-dev-72b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 117 | 0.666 | not recorded | [Report](../../../model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-16 | kimi-dev-72b · lmstudio | category-smoke · failed (1 failed warmup) | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 129 | 0.566 | not recorded | [Report](../../../model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-16 | kimi-dev-72b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 93.1 | 0.468 | 2.37 | [Report](../../../model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261116T080605Z-9fa41c54-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-16 | deepseek-r1-70b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 162 | 144 | not recorded | [Report](../../../model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-16 | deepseek-r1-70b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 165 | 150 | not recorded | [Report](../../../model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-16 | deepseek-r1-70b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 152 | 112 | 2.67 | [Report](../../../model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261116T025021Z-920ba116-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | deepseek-r1-32b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 106 | 104 | not recorded | [Report](../../../model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | deepseek-r1-32b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 119 | 105 | not recorded | [Report](../../../model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | deepseek-r1-32b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 95.2 | 89.8 | 3.21 | [Report](../../../model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T230200Z-261eec44-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | qwen38-27b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 24.7 | 24.3 | not recorded | [Report](../../../model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | qwen38-27b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 7.92 | 7.46 | not recorded | [Report](../../../model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | qwen38-27b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 17.6 | 17.2 | 3.5 | [Report](../../../model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T222422Z-7671e746-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | llama3-70b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.4 | 0.615 | not recorded | [Report](../../../model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | llama3-70b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.67 | 0.477 | not recorded | [Report](../../../model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | llama3-70b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.39 | 0.462 | 3.27 | [Report](../../../model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T215231Z-b6016170-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | llama31-70b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 12/27 | 2.52 | 0.606 | not recorded | [Report](../../../model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | llama31-70b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 14 | 0.92 | not recorded | [Report](../../../model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | llama31-70b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 10.5 | 0.783 | 2.7 | [Report](../../../model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T210503Z-4b066e90-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | llama33-70b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.39 | 0.614 | not recorded | [Report](../../../model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | llama33-70b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.37 | 0.479 | not recorded | [Report](../../../model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | llama33-70b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.16 | 0.414 | 3.98 | [Report](../../../model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T201525Z-d393f04a-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | gemma3-27b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.29 | 0.566 | not recorded | [Report](../../../model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | gemma3-27b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.9 | 0.833 | not recorded | [Report](../../../model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | gemma3-27b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.53 | 0.62 | 4.4 | [Report](../../../model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T193835Z-720b0164-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | mistral-small31 · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 7.68 | 0.583 | not recorded | [Report](../../../model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | mistral-small31 · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 4.48 | 0.46 | not recorded | [Report](../../../model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | mistral-small31 · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 2.49 | 0.369 | 3.3 | [Report](../../../model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T184931Z-b2407d9b-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | qwen35-35b-moe · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 0.661 | 0.573 | not recorded | [Report](../../../model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | qwen35-35b-moe · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 7.71 | 7.65 | not recorded | [Report](../../../model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | qwen35-35b-moe · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 12.9 | 12 | 29.4 | [Report](../../../model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T180032Z-22d1b837-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | nemotron-nano-30b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 1.1 | 0.58 | not recorded | [Report](../../../model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | nemotron-nano-30b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 4.62 | 4.53 | not recorded | [Report](../../../model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | nemotron-nano-30b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 2.3 | 2.27 | 30.7 | [Report](../../../model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T172956Z-1be0350b-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | laguna-xs21 · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 2.25 | 0.579 | not recorded | [Report](../../../model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | laguna-xs21 · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 12/27 | 15.4 | 15.3 | not recorded | [Report](../../../model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | laguna-xs21 · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 14.7 | 12.1 | 31.8 | [Report](../../../model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T164043Z-6fc5883d-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | gemma4-26b-moe · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 0.582 | 0.582 | not recorded | [Report](../../../model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | gemma4-26b-moe · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 14.5 | 14.1 | not recorded | [Report](../../../model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | gemma4-26b-moe · ollama | category-smoke · failed | not recorded | not recorded | unscored | not recorded | not recorded | not recorded | [Report](../../../model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T161112Z-fff50610-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | gemma4-31b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 0.839 | 0.581 | not recorded | [Report](../../../model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | gemma4-31b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 58.8 | 58.4 | not recorded | [Report](../../../model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | gemma4-31b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 50.2 | 49.9 | 3.44 | [Report](../../../model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T143606Z-03f6333f-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | kimi-linear-48b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.574 | 0.574 | not recorded | [Report](../../../model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | kimi-linear-48b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.143 | 0.0946 | not recorded | [Report](../../../model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-15 | kimi-linear-48b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.141 | 0.0937 | 58.8 | [Report](../../../model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261115T140213Z-85f189ba-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-11 | gemma4-26b-moe · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 0.59 | 0.576 | not recorded | [Report](../../../model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-11 | gemma4-26b-moe · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 14.6 | 14.2 | not recorded | [Report](../../../model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-11 | gemma4-26b-moe · ollama | category-smoke · failed | not recorded | not recorded | unscored | not recorded | not recorded | not recorded | [Report](../../../model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261111T110234Z-68c0f219-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | kimi-dev-72b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 117 | 0.646 | not recorded | [Report](../../../model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | kimi-dev-72b · lmstudio | category-smoke · failed (1 failed warmup) | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 129 | 0.572 | not recorded | [Report](../../../model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | kimi-dev-72b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 93 | 0.475 | 2.37 | [Report](../../../model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T194147Z-d3ca2090-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | deepseek-r1-70b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 162 | 143 | not recorded | [Report](../../../model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | deepseek-r1-70b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 202 | 149 | not recorded | [Report](../../../model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | deepseek-r1-70b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 152 | 112 | 2.67 | [Report](../../../model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T142645Z-46f987f0-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | llama3-70b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.34 | 0.61 | not recorded | [Report](../../../model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | llama3-70b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.32 | 0.455 | not recorded | [Report](../../../model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | llama3-70b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.13 | 0.396 | 4.05 | [Report](../../../model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T130729Z-161fd0ce-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | llama31-70b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 12/27 | 2.47 | 0.609 | not recorded | [Report](../../../model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | llama31-70b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 10.6 | 0.891 | not recorded | [Report](../../../model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | llama31-70b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 10.2 | 0.756 | 2.78 | [Report](../../../model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T122314Z-d7f8e7e5-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | llama33-70b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.35 | 0.615 | not recorded | [Report](../../../model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | llama33-70b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.34 | 0.455 | not recorded | [Report](../../../model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | llama33-70b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.14 | 0.394 | 4.03 | [Report](../../../model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T113659Z-f9bb2ca8-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | kimi-linear-48b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.573 | 0.571 | not recorded | [Report](../../../model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | kimi-linear-48b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.134 | 0.0922 | not recorded | [Report](../../../model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | kimi-linear-48b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.138 | 0.1 | 53.3 | [Report](../../../model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T111300Z-172c453b-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | laguna-xs21 · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 2.22 | 0.581 | not recorded | [Report](../../../model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | laguna-xs21 · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 15.6 | 15.5 | not recorded | [Report](../../../model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | laguna-xs21 · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 14.5 | 11.9 | 32.4 | [Report](../../../model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T102703Z-ee68ff15-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | qwen35-35b-moe · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 0.683 | 0.581 | not recorded | [Report](../../../model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | qwen35-35b-moe · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 7.16 | 7.08 | not recorded | [Report](../../../model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | qwen35-35b-moe · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 12.3 | 11.3 | 30.3 | [Report](../../../model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T094556Z-ba2a02ce-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | mistral-small31 · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 6.1 | 0.583 | not recorded | [Report](../../../model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | mistral-small31 · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 4.3 | 0.451 | not recorded | [Report](../../../model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | mistral-small31 · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 2.43 | 0.363 | 3.38 | [Report](../../../model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T083434Z-6ad3fdfe-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | phi4-reasoning-plus · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.605 | 0.584 | not recorded | [Report](../../../model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | phi4-reasoning-plus · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 68.6 | 0.494 | not recorded | [Report](../../../model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-10 | phi4-reasoning-plus · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 394 | 0.396 | 5.2 | [Report](../../../model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261110T014022Z-9e4b4e08-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-09 | nemotron-super-49b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 184 | 182 | not recorded | [Report](../../../model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-09 | nemotron-super-49b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 12/27 | 255 | 219 | not recorded | [Report](../../../model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-09 | nemotron-super-49b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 12/27 | 160 | 144 | 3.07 | [Report](../../../model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261109T184809Z-c073d721-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-09 | gemma4-31b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 51.6 | 51.3 | 3.35 | [Report](../../../model-offloading/campaign-20261109T180247Z-c38f462b-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261109T180247Z-c38f462b-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261109T180247Z-c38f462b-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261109T180247Z-c38f462b-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261109T180247Z-c38f462b-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-09 | nemotron-nano-30b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 1.08 | 0.582 | not recorded | [Report](../../../model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-09 | nemotron-nano-30b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 4.5 | 4.3 | not recorded | [Report](../../../model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-09 | nemotron-nano-30b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 2.25 | 2.22 | 31.2 | [Report](../../../model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261109T174915Z-128e3dcf-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-09 | gemma3-27b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.34 | 0.574 | not recorded | [Report](../../../model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-09 | gemma3-27b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.89 | 0.798 | not recorded | [Report](../../../model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-09 | gemma3-27b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.43 | 0.612 | 4.78 | [Report](../../../model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261109T171430Z-c1c4ab49-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-09 | gemma4-31b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 0.84 | 0.582 | not recorded | [Report](../../../model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-09 | gemma4-31b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 60.2 | 59.7 | not recorded | [Report](../../../model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-09 | gemma4-31b · ollama | category-smoke · failed (1 failed warmup) | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 51.5 | 51.2 | 3.35 | [Report](../../../model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261109T154341Z-1e8d354f-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-09 | qwen38-27b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 24 | 23.7 | not recorded | [Report](../../../model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-09 | qwen38-27b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 7.75 | 7.27 | not recorded | [Report](../../../model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-09 | qwen38-27b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 16.8 | 16.6 | 3.65 | [Report](../../../model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261109T145255Z-9e9ae761-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-09 | deepseek-r1-32b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 87 | 82.4 | not recorded | [Report](../../../model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-09 | deepseek-r1-32b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 121 | 105 | not recorded | [Report](../../../model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-09 | deepseek-r1-32b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 88.2 | 83.3 | 3.46 | [Report](../../../model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261109T111225Z-8bf20361-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-08 | deepseek-r1-32b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 88.1 | 83.2 | 3.46 | [Report](../../../model-offloading/campaign-20261108T140651Z-a0b0cfdf-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261108T140651Z-a0b0cfdf-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261108T140651Z-a0b0cfdf-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261108T140651Z-a0b0cfdf-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261108T140651Z-a0b0cfdf-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-08 | deepseek-r1-32b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 73.8 | 27.9 | 3.48 | [Report](../../../model-offloading/campaign-20261108T035738Z-332b0246-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261108T035738Z-332b0246-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261108T035738Z-332b0246-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261108T035738Z-332b0246-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261108T035738Z-332b0246-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-08 | deepseek-r1-32b · ollama | category-smoke · failed (9 failed warmups) | 9 tasks × 3 measured attempts | 0/27 | 0/27 | not recorded | not recorded | not recorded | [Report](../../../model-offloading/campaign-20261108T035331Z-833eafe8-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261108T035331Z-833eafe8-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261108T035331Z-833eafe8-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261108T035331Z-833eafe8-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261108T035331Z-833eafe8-offload-model-offloading-1/raw/measurements.jsonl.gz) |
