# model-offloading on raider-wsl

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-12-19 · kimi-dev-72b on ik_llama.cpp. 9 tasks × 3 measured attempts. 27/27 requests completed and 0/27 checks passed.

The median time until text appeared was 0.469 s. The observed prompts used 43–65 tokens and the outputs used 112–543 tokens. The deterministic checks cover the short answers in this workload.

Requested context 4096 tokens, output cap 2048 tokens. Requested GPU layers 20, GPU share not recorded. Observed placement: layer placement unknown.

[Report](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/resolved-config.json) · [CSV](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/raw/measurements.jsonl.gz)

## Matched model comparisons

A group changes the model package within one publication on one hardware configuration and runtime. The suite hashes, exact prompts, measured repetitions, scorer code and recorded request settings must match. The package includes its tokenizer and template. Failed jobs and runs with incomplete controls remain in the run history.

No two successful model packages have complete matching controls in these bundles.

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](model-offloading.json).

For the newest listed job (kimi-dev-72b-ik_llama.cpp) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1 --job offload-model-offloading-1-e019c1cd88de
```

<details><summary>Copy the input command for another job</summary>

2026-12-19 · kimi-dev-72b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1 --job offload-model-offloading-1-2357915b8f64
```

2026-12-19 · kimi-dev-72b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1 --job offload-model-offloading-1-45fd18c75ef1
```

2026-12-19 · kimi-dev-72b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1 --job offload-model-offloading-1-e5b59b4414ba
```

2026-12-19 · kimi-dev-72b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1 --job offload-model-offloading-1-83cefbf471c1
```

2026-12-19 · inkling2-mini-26b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1 --job offload-model-offloading-1-dbc077b19b91
```

2026-12-19 · inkling2-mini-26b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1 --job offload-model-offloading-1-59dd589541af
```

2026-12-19 · inkling2-mini-26b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1 --job offload-model-offloading-1-f98bddc03e44
```

2026-12-19 · inkling2-mini-26b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1 --job offload-model-offloading-1-e21a32147575
```

2026-12-19 · inkling2-mini-26b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1 --job offload-model-offloading-1-cde494e86b4d
```

2026-12-19 · glm45-air · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1 --job offload-model-offloading-1-578397653deb
```

2026-12-19 · glm45-air · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1 --job offload-model-offloading-1-6ad75b2de411
```

2026-12-19 · glm45-air · llama.cpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1 --job offload-model-offloading-1-8261298f48d0
```

2026-12-19 · glm45-air · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1 --job offload-model-offloading-1-167c79ebd965
```

2026-12-19 · glm45-air · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1 --job offload-model-offloading-1-601de0b2fb1f
```

2026-12-19 · qwen35-122b-moe · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1 --job offload-model-offloading-1-e54e8a0ec32e
```

2026-12-19 · qwen35-122b-moe · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1 --job offload-model-offloading-1-8be41c600c2d
```

2026-12-19 · qwen35-122b-moe · llama.cpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1 --job offload-model-offloading-1-2f6f08217ac6
```

2026-12-19 · qwen35-122b-moe · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1 --job offload-model-offloading-1-35b35c73d628
```

2026-12-19 · qwen35-122b-moe · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1 --job offload-model-offloading-1-7134f91a0be9
```

2026-12-19 · muse-glimmer-30b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1 --job offload-model-offloading-1-f502941d4375
```

2026-12-19 · muse-glimmer-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1 --job offload-model-offloading-1-f687759b066c
```

2026-12-19 · muse-glimmer-30b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1 --job offload-model-offloading-1-539613220276
```

2026-12-19 · muse-glimmer-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1 --job offload-model-offloading-1-b769d12a45ae
```

2026-12-19 · muse-glimmer-30b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1 --job offload-model-offloading-1-f143e118e967
```

2026-12-19 · gpt-oss-120b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1 --job offload-model-offloading-1-44c14bd67f1c
```

2026-12-19 · gpt-oss-120b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1 --job offload-model-offloading-1-0fb1aaa7ef24
```

2026-12-19 · gpt-oss-120b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1 --job offload-model-offloading-1-98bef62ef9f0
```

2026-12-19 · gpt-oss-120b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1 --job offload-model-offloading-1-e58f2d2d9ebc
```

2026-12-19 · gpt-oss-120b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1 --job offload-model-offloading-1-aefb4d0e0c7a
```

2026-12-19 · gemma4-26b-moe · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1 --job offload-model-offloading-1-3bc304bdca68
```

2026-12-19 · gemma4-26b-moe · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1 --job offload-model-offloading-1-44b1e0ca0edb
```

2026-12-19 · gemma4-26b-moe · llama.cpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1 --job offload-model-offloading-1-232f2eb60e0c
```

2026-12-19 · gemma4-26b-moe · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1 --job offload-model-offloading-1-d6bed139f905
```

