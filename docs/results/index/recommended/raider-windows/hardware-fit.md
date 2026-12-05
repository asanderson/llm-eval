# hardware-fit on raider-windows

[Setup evidence](../README.md) · [Results index](../../README.md)

## Can the model run here?

| Model and runtime | Job status | Completed | Checks passed | Prompt tokens observed | Time until text appears (median s) | Placement evidence | Source |
|---|---|---:|---:|---:|---:|---|---|
| medgemma2-e4b-q8_0 · KoboldCpp | failed | 27/27 | 6/27 | 23–46 | 0.582 | 43 of 43 layers reported on GPU | [Report](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/README.md) |
| medgemma2-e4b-q8_0 · LM Studio | failed | 27/27 | 18/27 | 30–53 | 1.94 | layer placement unknown | [Report](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/README.md) |
| medgemma2-e4b-q8_0 · Ollama | failed | 27/27 | 18/27 | 30–53 | 1.84 | 43 of 43 layers reported on GPU | [Report](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/README.md) |
| gpt-oss-20b-mxfp4 · KoboldCpp | succeeded | 27/27 | 15/27 | 33–57 | 0.574 | 25 of 25 layers reported on GPU | [Report](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/README.md) |
| gpt-oss-20b-mxfp4 · LM Studio | succeeded | 27/27 | 24/27 | 79–103 | 0.505 | fit inferred from device memory, layer count unknown | [Report](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/README.md) |
| gpt-oss-20b-mxfp4 · Ollama | succeeded | 27/27 | 24/27 | 79–103 | 0.419 | 25 of 25 layers reported on GPU | [Report](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/README.md) |

## Memory at the tested prompts

Device-wide memory includes other processes. The reserve is the minimum free memory the experiment requests. Each peak covers the whole job, across prompt lengths.

| Date / model / runtime | Prompt tokens observed | Context window requested (tokens) | Peak used / total (MiB) | Reserve (MiB) | Fit verdict |
|---|---:|---:|---:|---:|---|
| 2026-12-04 · medgemma2-e4b-q8_0 · koboldcpp | 23–46 | 4096 | 7319 / 24463 | 2048 | not_assessed |
| 2026-12-04 · medgemma2-e4b-q8_0 · lmstudio | 30–53 | 4096 | 6611 / 24463 | 2048 | not_assessed |
| 2026-12-04 · medgemma2-e4b-q8_0 · ollama | 30–53 | 4096 | 6613 / 24463 | 2048 | not_assessed |
| 2026-12-04 · gpt-oss-20b-mxfp4 · koboldcpp | 33–57 | 4096 | 13356 / 24463 | 2048 | in_vram |
| 2026-12-04 · gpt-oss-20b-mxfp4 · lmstudio | 79–103 | 4096 | 12787 / 24463 | 2048 | in_vram |
| 2026-12-04 · gpt-oss-20b-mxfp4 · ollama | 79–103 | 4096 | 12776 / 24463 | 2048 | in_vram |

![Free GPU memory at the sampled job peak across the short prompt ranges listed above.](../../../../../diagrams/results/summary/hardware-fit-raider-windows.png)

## Matched model comparisons

A group changes the model package within one publication on one hardware configuration and runtime. The suite hashes, exact prompts, measured repetitions, scorer code and recorded request settings must match. The package includes its tokenizer and template. Failed jobs and runs with incomplete controls remain in the run history.

No two successful model packages have complete matching controls in these bundles.

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](hardware-fit.json).

For the newest listed job (medgemma2-e4b-q8_0-koboldcpp) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1 --job fit-hardware-fit-1-c80026de3b59
```

<details><summary>Copy the input command for another job</summary>

2026-12-04 · medgemma2-e4b-q8_0 · lmstudio

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1 --job fit-hardware-fit-1-02af95d1512b
```

2026-12-04 · medgemma2-e4b-q8_0 · ollama

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1 --job fit-hardware-fit-1-aa2ebcbf6f59
```

2026-12-04 · gpt-oss-20b-mxfp4 · koboldcpp

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1 --job fit-hardware-fit-1-8587148155bf
```

2026-12-04 · gpt-oss-20b-mxfp4 · lmstudio

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1 --job fit-hardware-fit-1-ac8e9fc2194f
```

2026-12-04 · gpt-oss-20b-mxfp4 · ollama

```sh
llm-eval result-inputs --input docs/results/hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1 --job fit-hardware-fit-1-6606b76c7d4d
```

</details>

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Checks passed | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-04 | medgemma2-e4b-q8_0 · koboldcpp | measured · failed | 9 tasks × 3 measured attempts | 27/27 | 6/27 | 1.5 | 0.582 | not recorded | [Report](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-04 | medgemma2-e4b-q8_0 · lmstudio | measured · failed | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.96 | 1.94 | not recorded | [Report](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-04 | medgemma2-e4b-q8_0 · ollama | measured · failed | 9 tasks × 3 measured attempts | 27/27 | 18/27 | 1.88 | 1.84 | 114 | [Report](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261204T134548Z-10e4ab89-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-04 | gpt-oss-20b-mxfp4 · koboldcpp | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 15/27 | 0.574 | 0.574 | not recorded | [Report](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-04 | gpt-oss-20b-mxfp4 · lmstudio | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.511 | 0.505 | not recorded | [Report](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
| 2026-12-04 | gpt-oss-20b-mxfp4 · ollama | measured · succeeded | 9 tasks × 3 measured attempts | 27/27 | 24/27 | 0.424 | 0.419 | 199 | [Report](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/README.md) · [Config](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/resolved-config.json) · [Manifest](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/manifest.json) · [CSV](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/summary.csv) · [Raw](../../../hardware-fit/campaign-20261204T133648Z-f313683c-fit-hardware-fit-1/raw/measurements.jsonl.gz) |
