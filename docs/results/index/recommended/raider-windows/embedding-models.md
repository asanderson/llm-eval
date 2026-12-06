# embedding-models on raider-windows

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-12-06 · qwen3-embedding-8b on lmstudio. 284 tasks × 3 measured attempts. 852/852 measured requests completed. nDCG@10 70.52% on 284 queries, recall@10 83.22%, 24.7 passages/s indexed.

[Report](../../../embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/resolved-config.json) · [CSV](../../../embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/raw/measurements.jsonl.gz)

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](embedding-models.json).

For the newest listed job (lmstudio-qwen3-embedding-8b-legal) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1 --job embed-embedding-models-1-0bb39362366f
```

<details><summary>Copy the input command for another job</summary>

2026-12-06 · qwen3-embedding-8b · lmstudio

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1 --job embed-embedding-models-1-e151886f4631
```

2026-12-06 · qwen3-embedding-8b · lmstudio

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1 --job embed-embedding-models-1-4b95a2a17595
```

2026-12-06 · qwen3-embedding-4b · lmstudio

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1 --job embed-embedding-models-1-15c41a1f49e2
```

2026-12-06 · qwen3-embedding-4b · lmstudio

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1 --job embed-embedding-models-1-388a949ab460
```

2026-12-06 · qwen3-embedding-4b · lmstudio

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1 --job embed-embedding-models-1-aa3d1607354a
```

2026-12-05 · bge-m3 · lmstudio

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1 --job embed-embedding-models-1-2fd2043ae213
```

2026-12-05 · bge-m3 · lmstudio

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1 --job embed-embedding-models-1-2a1759ed347e
```

2026-12-05 · bge-m3 · lmstudio

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1 --job embed-embedding-models-1-a7cb812899e5
```

2026-12-05 · qwen3-embedding-0.6b · lmstudio

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1 --job embed-embedding-models-1-7f40a1a82191
```

2026-12-05 · qwen3-embedding-0.6b · lmstudio

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1 --job embed-embedding-models-1-7063afa6db96
```

2026-12-05 · qwen3-embedding-0.6b · lmstudio

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1 --job embed-embedding-models-1-9e904570f1a1
```

2026-12-05 · nomic-embed-text-v2-moe · lmstudio

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1 --job embed-embedding-models-1-c308df1c735f
```

2026-12-05 · nomic-embed-text-v2-moe · lmstudio

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1 --job embed-embedding-models-1-37de99b49711
```

2026-12-05 · nomic-embed-text-v2-moe · lmstudio

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1 --job embed-embedding-models-1-c70b2dd05a5a
```

2026-12-05 · embeddinggemma-2 · lmstudio

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1 --job embed-embedding-models-1-edcf8028c3b6
```

2026-12-05 · embeddinggemma-2 · lmstudio

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1 --job embed-embedding-models-1-8991f4a7def3
```

2026-12-05 · embeddinggemma-2 · lmstudio

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1 --job embed-embedding-models-1-16619c644d87
```

2026-12-05 · qwen3-embedding-8b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1 --job embed-embedding-models-1-06ac75d64afb
```

2026-12-05 · qwen3-embedding-8b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1 --job embed-embedding-models-1-8be16fac5c5b
```

2026-12-05 · qwen3-embedding-8b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1 --job embed-embedding-models-1-ab17cf485dd3
```

2026-12-05 · qwen3-embedding-4b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1 --job embed-embedding-models-1-3eb15eab73b0
```

2026-12-05 · qwen3-embedding-4b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1 --job embed-embedding-models-1-f3cf87fd8137
```

2026-12-05 · qwen3-embedding-4b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1 --job embed-embedding-models-1-1e2fc7bc62b1
```

2026-12-05 · bge-m3 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1 --job embed-embedding-models-1-238cbaec3436
```

2026-12-05 · bge-m3 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1 --job embed-embedding-models-1-ad7224cc1f38
```

2026-12-05 · bge-m3 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1 --job embed-embedding-models-1-1cd20b6cfca1
```

2026-12-05 · qwen3-embedding-0.6b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1 --job embed-embedding-models-1-17aa05f97b3b
```

2026-12-05 · qwen3-embedding-0.6b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1 --job embed-embedding-models-1-1f40ae9b8517
```

2026-12-05 · qwen3-embedding-0.6b · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1 --job embed-embedding-models-1-f43339a0725a
```