2026-12-19 · gemma4-26b-moe · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1 --job offload-model-offloading-1-a5de5a44d6b9
```

2026-12-19 · medgemma2-26b-moe · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1 --job offload-model-offloading-1-8655edd37c33
```

2026-12-19 · medgemma2-26b-moe · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1 --job offload-model-offloading-1-2cc465f1a5bb
```

2026-12-19 · medgemma2-26b-moe · llama.cpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1 --job offload-model-offloading-1-6dcf884dc14c
```

2026-12-19 · medgemma2-26b-moe · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1 --job offload-model-offloading-1-ae721d4b975b
```

2026-12-19 · medgemma2-26b-moe · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1 --job offload-model-offloading-1-cbf9a17eff12
```

2026-12-19 · qwen4-35b-moe · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1 --job offload-model-offloading-1-cc0b541470a1
```

2026-12-19 · qwen4-35b-moe · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1 --job offload-model-offloading-1-b59dd6c70956
```

2026-12-19 · qwen4-35b-moe · llama.cpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1 --job offload-model-offloading-1-225405a743da
```

2026-12-19 · qwen4-35b-moe · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1 --job offload-model-offloading-1-082a94cb0408
```

2026-12-19 · qwen4-35b-moe · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1 --job offload-model-offloading-1-cdf31fb21bdd
```

2026-12-19 · laguna-xs21 · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1 --job offload-model-offloading-1-e37788266bcf
```

2026-12-19 · laguna-xs21 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1 --job offload-model-offloading-1-29fef6a4c03e
```

2026-12-19 · laguna-xs21 · llama.cpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1 --job offload-model-offloading-1-1decced4e821
```

2026-12-19 · laguna-xs21 · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1 --job offload-model-offloading-1-763cbda33c3c
```

2026-12-19 · laguna-xs21 · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1 --job offload-model-offloading-1-e08cf58f281b
```

2026-12-19 · qwen35-35b-moe · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1 --job offload-model-offloading-1-496b1aedff7f
```

2026-12-19 · qwen35-35b-moe · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1 --job offload-model-offloading-1-2c78be84112a
```

2026-12-19 · qwen35-35b-moe · llama.cpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1 --job offload-model-offloading-1-dcde86363a6d
```

2026-12-19 · qwen35-35b-moe · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1 --job offload-model-offloading-1-2c1d7fe5267e
```

2026-12-19 · qwen35-35b-moe · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1 --job offload-model-offloading-1-117277261757
```

2026-12-19 · llama33-70b · ik_llama.cpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1 --job offload-model-offloading-1-4673553fb81c
```

2026-12-19 · llama33-70b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1 --job offload-model-offloading-1-10b30d53fd20
```

2026-12-19 · llama33-70b · llama.cpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1 --job offload-model-offloading-1-dadfd722f535
```

2026-12-19 · llama33-70b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1 --job offload-model-offloading-1-c705435db276
```

2026-12-19 · llama33-70b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1 --job offload-model-offloading-1-bd49a015ccb1
```

2026-11-23 · gemma4-26b-moe · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261123T104721Z-e2a3aa26-offload-model-offloading-1 --job offload-model-offloading-1-a5de5a44d6b9
```

2026-11-22 · gemma4-26b-moe · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261122T143702Z-f61498fb-offload-model-offloading-1 --job offload-model-offloading-1-d6bed139f905
```

2026-11-22 · kimi-dev-72b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261122T124804Z-80069b0a-offload-model-offloading-1 --job offload-model-offloading-1-e5b59b4414ba
```

2026-11-22 · mistral-small31 · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261122T122121Z-ad75034c-offload-model-offloading-1 --job offload-model-offloading-1-0c83a717d527
```

2026-11-22 · deepseek-r1-70b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261122T101018Z-e2ea6a6f-offload-model-offloading-1 --job offload-model-offloading-1-9eda56ea4102
```

2026-11-22 · llama3-70b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261122T094709Z-cbbdfa68-offload-model-offloading-1 --job offload-model-offloading-1-d4a0e8e8470a
```

2026-11-22 · llama31-70b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261122T092400Z-30894afc-offload-model-offloading-1 --job offload-model-offloading-1-10e3fa786966
```

2026-11-22 · llama33-70b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261122T090027Z-2fbb4fe0-offload-model-offloading-1 --job offload-model-offloading-1-c705435db276
```

2026-11-22 · qwen35-35b-moe · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261122T083921Z-1f20982a-offload-model-offloading-1 --job offload-model-offloading-1-2c1d7fe5267e
```

2026-11-22 · laguna-xs21 · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261122T080915Z-a8f825b0-offload-model-offloading-1 --job offload-model-offloading-1-763cbda33c3c
```

2026-11-22 · nemotron-super-49b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261122T051919Z-18802dd7-offload-model-offloading-1 --job offload-model-offloading-1-fa9dc87abb1d
```

2026-11-22 · deepseek-r1-32b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261122T035237Z-c1de26ec-offload-model-offloading-1 --job offload-model-offloading-1-10419522d3de
```

