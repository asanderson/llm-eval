# model-offloading on raider-wsl

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-11-23 · gemma4-26b-moe on ollama. 9 tasks × 3 measured attempts. 27/27 requests completed and 24/27 checks passed.

The median time until text appeared was 12.5 s. The observed prompts used 30–53 tokens and the outputs used 140–400 tokens. The deterministic checks cover the short answers in this workload.

Requested context 4096 tokens, output cap 2048 tokens. Requested GPU layers 11, GPU share not recorded. Observed placement: layer placement unknown.

[Report](../../../model-offloading/campaign-20261123T104721Z-e2a3aa26-offload-model-offloading-1/README.md) · [Config](../../../model-offloading/campaign-20261123T104721Z-e2a3aa26-offload-model-offloading-1/resolved-config.json) · [CSV](../../../model-offloading/campaign-20261123T104721Z-e2a3aa26-offload-model-offloading-1/summary.csv) · [Raw](../../../model-offloading/campaign-20261123T104721Z-e2a3aa26-offload-model-offloading-1/raw/measurements.jsonl.gz)

## Matched model comparisons

A group changes the model package within one publication on one hardware configuration and runtime. The suite hashes, exact prompts, measured repetitions, scorer code and recorded request settings must match. The package includes its tokenizer and template. Failed jobs and runs with incomplete controls remain in the run history.

No two successful model packages have complete matching controls in these bundles.

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](model-offloading.json).

For the newest listed job (gemma4-26b-moe-ollama) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/model-offloading/campaign-20261123T104721Z-e2a3aa26-offload-model-offloading-1 --job offload-model-offloading-1-a5de5a44d6b9
```

<details><summary>Copy the input command for another job</summary>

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
