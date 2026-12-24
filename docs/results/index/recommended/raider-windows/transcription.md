# transcription on raider-windows

[Setup evidence](../README.md) · [Results index](../../README.md)

### Same 9 clips · 6 measured jobs

Word-error rate (WER) counts word edits per reference word. Real-time factor (RTF) is processing seconds per second of audio. Lower values are better for both. Jobs below share the scored clips, reference hashes, suite, normalization and planned request count. Each row describes its complete pipeline.

| Model and runtime | Word errors / reference words | WER | RTF | Source |
|---|---:|---:|---:|---|
| whisper-large-v3-float16 · openai-whisper | 10/227 | 4.41% | 1.054 | [Report](../../../transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/README.md) |
| whisper-large-v3-turbo-float16 · openai-whisper | 12/227 | 5.29% | 0.632 | [Report](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/README.md) |
| granite-speech-5.0-2b-q8_0 · ollama-audio-cli | 13/227 | 5.73% | 0.055 | [Report](../../../transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/README.md) |
| gemma4-e4b · ollama-api-audio | 15/227 | 6.61% | 0.040 | [Report](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/README.md) |
| gemma4-e4b · ollama-api-audio | 16/227 | 7.05% | 0.054 | [Report](../../../transcription/campaign-20261224T030137Z-70b9c1d7-transcription-transcription-1/README.md) |
| lfm3-audio-2b · ollama-api-audio | 76/227 | 33.48% | 0.033 | [Report](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/README.md) |

![Word-error rate versus real-time factor for the pipelines in the preceding table.](../../../../../diagrams/results/summary/transcription-raider-windows-2b034ff7c8b6.png)

Use fresh speakers and recordings to assess whether small error differences generalize.

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](transcription.json).

For the newest listed job (gemma4-e4b) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/transcription/campaign-20261224T030137Z-70b9c1d7-transcription-transcription-1 --job transcription-transcription-1-801cc6ae0a7a
```

<details><summary>Copy the input command for another job</summary>

2026-12-03 · gemma4-e4b · ollama-api-audio

```sh
llm-eval result-inputs --input docs/results/transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1 --job transcription-transcription-1-801cc6ae0a7a
```

2026-12-03 · lfm3-audio-2b · ollama-api-audio

```sh
llm-eval result-inputs --input docs/results/transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1 --job transcription-transcription-1-1f3fa72fecd8
```

2026-12-03 · whisper-large-v3-turbo-float16 · openai-whisper

```sh
llm-eval result-inputs --input docs/results/transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1 --job transcription-transcription-1-47804539b139
```

2026-12-02 · granite-speech-5.0-2b-q8_0 · ollama-audio-cli

```sh
llm-eval result-inputs --input docs/results/transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1 --job transcription-transcription-1-74350ec7a244
```

2026-12-02 · whisper-large-v3-float16 · openai-whisper

```sh
llm-eval result-inputs --input docs/results/transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1 --job transcription-transcription-1-ed72236227f8
```

</details>

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Task quality | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-24 | gemma4-e4b · ollama-api-audio | transcribe · succeeded | 9 tasks × 3 measured attempts | 27/27 | WER 7.05% (16/227 words), 9/9 clips scored, RTF 0.054 | 0.536 | not recorded | not recorded | [Report](../../../transcription/campaign-20261224T030137Z-70b9c1d7-transcription-transcription-1/README.md) · [Config](../../../transcription/campaign-20261224T030137Z-70b9c1d7-transcription-transcription-1/resolved-config.json) · [Manifest](../../../transcription/campaign-20261224T030137Z-70b9c1d7-transcription-transcription-1/manifest.json) · [CSV](../../../transcription/campaign-20261224T030137Z-70b9c1d7-transcription-transcription-1/summary.csv) · [Raw](../../../transcription/campaign-20261224T030137Z-70b9c1d7-transcription-transcription-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | gemma4-e4b · ollama-api-audio | transcribe · succeeded | 9 tasks × 3 measured attempts | 27/27 | WER 6.61% (15/227 words), 9/9 clips scored, RTF 0.040 | 0.393 | not recorded | not recorded | [Report](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/README.md) · [Config](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/resolved-config.json) · [Manifest](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/manifest.json) · [CSV](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/summary.csv) · [Raw](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | lfm3-audio-2b · ollama-api-audio | transcribe · succeeded | 9 tasks × 3 measured attempts | 27/27 | WER 33.48% (76/227 words), 9/9 clips scored, RTF 0.033 | 0.355 | not recorded | not recorded | [Report](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/README.md) · [Config](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/resolved-config.json) · [Manifest](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/manifest.json) · [CSV](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/summary.csv) · [Raw](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | whisper-large-v3-turbo-float16 · openai-whisper | transcribe · succeeded | 9 tasks × 3 measured attempts | 27/27 | WER 5.29% (12/227 words), 9/9 clips scored, RTF 0.632 | 6.8 | not recorded | not recorded | [Report](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/README.md) · [Config](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/resolved-config.json) · [Manifest](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/manifest.json) · [CSV](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/summary.csv) · [Raw](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | granite-speech-5.0-2b-q8_0 · ollama-audio-cli | transcribe · succeeded | 9 tasks × 3 measured attempts | 27/27 | WER 5.73% (13/227 words), 9/9 clips scored, RTF 0.055 | 0.569 | not recorded | not recorded | [Report](../../../transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/README.md) · [Config](../../../transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/resolved-config.json) · [Manifest](../../../transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/manifest.json) · [CSV](../../../transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/summary.csv) · [Raw](../../../transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | whisper-large-v3-float16 · openai-whisper | transcribe · succeeded | 9 tasks × 3 measured attempts | 27/27 | WER 4.41% (10/227 words), 9/9 clips scored, RTF 1.054 | 11.2 | not recorded | not recorded | [Report](../../../transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/README.md) · [Config](../../../transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/resolved-config.json) · [Manifest](../../../transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/manifest.json) · [CSV](../../../transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/summary.csv) · [Raw](../../../transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/raw/measurements.jsonl.gz) |