2026-11-22 · gemma4-31b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261122T030132Z-4cfa054c-offload-model-offloading-1 --job offload-model-offloading-1-3f1d0d5d9170
```

2026-11-22 · phi4-reasoning-plus · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261122T012251Z-02ce34e6-offload-model-offloading-1 --job offload-model-offloading-1-3f84789d43f0
```

2026-11-22 · qwen38-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261122T010725Z-569a049b-offload-model-offloading-1 --job offload-model-offloading-1-14e1a00935ac
```

2026-11-22 · gemma3-27b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261122T004854Z-df06d9cb-offload-model-offloading-1 --job offload-model-offloading-1-097e8d2fdfb9
```

2026-11-22 · nemotron-nano-30b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261122T003348Z-8d8d894b-offload-model-offloading-1 --job offload-model-offloading-1-04df176a7bbb
```

2026-11-22 · kimi-linear-48b · lmstudio

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261122T001756Z-e1adff6b-offload-model-offloading-1 --job offload-model-offloading-1-271b4a18bdab
```

2026-11-18 · gemma4-26b-moe · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261118T120658Z-2f4fa5af-offload-model-offloading-1 --job offload-model-offloading-1-a5de5a44d6b9
```

2026-11-18 · kimi-dev-72b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261118T091847Z-e5ed63b4-offload-model-offloading-1 --job offload-model-offloading-1-83cefbf471c1
```

2026-11-18 · gemma4-26b-moe · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261118T050451Z-60d1fe39-offload-model-offloading-1 --job offload-model-offloading-1-44b1e0ca0edb
```

2026-11-18 · gemma4-26b-moe · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261118T050451Z-60d1fe39-offload-model-offloading-1 --job offload-model-offloading-1-a5de5a44d6b9
```

2026-11-18 · kimi-dev-72b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261118T014808Z-cc8eec8c-offload-model-offloading-1 --job offload-model-offloading-1-2357915b8f64
```

2026-11-18 · kimi-dev-72b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261118T014808Z-cc8eec8c-offload-model-offloading-1 --job offload-model-offloading-1-83cefbf471c1
```

2026-11-17 · deepseek-r1-70b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T220944Z-fb65881a-offload-model-offloading-1 --job offload-model-offloading-1-4f5a36938fca
```

2026-11-17 · deepseek-r1-70b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T220944Z-fb65881a-offload-model-offloading-1 --job offload-model-offloading-1-2321c8a27cbf
```

2026-11-17 · llama3-70b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T213717Z-0797f5e5-offload-model-offloading-1 --job offload-model-offloading-1-cf340a409611
```

2026-11-17 · llama3-70b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T213717Z-0797f5e5-offload-model-offloading-1 --job offload-model-offloading-1-a40c31013f27
```

2026-11-17 · llama33-70b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T210308Z-f839a69f-offload-model-offloading-1 --job offload-model-offloading-1-10b30d53fd20
```

2026-11-17 · llama33-70b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T210308Z-f839a69f-offload-model-offloading-1 --job offload-model-offloading-1-bd49a015ccb1
```

2026-11-17 · llama31-70b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T202720Z-89dcd579-offload-model-offloading-1 --job offload-model-offloading-1-1466120223c6
```

2026-11-17 · llama31-70b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T202720Z-89dcd579-offload-model-offloading-1 --job offload-model-offloading-1-52df5e5eccae
```

2026-11-17 · mistral-small31 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T195001Z-d94a644a-offload-model-offloading-1 --job offload-model-offloading-1-4fdd4a317ab7
```

2026-11-17 · mistral-small31 · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T195001Z-d94a644a-offload-model-offloading-1 --job offload-model-offloading-1-6415edfa1ed2
```

2026-11-17 · nemotron-super-49b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T152529Z-a4c8f742-offload-model-offloading-1 --job offload-model-offloading-1-3143d7ff5534
```

2026-11-17 · nemotron-super-49b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T152529Z-a4c8f742-offload-model-offloading-1 --job offload-model-offloading-1-d4bf061daedb
```

2026-11-17 · phi4-reasoning-plus · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T101636Z-6ef57688-offload-model-offloading-1 --job offload-model-offloading-1-26eb342f820d
```

2026-11-17 · phi4-reasoning-plus · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T101636Z-6ef57688-offload-model-offloading-1 --job offload-model-offloading-1-9a6470999bac
```

2026-11-17 · deepseek-r1-32b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T080318Z-29021cec-offload-model-offloading-1 --job offload-model-offloading-1-be7755f6bfa6
```

2026-11-17 · deepseek-r1-32b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T080318Z-29021cec-offload-model-offloading-1 --job offload-model-offloading-1-09645320a4dd
```

2026-11-17 · gemma3-27b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T073753Z-bee9d8ce-offload-model-offloading-1 --job offload-model-offloading-1-3c527ba7186d
```

2026-11-17 · gemma3-27b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T073753Z-bee9d8ce-offload-model-offloading-1 --job offload-model-offloading-1-192aa0635cfc
```