2026-12-05 · granite-embedding-english-r2 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1 --job embed-embedding-models-1-a3ae510f0e7d
```

2026-12-05 · granite-embedding-english-r2 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1 --job embed-embedding-models-1-b832d7edd402
```

2026-12-05 · granite-embedding-english-r2 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1 --job embed-embedding-models-1-5110c1b73a58
```

2026-12-05 · nomic-embed-text-v2-moe · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1 --job embed-embedding-models-1-a10621d41113
```

2026-12-05 · nomic-embed-text-v2-moe · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1 --job embed-embedding-models-1-3b12e258ff9b
```

2026-12-05 · nomic-embed-text-v2-moe · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1 --job embed-embedding-models-1-9d0ef8313983
```

2026-12-05 · llama-nemotron-embed-1b-v2 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1 --job embed-embedding-models-1-f7d6885dd908
```

2026-12-05 · llama-nemotron-embed-1b-v2 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1 --job embed-embedding-models-1-ac5aef26274c
```

2026-12-05 · llama-nemotron-embed-1b-v2 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1 --job embed-embedding-models-1-6521f97011e8
```

2026-12-05 · lfm2.5-embedding-350m · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1 --job embed-embedding-models-1-72a2dc93c21e
```

2026-12-05 · lfm2.5-embedding-350m · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1 --job embed-embedding-models-1-c44983e88b0c
```

2026-12-05 · lfm2.5-embedding-350m · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1 --job embed-embedding-models-1-db7682edd575
```

2026-12-05 · granite-embedding-311m-multilingual-r2 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1 --job embed-embedding-models-1-871168ea6822
```

2026-12-05 · granite-embedding-311m-multilingual-r2 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1 --job embed-embedding-models-1-5ee4701fb930
```

2026-12-05 · granite-embedding-311m-multilingual-r2 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1 --job embed-embedding-models-1-6d7cbb2bcbb5
```

2026-12-05 · bge-m3 · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-60a7590d08be
```

2026-12-05 · bge-m3 · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-bb961a212401
```

2026-12-05 · bge-m3 · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-6e07a81f5d74
```

2026-12-05 · embeddinggemma-2 · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-966ee337afb6
```

2026-12-05 · embeddinggemma-2 · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-0c9069efb513
```

2026-12-05 · embeddinggemma-2 · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-e44f8a0eb004
```

2026-12-05 · embeddinggemma-300m · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-47ab5043d97a
```

2026-12-05 · embeddinggemma-300m · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-45e880e2adfa
```

2026-12-05 · embeddinggemma-300m · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-52d24a6df985
```

2026-12-05 · granite-embedding-311m-multilingual-r2 · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-eca1f028cc14
```

2026-12-05 · granite-embedding-311m-multilingual-r2 · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-1aa7b3661eb8
```

2026-12-05 · granite-embedding-311m-multilingual-r2 · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-c53bc9bc73f6
```

2026-12-05 · granite-embedding-english-r2 · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-cc20a782e40f
```

2026-12-05 · granite-embedding-english-r2 · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-e5a08a64da97
```

2026-12-05 · granite-embedding-english-r2 · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-e19ed37fb7f6
```

2026-12-05 · lfm2.5-embedding-350m · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-08c0ab7d883c
```

2026-12-05 · lfm2.5-embedding-350m · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-dbbbf9f972df
```

2026-12-05 · lfm2.5-embedding-350m · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-3b2d22102f80
```

2026-12-05 · llama-nemotron-embed-1b-v2 · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-c143880b6771
```

2026-12-05 · llama-nemotron-embed-1b-v2 · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-a92e620e7775
```

2026-12-05 · llama-nemotron-embed-1b-v2 · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-190db6647eaf
```

2026-12-05 · nomic-embed-text-v2-moe · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-04b69b7dcd42
```

2026-12-05 · nomic-embed-text-v2-moe · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-940b5782c370
```

2026-12-05 · nomic-embed-text-v2-moe · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-2adffa1143b1
```

2026-12-05 · qwen3-embedding-0.6b · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-f355f24c6cca
```

2026-12-05 · qwen3-embedding-0.6b · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-bcd2a5716851
```

2026-12-05 · qwen3-embedding-0.6b · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-af1d46262aaf
```

2026-12-05 · qwen3-embedding-4b · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-307e5002bd0c
```

2026-12-05 · qwen3-embedding-4b · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-d0d2a690f996
```