2026-11-17 · qwen35-35b-moe · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T070552Z-eb1d47f8-offload-model-offloading-1 --job offload-model-offloading-1-2c78be84112a
```

2026-11-17 · qwen35-35b-moe · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T070552Z-eb1d47f8-offload-model-offloading-1 --job offload-model-offloading-1-117277261757
```

2026-11-17 · nemotron-nano-30b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T064606Z-ca04bbea-offload-model-offloading-1 --job offload-model-offloading-1-28129d927ca2
```

2026-11-17 · nemotron-nano-30b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T064606Z-ca04bbea-offload-model-offloading-1 --job offload-model-offloading-1-94b0edd74bf6
```

2026-11-17 · laguna-xs21 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T061720Z-22ef705a-offload-model-offloading-1 --job offload-model-offloading-1-29fef6a4c03e
```

2026-11-17 · laguna-xs21 · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T061720Z-22ef705a-offload-model-offloading-1 --job offload-model-offloading-1-e08cf58f281b
```

2026-11-17 · gemma4-31b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T052908Z-16a250ab-offload-model-offloading-1 --job offload-model-offloading-1-9729952f4b4b
```

2026-11-17 · gemma4-31b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T052908Z-16a250ab-offload-model-offloading-1 --job offload-model-offloading-1-3a3ebc52dbf6
```

2026-11-17 · qwen38-27b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T044726Z-01d2a5a1-offload-model-offloading-1 --job offload-model-offloading-1-60da8e110b61
```

2026-11-17 · qwen38-27b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T044726Z-01d2a5a1-offload-model-offloading-1 --job offload-model-offloading-1-f310d5966d5c
```

2026-11-17 · kimi-linear-48b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T043857Z-d2cbbd81-offload-model-offloading-1 --job offload-model-offloading-1-0663edde83e7
```

2026-11-17 · kimi-linear-48b · ollama

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261117T043857Z-d2cbbd81-offload-model-offloading-1 --job offload-model-offloading-1-1ae17d24547e
```

</details>

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Checks passed | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-19 | kimi-dev-72b · ik_llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 100 | 0.469 | 2.21 | [Report](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | kimi-dev-72b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 126 | 0.645 | not recorded | [Report](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | kimi-dev-72b · llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 111 | 0.51 | 2.25 | [Report](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | kimi-dev-72b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 115 | 0.575 | not recorded | [Report](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | kimi-dev-72b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 109 | 0.496 | 2.26 | [Report](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T224604Z-fe034875-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | inkling2-mini-26b · ik_llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 3.2 | 3.14 | 30.7 | [Report](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | inkling2-mini-26b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 12.7 | 12.4 | not recorded | [Report](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | inkling2-mini-26b · llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 13.2 | 12.9 | 6.52 | [Report](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | inkling2-mini-26b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 12.8 | 12.5 | not recorded | [Report](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | inkling2-mini-26b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 13.6 | 13.2 | 6.67 | [Report](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T213058Z-2de59fb1-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | glm45-air · ik_llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 9/27 | 24.8 | 24.7 | 13.6 | [Report](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | glm45-air · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 9/27 | 34.2 | 34.1 | not recorded | [Report](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | glm45-air · llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 36.1 | 32.2 | 13.6 | [Report](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | glm45-air · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 49.4 | 37.5 | not recorded | [Report](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | glm45-air · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 36.2 | 32.9 | 13.6 | [Report](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T191038Z-767248a8-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | qwen35-122b-moe · ik_llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 30.9 | 29.8 | 13.1 | [Report](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | qwen35-122b-moe · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 1.3 | 1.18 | not recorded | [Report](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | qwen35-122b-moe · llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 26.5 | 26.4 | 13.1 | [Report](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | qwen35-122b-moe · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 32 | 27.5 | not recorded | [Report](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | qwen35-122b-moe · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 29.1 | 27.5 | 12.9 | [Report](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T162115Z-ecc42f04-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b · ik_llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 34.3 | 0.277 | 3.97 | [Report](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 0.708 | 0.524 | not recorded | [Report](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b · llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 33.4 | 33.2 | 4.09 | [Report](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 39.1 | 38.9 | not recorded | [Report](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | muse-glimmer-30b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 32.6 | 32.3 | 4.14 | [Report](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T142122Z-a62b539f-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gpt-oss-120b · ik_llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 3.17 | 3.12 | 20.9 | [Report](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gpt-oss-120b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.524 | 0.524 | not recorded | [Report](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gpt-oss-120b · llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 2.15 | 2.11 | 27.8 | [Report](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gpt-oss-120b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 3.27 | 3.22 | not recorded | [Report](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gpt-oss-120b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 2.44 | 2.4 | 27.7 | [Report](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T134440Z-4e9ff677-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-26b-moe · ik_llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 15.7 | 15.6 | 12.8 | [Report](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-26b-moe · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 0.525 | 0.524 | not recorded | [Report](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-26b-moe · llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 12.5 | 12.5 | 16.2 | [Report](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-26b-moe · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 14.4 | 14.3 | not recorded | [Report](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | gemma4-26b-moe · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 12.7 | 12.6 | 16.1 | [Report](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T123549Z-3f5054c1-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | medgemma2-26b-moe · ik_llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 5.58 | 5.52 | 33.7 | [Report](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | medgemma2-26b-moe · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 0.525 | 0.525 | not recorded | [Report](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | medgemma2-26b-moe · llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 4.56 | 4.49 | 40.7 | [Report](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | medgemma2-26b-moe · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 5.14 | 5.07 | not recorded | [Report](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | medgemma2-26b-moe · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 5.16 | 5.11 | 37.5 | [Report](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T120154Z-10b6e8af-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | qwen4-35b-moe · ik_llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 1.91 | 1.78 | 23 | [Report](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | qwen4-35b-moe · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 2.28 | 1.96 | not recorded | [Report](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | qwen4-35b-moe · llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.49 | 1.38 | 27.8 | [Report](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | qwen4-35b-moe · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.81 | 1.37 | not recorded | [Report](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | qwen4-35b-moe · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.55 | 1.43 | 27.1 | [Report](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T060946Z-4607edfb-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | laguna-xs21 · ik_llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 12/27 | 14.8 | 14.7 | 31 | [Report](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | laguna-xs21 · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 2.55 | 0.53 | not recorded | [Report](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | laguna-xs21 · llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 13.5 | 13.5 | 29 | [Report](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | laguna-xs21 · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 14.2 | 14.2 | not recorded | [Report](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | laguna-xs21 · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 13.5 | 13.3 | 28.3 | [Report](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T050002Z-cec86d12-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | qwen35-35b-moe · ik_llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 14.4 | 13 | 27.7 | [Report](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | qwen35-35b-moe · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 0.668 | 0.554 | not recorded | [Report](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | qwen35-35b-moe · llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 11.8 | 11.1 | 29.7 | [Report](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | qwen35-35b-moe · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 13.3 | 13.2 | not recorded | [Report](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | qwen35-35b-moe · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 12.8 | 11.8 | 28.8 | [Report](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T035243Z-801ebdd9-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | llama33-70b · ik_llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.32 | 0.441 | 3.47 | [Report](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | llama33-70b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.36 | 0.584 | not recorded | [Report](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | llama33-70b · llama.cpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.15 | 0.383 | 3.93 | [Report](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | llama33-70b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.34 | 0.452 | not recorded | [Report](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-12-19 | llama33-70b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.19 | 0.388 | 3.89 | [Report](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261219T020805Z-316c0204-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-23 | gemma4-26b-moe · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 12.6 | 12.5 | 16.2 | [Report](../../../model-offloading/campaign-20261123T104721Z-e2a3aa26-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261123T104721Z-e2a3aa26-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261123T104721Z-e2a3aa26-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261123T104721Z-e2a3aa26-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261123T104721Z-e2a3aa26-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-22 | gemma4-26b-moe · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 14.5 | 14.2 | not recorded | [Report](../../../model-offloading/campaign-20261122T143702Z-f61498fb-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261122T143702Z-f61498fb-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261122T143702Z-f61498fb-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261122T143702Z-f61498fb-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261122T143702Z-f61498fb-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-22 | kimi-dev-72b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 115 | 0.577 | not recorded | [Report](../../../model-offloading/campaign-20261122T124804Z-80069b0a-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261122T124804Z-80069b0a-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261122T124804Z-80069b0a-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261122T124804Z-80069b0a-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261122T124804Z-80069b0a-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-22 | mistral-small31 · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 4.15 | 0.422 | not recorded | [Report](../../../model-offloading/campaign-20261122T122121Z-ad75034c-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261122T122121Z-ad75034c-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261122T122121Z-ad75034c-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261122T122121Z-ad75034c-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261122T122121Z-ad75034c-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-22 | deepseek-r1-70b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 213 | 150 | not recorded | [Report](../../../model-offloading/campaign-20261122T101018Z-e2ea6a6f-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261122T101018Z-e2ea6a6f-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261122T101018Z-e2ea6a6f-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261122T101018Z-e2ea6a6f-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261122T101018Z-e2ea6a6f-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-22 | llama3-70b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.33 | 0.446 | not recorded | [Report](../../../model-offloading/campaign-20261122T094709Z-cbbdfa68-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261122T094709Z-cbbdfa68-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261122T094709Z-cbbdfa68-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261122T094709Z-cbbdfa68-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261122T094709Z-cbbdfa68-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-22 | llama31-70b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 13.8 | 0.888 | not recorded | [Report](../../../model-offloading/campaign-20261122T092400Z-30894afc-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261122T092400Z-30894afc-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261122T092400Z-30894afc-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261122T092400Z-30894afc-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261122T092400Z-30894afc-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-22 | llama33-70b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.33 | 0.447 | not recorded | [Report](../../../model-offloading/campaign-20261122T090027Z-2fbb4fe0-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261122T090027Z-2fbb4fe0-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261122T090027Z-2fbb4fe0-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261122T090027Z-2fbb4fe0-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261122T090027Z-2fbb4fe0-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-22 | qwen35-35b-moe · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 27/27 | 7.56 | 7.48 | not recorded | [Report](../../../model-offloading/campaign-20261122T083921Z-1f20982a-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261122T083921Z-1f20982a-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261122T083921Z-1f20982a-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261122T083921Z-1f20982a-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261122T083921Z-1f20982a-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-22 | laguna-xs21 · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 15.5 | 15.4 | not recorded | [Report](../../../model-offloading/campaign-20261122T080915Z-a8f825b0-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261122T080915Z-a8f825b0-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261122T080915Z-a8f825b0-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261122T080915Z-a8f825b0-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261122T080915Z-a8f825b0-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-22 | nemotron-super-49b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 12/27 | 256 | 228 | not recorded | [Report](../../../model-offloading/campaign-20261122T051919Z-18802dd7-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261122T051919Z-18802dd7-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261122T051919Z-18802dd7-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261122T051919Z-18802dd7-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261122T051919Z-18802dd7-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-22 | deepseek-r1-32b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 104 | 95.6 | not recorded | [Report](../../../model-offloading/campaign-20261122T035237Z-c1de26ec-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261122T035237Z-c1de26ec-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261122T035237Z-c1de26ec-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261122T035237Z-c1de26ec-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261122T035237Z-c1de26ec-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-22 | gemma4-31b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 53 | 52.6 | not recorded | [Report](../../../model-offloading/campaign-20261122T030132Z-4cfa054c-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261122T030132Z-4cfa054c-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261122T030132Z-4cfa054c-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261122T030132Z-4cfa054c-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261122T030132Z-4cfa054c-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-22 | phi4-reasoning-plus · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 65.9 | 0.467 | not recorded | [Report](../../../model-offloading/campaign-20261122T012251Z-02ce34e6-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261122T012251Z-02ce34e6-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261122T012251Z-02ce34e6-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261122T012251Z-02ce34e6-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261122T012251Z-02ce34e6-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-22 | qwen38-27b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 7.25 | 7.25 | not recorded | [Report](../../../model-offloading/campaign-20261122T010725Z-569a049b-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261122T010725Z-569a049b-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261122T010725Z-569a049b-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261122T010725Z-569a049b-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261122T010725Z-569a049b-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-22 | gemma3-27b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.7 | 0.746 | not recorded | [Report](../../../model-offloading/campaign-20261122T004854Z-df06d9cb-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261122T004854Z-df06d9cb-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261122T004854Z-df06d9cb-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261122T004854Z-df06d9cb-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261122T004854Z-df06d9cb-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-22 | nemotron-nano-30b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 5.09 | 4.99 | not recorded | [Report](../../../model-offloading/campaign-20261122T003348Z-8d8d894b-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261122T003348Z-8d8d894b-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261122T003348Z-8d8d894b-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261122T003348Z-8d8d894b-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261122T003348Z-8d8d894b-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-22 | kimi-linear-48b · lmstudio | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.138 | 0.0948 | not recorded | [Report](../../../model-offloading/campaign-20261122T001756Z-e1adff6b-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261122T001756Z-e1adff6b-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261122T001756Z-e1adff6b-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261122T001756Z-e1adff6b-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261122T001756Z-e1adff6b-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-18 | gemma4-26b-moe · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 12.6 | 12.5 | 16.2 | [Report](../../../model-offloading/campaign-20261118T120658Z-2f4fa5af-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261118T120658Z-2f4fa5af-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261118T120658Z-2f4fa5af-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261118T120658Z-2f4fa5af-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261118T120658Z-2f4fa5af-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-18 | kimi-dev-72b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 94.6 | 0.473 | 2.34 | [Report](../../../model-offloading/campaign-20261118T091847Z-e5ed63b4-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261118T091847Z-e5ed63b4-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261118T091847Z-e5ed63b4-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261118T091847Z-e5ed63b4-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261118T091847Z-e5ed63b4-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-18 | gemma4-26b-moe · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 0.524 | 0.523 | not recorded | [Report](../../../model-offloading/campaign-20261118T050451Z-60d1fe39-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261118T050451Z-60d1fe39-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261118T050451Z-60d1fe39-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261118T050451Z-60d1fe39-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261118T050451Z-60d1fe39-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-18 | gemma4-26b-moe · ollama | category-smoke · failed | not recorded | not recorded | unscored | not recorded | not recorded | not recorded | [Report](../../../model-offloading/campaign-20261118T050451Z-60d1fe39-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261118T050451Z-60d1fe39-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261118T050451Z-60d1fe39-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261118T050451Z-60d1fe39-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261118T050451Z-60d1fe39-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-18 | kimi-dev-72b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 112 | 0.626 | not recorded | [Report](../../../model-offloading/campaign-20261118T014808Z-cc8eec8c-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261118T014808Z-cc8eec8c-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261118T014808Z-cc8eec8c-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261118T014808Z-cc8eec8c-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261118T014808Z-cc8eec8c-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-18 | kimi-dev-72b · ollama | category-smoke · failed (1 failed warmup) | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 95 | 0.474 | 2.33 | [Report](../../../model-offloading/campaign-20261118T014808Z-cc8eec8c-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261118T014808Z-cc8eec8c-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261118T014808Z-cc8eec8c-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261118T014808Z-cc8eec8c-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261118T014808Z-cc8eec8c-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | deepseek-r1-70b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 160 | 133 | not recorded | [Report](../../../model-offloading/campaign-20261117T220944Z-fb65881a-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T220944Z-fb65881a-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T220944Z-fb65881a-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T220944Z-fb65881a-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T220944Z-fb65881a-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | deepseek-r1-70b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 180 | 148 | 2.63 | [Report](../../../model-offloading/campaign-20261117T220944Z-fb65881a-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T220944Z-fb65881a-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T220944Z-fb65881a-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T220944Z-fb65881a-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T220944Z-fb65881a-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | llama3-70b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.34 | 0.566 | not recorded | [Report](../../../model-offloading/campaign-20261117T213717Z-0797f5e5-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T213717Z-0797f5e5-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T213717Z-0797f5e5-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T213717Z-0797f5e5-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T213717Z-0797f5e5-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | llama3-70b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.14 | 0.383 | 3.95 | [Report](../../../model-offloading/campaign-20261117T213717Z-0797f5e5-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T213717Z-0797f5e5-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T213717Z-0797f5e5-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T213717Z-0797f5e5-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T213717Z-0797f5e5-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | llama33-70b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.34 | 0.565 | not recorded | [Report](../../../model-offloading/campaign-20261117T210308Z-f839a69f-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T210308Z-f839a69f-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T210308Z-f839a69f-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T210308Z-f839a69f-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T210308Z-f839a69f-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | llama33-70b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 1.14 | 0.386 | 3.98 | [Report](../../../model-offloading/campaign-20261117T210308Z-f839a69f-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T210308Z-f839a69f-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T210308Z-f839a69f-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T210308Z-f839a69f-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T210308Z-f839a69f-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | llama31-70b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 12/27 | 2.5 | 0.566 | not recorded | [Report](../../../model-offloading/campaign-20261117T202720Z-89dcd579-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T202720Z-89dcd579-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T202720Z-89dcd579-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T202720Z-89dcd579-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T202720Z-89dcd579-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | llama31-70b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 10.3 | 0.767 | 2.71 | [Report](../../../model-offloading/campaign-20261117T202720Z-89dcd579-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T202720Z-89dcd579-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T202720Z-89dcd579-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T202720Z-89dcd579-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T202720Z-89dcd579-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | mistral-small31 · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 6.13 | 0.544 | not recorded | [Report](../../../model-offloading/campaign-20261117T195001Z-d94a644a-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T195001Z-d94a644a-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T195001Z-d94a644a-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T195001Z-d94a644a-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T195001Z-d94a644a-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | mistral-small31 · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 2.47 | 0.357 | 3.32 | [Report](../../../model-offloading/campaign-20261117T195001Z-d94a644a-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T195001Z-d94a644a-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T195001Z-d94a644a-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T195001Z-d94a644a-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T195001Z-d94a644a-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | nemotron-super-49b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 188 | 188 | not recorded | [Report](../../../model-offloading/campaign-20261117T152529Z-a4c8f742-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T152529Z-a4c8f742-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T152529Z-a4c8f742-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T152529Z-a4c8f742-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T152529Z-a4c8f742-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | nemotron-super-49b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 12/27 | 170 | 164 | 3.03 | [Report](../../../model-offloading/campaign-20261117T152529Z-a4c8f742-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T152529Z-a4c8f742-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T152529Z-a4c8f742-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T152529Z-a4c8f742-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T152529Z-a4c8f742-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | phi4-reasoning-plus · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.627 | 0.524 | not recorded | [Report](../../../model-offloading/campaign-20261117T101636Z-6ef57688-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T101636Z-6ef57688-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T101636Z-6ef57688-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T101636Z-6ef57688-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T101636Z-6ef57688-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | phi4-reasoning-plus · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 0/27 | 397 | 0.396 | 5.17 | [Report](../../../model-offloading/campaign-20261117T101636Z-6ef57688-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T101636Z-6ef57688-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T101636Z-6ef57688-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T101636Z-6ef57688-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T101636Z-6ef57688-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | deepseek-r1-32b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 91.7 | 87 | not recorded | [Report](../../../model-offloading/campaign-20261117T080318Z-29021cec-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T080318Z-29021cec-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T080318Z-29021cec-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T080318Z-29021cec-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T080318Z-29021cec-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | deepseek-r1-32b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 87.6 | 82.7 | 3.48 | [Report](../../../model-offloading/campaign-20261117T080318Z-29021cec-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T080318Z-29021cec-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T080318Z-29021cec-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T080318Z-29021cec-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T080318Z-29021cec-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | gemma3-27b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.42 | 0.524 | not recorded | [Report](../../../model-offloading/campaign-20261117T073753Z-bee9d8ce-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T073753Z-bee9d8ce-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T073753Z-bee9d8ce-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T073753Z-bee9d8ce-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T073753Z-bee9d8ce-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | gemma3-27b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.4 | 0.604 | 5.02 | [Report](../../../model-offloading/campaign-20261117T073753Z-bee9d8ce-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T073753Z-bee9d8ce-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T073753Z-bee9d8ce-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T073753Z-bee9d8ce-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T073753Z-bee9d8ce-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | qwen35-35b-moe · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 0.769 | 0.636 | not recorded | [Report](../../../model-offloading/campaign-20261117T070552Z-eb1d47f8-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T070552Z-eb1d47f8-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T070552Z-eb1d47f8-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T070552Z-eb1d47f8-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T070552Z-eb1d47f8-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | qwen35-35b-moe · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 14 | 13.2 | 28 | [Report](../../../model-offloading/campaign-20261117T070552Z-eb1d47f8-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T070552Z-eb1d47f8-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T070552Z-eb1d47f8-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T070552Z-eb1d47f8-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T070552Z-eb1d47f8-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | nemotron-nano-30b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 0.648 | 0.525 | not recorded | [Report](../../../model-offloading/campaign-20261117T064606Z-ca04bbea-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T064606Z-ca04bbea-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T064606Z-ca04bbea-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T064606Z-ca04bbea-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T064606Z-ca04bbea-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | nemotron-nano-30b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 2.43 | 2.39 | 28.3 | [Report](../../../model-offloading/campaign-20261117T064606Z-ca04bbea-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T064606Z-ca04bbea-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T064606Z-ca04bbea-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T064606Z-ca04bbea-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T064606Z-ca04bbea-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | laguna-xs21 · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 3/27 | 3.92 | 0.531 | not recorded | [Report](../../../model-offloading/campaign-20261117T061720Z-22ef705a-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T061720Z-22ef705a-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T061720Z-22ef705a-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T061720Z-22ef705a-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T061720Z-22ef705a-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | laguna-xs21 · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 16.1 | 15 | 30.1 | [Report](../../../model-offloading/campaign-20261117T061720Z-22ef705a-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T061720Z-22ef705a-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T061720Z-22ef705a-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T061720Z-22ef705a-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T061720Z-22ef705a-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | gemma4-31b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 21/27 | 0.891 | 0.524 | not recorded | [Report](../../../model-offloading/campaign-20261117T052908Z-16a250ab-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T052908Z-16a250ab-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T052908Z-16a250ab-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T052908Z-16a250ab-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T052908Z-16a250ab-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | gemma4-31b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 50.6 | 50.3 | 3.41 | [Report](../../../model-offloading/campaign-20261117T052908Z-16a250ab-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T052908Z-16a250ab-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T052908Z-16a250ab-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T052908Z-16a250ab-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T052908Z-16a250ab-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | qwen38-27b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 23.8 | 23.5 | not recorded | [Report](../../../model-offloading/campaign-20261117T044726Z-01d2a5a1-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T044726Z-01d2a5a1-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T044726Z-01d2a5a1-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T044726Z-01d2a5a1-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T044726Z-01d2a5a1-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | qwen38-27b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 16.4 | 16.1 | 3.75 | [Report](../../../model-offloading/campaign-20261117T044726Z-01d2a5a1-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T044726Z-01d2a5a1-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T044726Z-01d2a5a1-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T044726Z-01d2a5a1-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T044726Z-01d2a5a1-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | kimi-linear-48b · koboldcpp | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.524 | 0.524 | not recorded | [Report](../../../model-offloading/campaign-20261117T043857Z-d2cbbd81-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T043857Z-d2cbbd81-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T043857Z-d2cbbd81-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T043857Z-d2cbbd81-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T043857Z-d2cbbd81-offload-model-offloading-1/raw/measurements.jsonl.gz) |
| 2026-11-17 | kimi-linear-48b · ollama | category-smoke · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.136 | 0.0915 | 48.1 | [Report](../../../model-offloading/campaign-20261117T043857Z-d2cbbd81-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261117T043857Z-d2cbbd81-offload-model-offloading-1/resolved-config.json) · [Manifest](../../../model-offloading/campaign-20261117T043857Z-d2cbbd81-offload-model-offloading-1/manifest.json) · [CSV](../../../model-offloading/campaign-20261117T043857Z-d2cbbd81-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261117T043857Z-d2cbbd81-offload-model-offloading-1/raw/measurements.jsonl.gz) |