2026-12-05 · qwen3-embedding-4b · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-202c4f3470b4
```

2026-12-05 · qwen3-embedding-8b · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-e3a38bc91915
```

2026-12-05 · qwen3-embedding-8b · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-addb7bd92165
```

2026-12-05 · qwen3-embedding-8b · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-184915f38855
```

2026-12-05 · snowflake-arctic-embed2 · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-db7cf8f51412
```

2026-12-05 · snowflake-arctic-embed2 · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-49f71a9745da
```

2026-12-05 · snowflake-arctic-embed2 · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-4add20d6028c
```

2026-12-05 · voyage-4-nano · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-60eec540309f
```

2026-12-05 · voyage-4-nano · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-5db683d638e1
```

2026-12-05 · voyage-4-nano · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1 --job embed-embedding-models-1-906d42008477
```

2026-12-05 · nomic-embed-text-v1.5 · lmstudio

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1 --job embed-embedding-models-1-f37bc28b542a
```

2026-12-05 · nomic-embed-text-v1.5 · lmstudio

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1 --job embed-embedding-models-1-feea70f748b6
```

2026-12-05 · nomic-embed-text-v1.5 · lmstudio

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1 --job embed-embedding-models-1-d7666284b687
```

2026-12-05 · nomic-embed-text-v1.5 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1 --job embed-embedding-models-1-cf666a1f5c10
```

2026-12-05 · nomic-embed-text-v1.5 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1 --job embed-embedding-models-1-ae1af5222fd9
```

2026-12-05 · nomic-embed-text-v1.5 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1 --job embed-embedding-models-1-96d51e259910
```

2026-12-05 · nomic-embed-text-v1.5 · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1 --job embed-embedding-models-1-b5353e391d19
```

2026-12-05 · nomic-embed-text-v1.5 · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1 --job embed-embedding-models-1-18e2d3bd4530
```

2026-12-05 · nomic-embed-text-v1.5 · ollama

```sh
llm-eval result-inputs --input docs/results/embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1 --job embed-embedding-models-1-f9f1015098ca
```

</details>

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Task quality | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-06 | qwen3-embedding-8b · lmstudio | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 70.52% on 284 queries, recall@10 83.22%, 24.7 passages/s indexed | 0.04 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | qwen3-embedding-8b · lmstudio | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 95.98% on 24 queries, recall@10 100.00%, 37.4 passages/s indexed | 0.0355 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | qwen3-embedding-8b · lmstudio | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 78.55% on 300 queries, recall@10 92.06%, 12.1 passages/s indexed | 0.0421 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261206T002945Z-cd67d6e2-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | qwen3-embedding-4b · lmstudio | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 66.22% on 284 queries, recall@10 78.57%, 38.5 passages/s indexed | 0.0318 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | qwen3-embedding-4b · lmstudio | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 96.16% on 24 queries, recall@10 100.00%, 55.1 passages/s indexed | 0.0286 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-06 | qwen3-embedding-4b · lmstudio | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 78.48% on 300 queries, recall@10 92.50%, 20.4 passages/s indexed | 0.0317 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261206T000233Z-102b4db2-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | bge-m3 · lmstudio | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 63.13% on 284 queries, recall@10 76.78%, 91.6 passages/s indexed | 0.0185 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | bge-m3 · lmstudio | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.98% on 24 queries, recall@10 100.00%, 102 passages/s indexed | 0.0133 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | bge-m3 · lmstudio | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 64.35% on 300 queries, recall@10 78.34%, 72.2 passages/s indexed | 0.0487 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T235229Z-cd36faec-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen3-embedding-0.6b · lmstudio | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 62.05% on 284 queries, recall@10 75.25%, 80.3 passages/s indexed | 0.02 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen3-embedding-0.6b · lmstudio | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 95.53% on 24 queries, recall@10 100.00%, 88.2 passages/s indexed | 0.0207 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen3-embedding-0.6b · lmstudio | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 69.74% on 300 queries, recall@10 83.43%, 59.6 passages/s indexed | 0.0225 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T234145Z-481e42a9-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | nomic-embed-text-v2-moe · lmstudio | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 65.17% on 284 queries, recall@10 79.93%, 176 passages/s indexed | 0.0208 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | nomic-embed-text-v2-moe · lmstudio | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.68% on 24 queries, recall@10 100.00%, 193 passages/s indexed | 0.00916 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | nomic-embed-text-v2-moe · lmstudio | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 67.35% on 300 queries, recall@10 80.22%, 163 passages/s indexed | 0.0343 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T233540Z-a59bee8e-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | embeddinggemma-2 · lmstudio | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 62.14% on 284 queries, recall@10 73.71%, 83.5 passages/s indexed | 0.0202 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | embeddinggemma-2 · lmstudio | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.76% on 24 queries, recall@10 100.00%, 86.7 passages/s indexed | 0.0134 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | embeddinggemma-2 · lmstudio | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 86.60% on 300 queries, recall@10 95.09%, 69.1 passages/s indexed | 0.0344 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T232614Z-47ce908a-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen3-embedding-8b · koboldcpp | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 70.52% on 284 queries, recall@10 83.22%, 5.42 passages/s indexed | 0.18 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen3-embedding-8b · koboldcpp | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 95.98% on 24 queries, recall@10 100.00%, 5.75 passages/s indexed | 0.219 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen3-embedding-8b · koboldcpp | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 78.55% on 300 queries, recall@10 92.06%, 4.45 passages/s indexed | 0.188 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T214210Z-6cad8dcf-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen3-embedding-4b · koboldcpp | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 66.29% on 284 queries, recall@10 78.56%, 5.74 passages/s indexed | 0.192 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen3-embedding-4b · koboldcpp | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 94.62% on 24 queries, recall@10 100.00%, 6.03 passages/s indexed | 0.219 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen3-embedding-4b · koboldcpp | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 78.69% on 300 queries, recall@10 92.50%, 4.97 passages/s indexed | 0.183 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T201053Z-38736270-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | bge-m3 · koboldcpp | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 63.60% on 284 queries, recall@10 76.66%, 46.1 passages/s indexed | 0.0611 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | bge-m3 · koboldcpp | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.98% on 24 queries, recall@10 100.00%, 52.1 passages/s indexed | 0.0629 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | bge-m3 · koboldcpp | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 64.27% on 300 queries, recall@10 78.01%, 33 passages/s indexed | 0.0334 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T195330Z-9afa3c02-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen3-embedding-0.6b · koboldcpp | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 62.05% on 284 queries, recall@10 75.25%, 5.85 passages/s indexed | 0.214 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen3-embedding-0.6b · koboldcpp | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 95.53% on 24 queries, recall@10 100.00%, 5.76 passages/s indexed | 0.227 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen3-embedding-0.6b · koboldcpp | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 69.74% on 300 queries, recall@10 83.43%, 5.35 passages/s indexed | 0.178 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T183022Z-7feeb9d2-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | granite-embedding-english-r2 · koboldcpp | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 62.44% on 284 queries, recall@10 77.06%, 98.4 passages/s indexed | 0.0562 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | granite-embedding-english-r2 · koboldcpp | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 92.32% on 24 queries, recall@10 100.00%, 102 passages/s indexed | 0.0627 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | granite-embedding-english-r2 · koboldcpp | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 75.92% on 300 queries, recall@10 89.17%, 84.6 passages/s indexed | 0.0242 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T182128Z-04d0644a-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | nomic-embed-text-v2-moe · koboldcpp | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 65.28% on 284 queries, recall@10 79.49%, 114 passages/s indexed | 0.0705 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | nomic-embed-text-v2-moe · koboldcpp | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.13% on 24 queries, recall@10 100.00%, 129 passages/s indexed | 0.0628 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | nomic-embed-text-v2-moe · koboldcpp | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 66.89% on 300 queries, recall@10 80.22%, 113 passages/s indexed | 0.0268 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T181327Z-284d8dce-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | llama-nemotron-embed-1b-v2 · koboldcpp | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 71.06% on 284 queries, recall@10 83.30%, 19.8 passages/s indexed | 0.0862 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | llama-nemotron-embed-1b-v2 · koboldcpp | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.94% on 24 queries, recall@10 100.00%, 20.1 passages/s indexed | 0.0991 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | llama-nemotron-embed-1b-v2 · koboldcpp | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 77.63% on 300 queries, recall@10 90.87%, 18 passages/s indexed | 0.125 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T174132Z-4bd29d68-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | lfm2.5-embedding-350m · koboldcpp | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 61.15% on 284 queries, recall@10 75.47%, 49.7 passages/s indexed | 0.0835 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | lfm2.5-embedding-350m · koboldcpp | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 95.39% on 24 queries, recall@10 100.00%, 52.2 passages/s indexed | 0.0777 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | lfm2.5-embedding-350m · koboldcpp | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 70.34% on 300 queries, recall@10 83.96%, 42.1 passages/s indexed | 0.0396 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T172628Z-122167b5-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | granite-embedding-311m-multilingual-r2 · koboldcpp | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 61.83% on 284 queries, recall@10 76.54%, 97.8 passages/s indexed | 0.0565 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | granite-embedding-311m-multilingual-r2 · koboldcpp | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 93.78% on 24 queries, recall@10 100.00%, 98.1 passages/s indexed | 0.063 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | granite-embedding-311m-multilingual-r2 · koboldcpp | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 70.92% on 300 queries, recall@10 84.36%, 82 passages/s indexed | 0.024 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T171725Z-3ab3e0d1-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | bge-m3 · ollama | retrieval · failed (284 failed warmups) | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 63.13% on 284 queries, recall@10 76.78%, 58.4 passages/s indexed | 0.0321 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | bge-m3 · ollama | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.98% on 24 queries, recall@10 100.00%, 94.1 passages/s indexed | 0.0212 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | bge-m3 · ollama | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 64.35% on 300 queries, recall@10 78.34%, 68 passages/s indexed | 0.0527 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | embeddinggemma-2 · ollama | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 62.14% on 284 queries, recall@10 73.71%, 75.8 passages/s indexed | 0.0359 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | embeddinggemma-2 · ollama | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.76% on 24 queries, recall@10 100.00%, 85.4 passages/s indexed | 0.0256 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | embeddinggemma-2 · ollama | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 86.60% on 300 queries, recall@10 95.09%, 65.6 passages/s indexed | 0.0341 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | embeddinggemma-300m · ollama | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 68.53% on 284 queries, recall@10 81.53%, 87 passages/s indexed | 0.0345 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | embeddinggemma-300m · ollama | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.20% on 24 queries, recall@10 100.00%, 101 passages/s indexed | 0.0161 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | embeddinggemma-300m · ollama | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 78.65% on 300 queries, recall@10 91.62%, 71.3 passages/s indexed | 0.031 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | granite-embedding-311m-multilingual-r2 · ollama | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 61.83% on 284 queries, recall@10 76.54%, 115 passages/s indexed | 0.0329 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | granite-embedding-311m-multilingual-r2 · ollama | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 93.78% on 24 queries, recall@10 100.00%, 129 passages/s indexed | 0.0129 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | granite-embedding-311m-multilingual-r2 · ollama | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 70.92% on 300 queries, recall@10 84.36%, 94.6 passages/s indexed | 0.0287 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | granite-embedding-english-r2 · ollama | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 62.44% on 284 queries, recall@10 77.06%, 116 passages/s indexed | 0.0348 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | granite-embedding-english-r2 · ollama | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 92.32% on 24 queries, recall@10 100.00%, 142 passages/s indexed | 0.027 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | granite-embedding-english-r2 · ollama | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 75.92% on 300 queries, recall@10 89.17%, 98.4 passages/s indexed | 0.0301 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | lfm2.5-embedding-350m · ollama | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 61.18% on 284 queries, recall@10 75.36%, 119 passages/s indexed | 0.0321 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | lfm2.5-embedding-350m · ollama | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 95.39% on 24 queries, recall@10 100.00%, 143 passages/s indexed | 0.0135 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | lfm2.5-embedding-350m · ollama | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 70.15% on 300 queries, recall@10 83.62%, 110 passages/s indexed | 0.0374 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | llama-nemotron-embed-1b-v2 · ollama | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 71.06% on 284 queries, recall@10 83.30%, 95.2 passages/s indexed | 0.0231 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | llama-nemotron-embed-1b-v2 · ollama | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.94% on 24 queries, recall@10 100.00%, 116 passages/s indexed | 0.0254 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | llama-nemotron-embed-1b-v2 · ollama | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 77.63% on 300 queries, recall@10 90.87%, 64.1 passages/s indexed | 0.0758 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | nomic-embed-text-v2-moe · ollama | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 65.17% on 284 queries, recall@10 79.93%, 147 passages/s indexed | 0.0288 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | nomic-embed-text-v2-moe · ollama | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.68% on 24 queries, recall@10 100.00%, 161 passages/s indexed | 0.029 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | nomic-embed-text-v2-moe · ollama | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 67.35% on 300 queries, recall@10 80.22%, 143 passages/s indexed | 0.0347 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen3-embedding-0.6b · ollama | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 62.05% on 284 queries, recall@10 75.25%, 83.5 passages/s indexed | 0.0328 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen3-embedding-0.6b · ollama | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 95.53% on 24 queries, recall@10 100.00%, 92.9 passages/s indexed | 0.0163 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen3-embedding-0.6b · ollama | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 69.74% on 300 queries, recall@10 83.43%, 64.7 passages/s indexed | 0.0498 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen3-embedding-4b · ollama | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 66.22% on 284 queries, recall@10 78.57%, 39.3 passages/s indexed | 0.0324 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen3-embedding-4b · ollama | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 96.16% on 24 queries, recall@10 100.00%, 57.9 passages/s indexed | 0.0241 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen3-embedding-4b · ollama | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 78.48% on 300 queries, recall@10 92.50%, 20.8 passages/s indexed | 0.0328 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen3-embedding-8b · ollama | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 70.52% on 284 queries, recall@10 83.22%, 25.1 passages/s indexed | 0.0402 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen3-embedding-8b · ollama | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 95.98% on 24 queries, recall@10 100.00%, 38.1 passages/s indexed | 0.0393 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | qwen3-embedding-8b · ollama | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 78.55% on 300 queries, recall@10 92.06%, 12.3 passages/s indexed | 0.0413 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | snowflake-arctic-embed2 · ollama | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 66.14% on 284 queries, recall@10 80.24%, 86.9 passages/s indexed | 0.0327 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | snowflake-arctic-embed2 · ollama | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.04% on 24 queries, recall@10 100.00%, 94 passages/s indexed | 0.0245 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | snowflake-arctic-embed2 · ollama | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 70.91% on 300 queries, recall@10 83.51%, 67.9 passages/s indexed | 0.0523 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | voyage-4-nano · ollama | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 72.12% on 284 queries, recall@10 84.98%, 119 passages/s indexed | 0.0307 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | voyage-4-nano · ollama | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 97.17% on 24 queries, recall@10 100.00%, 136 passages/s indexed | 0.0131 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | voyage-4-nano · ollama | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 74.97% on 300 queries, recall@10 86.59%, 98.8 passages/s indexed | 0.0336 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T142154Z-150f9c5f-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | nomic-embed-text-v1.5 · lmstudio | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 61.47% on 284 queries, recall@10 76.30%, 171 passages/s indexed | 0.0208 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | nomic-embed-text-v1.5 · lmstudio | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 92.71% on 24 queries, recall@10 100.00%, 201 passages/s indexed | 0.0144 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | nomic-embed-text-v1.5 · lmstudio | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 70.49% on 300 queries, recall@10 84.29%, 150 passages/s indexed | 0.0231 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T141453Z-0447188b-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | nomic-embed-text-v1.5 · koboldcpp | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 61.47% on 284 queries, recall@10 76.30%, 121 passages/s indexed | 0.0558 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | nomic-embed-text-v1.5 · koboldcpp | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 92.71% on 24 queries, recall@10 100.00%, 126 passages/s indexed | 0.0627 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | nomic-embed-text-v1.5 · koboldcpp | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 70.49% on 300 queries, recall@10 84.29%, 107 passages/s indexed | 0.0236 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T140705Z-70ee9649-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | nomic-embed-text-v1.5 · ollama | retrieval · succeeded | 284 tasks × 3 measured attempts | 852/852 | nDCG@10 61.47% on 284 queries, recall@10 76.30%, 147 passages/s indexed | 0.0255 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | nomic-embed-text-v1.5 · ollama | retrieval · succeeded | 24 tasks × 3 measured attempts | 72/72 | nDCG@10 92.71% on 24 queries, recall@10 100.00%, 178 passages/s indexed | 0.0112 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/raw/measurements.jsonl.gz) |
| 2026-12-05 | nomic-embed-text-v1.5 · ollama | retrieval · succeeded | 300 tasks × 3 measured attempts | 900/900 | nDCG@10 70.49% on 300 queries, recall@10 84.29%, 130 passages/s indexed | 0.0287 | not recorded | not recorded | [Report](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/README.md) · [Config](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/resolved-config.json) · [Manifest](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/manifest.json) · [CSV](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/summary.csv) · [Raw](../../../embedding-models/campaign-20261205T135852Z-4f6e24bc-embed-embedding-models-1/raw/measurements.jsonl.gz) |
