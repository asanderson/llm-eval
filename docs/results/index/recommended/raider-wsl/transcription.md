# transcription on raider-wsl

[Setup evidence](../README.md) · [Results index](../../README.md)

### Same 9 clips · 5 measured jobs

Word-error rate (WER) counts word edits per reference word. Real-time factor (RTF) is processing seconds per second of audio. Lower values are better for both. Jobs below share the scored clips, reference hashes, suite, normalization and planned request count. Each row describes its complete pipeline.

| Model and runtime | Word errors / reference words | WER | RTF | Source |
|---|---:|---:|---:|---|
| whisper-large-v3-float16 · openai-whisper | 10/227 | 4.41% | 0.981 | [Report](../../../transcription/campaign-20261224T020825Z-ed91db93-transcription-transcription-1/README.md) |
| whisper-large-v3-turbo-float16 · openai-whisper | 12/227 | 5.29% | 0.566 | [Report](../../../transcription/campaign-20261224T021600Z-f01afd1e-transcription-transcription-1/README.md) |
| granite-speech-5.0-2b-q8_0 · ollama-audio-cli | 13/227 | 5.73% | 0.031 | [Report](../../../transcription/campaign-20261224T022112Z-cc522e10-transcription-transcription-1/README.md) |
| gemma4-e4b · ollama-api-audio | 15/227 | 6.61% | 0.034 | [Report](../../../transcription/campaign-20261224T022347Z-966ab781-transcription-transcription-1/README.md) |
| lfm3-audio-2b · ollama-api-audio | 76/227 | 33.48% | 0.020 | [Report](../../../transcription/campaign-20261224T022523Z-1a754d40-transcription-transcription-1/README.md) |

![Word-error rate versus real-time factor for the pipelines in the preceding table.](../../../../../diagrams/results/summary/transcription-raider-wsl-2b034ff7c8b6.png)

Use fresh speakers and recordings to assess whether small error differences generalize.

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](transcription.json).

For the newest listed job (lfm3-audio) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/transcription/campaign-20261224T022523Z-1a754d40-transcription-transcription-1 --job transcription-transcription-1-fc4a809496fa
```

<details><summary>Copy the input command for another job</summary>

2026-12-24 · gemma4-e4b · ollama-api-audio

```sh
llm-eval result-inputs --input docs/results/transcription/campaign-20261224T022347Z-966ab781-transcription-transcription-1 --job transcription-transcription-1-189655fbcf45
```

2026-12-24 · granite-speech-5.0-2b-q8_0 · ollama-audio-cli

```sh
llm-eval result-inputs --input docs/results/transcription/campaign-20261224T022112Z-cc522e10-transcription-transcription-1 --job transcription-transcription-1-83bc1a6a2e24
```

2026-12-24 · whisper-large-v3-turbo-float16 · openai-whisper

```sh
llm-eval result-inputs --input docs/results/transcription/campaign-20261224T021600Z-f01afd1e-transcription-transcription-1 --job transcription-transcription-1-e8c85df2cd43
```

2026-12-24 · whisper-large-v3-float16 · openai-whisper

```sh
llm-eval result-inputs --input docs/results/transcription/campaign-20261224T020825Z-ed91db93-transcription-transcription-1 --job transcription-transcription-1-b28c460f44dc
```

</details>

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Task quality | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-24 | lfm3-audio-2b · ollama-api-audio | transcribe · succeeded | 9 tasks × 3 measured attempts | 27/27 | WER 33.48% (76/227 words), 9/9 clips scored, RTF 0.020 | 0.211 | not recorded | not recorded | [Report](../../../transcription/campaign-20261224T022523Z-1a754d40-transcription-transcription-1/README.md) · [Config](../../../transcription/campaign-20261224T022523Z-1a754d40-transcription-transcription-1/resolved-config.json) · [Manifest](../../../transcription/campaign-20261224T022523Z-1a754d40-transcription-transcription-1/manifest.json) · [CSV](../../../transcription/campaign-20261224T022523Z-1a754d40-transcription-transcription-1/summary.csv) · [Raw](../../../transcription/campaign-20261224T022523Z-1a754d40-transcription-transcription-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | gemma4-e4b · ollama-api-audio | transcribe · succeeded | 9 tasks × 3 measured attempts | 27/27 | WER 6.61% (15/227 words), 9/9 clips scored, RTF 0.034 | 0.331 | not recorded | not recorded | [Report](../../../transcription/campaign-20261224T022347Z-966ab781-transcription-transcription-1/README.md) · [Config](../../../transcription/campaign-20261224T022347Z-966ab781-transcription-transcription-1/resolved-config.json) · [Manifest](../../../transcription/campaign-20261224T022347Z-966ab781-transcription-transcription-1/manifest.json) · [CSV](../../../transcription/campaign-20261224T022347Z-966ab781-transcription-transcription-1/summary.csv) · [Raw](../../../transcription/campaign-20261224T022347Z-966ab781-transcription-transcription-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | granite-speech-5.0-2b-q8_0 · ollama-audio-cli | transcribe · succeeded | 9 tasks × 3 measured attempts | 27/27 | WER 5.73% (13/227 words), 9/9 clips scored, RTF 0.031 | 0.293 | not recorded | not recorded | [Report](../../../transcription/campaign-20261224T022112Z-cc522e10-transcription-transcription-1/README.md) · [Config](../../../transcription/campaign-20261224T022112Z-cc522e10-transcription-transcription-1/resolved-config.json) · [Manifest](../../../transcription/campaign-20261224T022112Z-cc522e10-transcription-transcription-1/manifest.json) · [CSV](../../../transcription/campaign-20261224T022112Z-cc522e10-transcription-transcription-1/summary.csv) · [Raw](../../../transcription/campaign-20261224T022112Z-cc522e10-transcription-transcription-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | whisper-large-v3-turbo-float16 · openai-whisper | transcribe · succeeded | 9 tasks × 3 measured attempts | 27/27 | WER 5.29% (12/227 words), 9/9 clips scored, RTF 0.566 | 6.2 | not recorded | not recorded | [Report](../../../transcription/campaign-20261224T021600Z-f01afd1e-transcription-transcription-1/README.md) · [Config](../../../transcription/campaign-20261224T021600Z-f01afd1e-transcription-transcription-1/resolved-config.json) · [Manifest](../../../transcription/campaign-20261224T021600Z-f01afd1e-transcription-transcription-1/manifest.json) · [CSV](../../../transcription/campaign-20261224T021600Z-f01afd1e-transcription-transcription-1/summary.csv) · [Raw](../../../transcription/campaign-20261224T021600Z-f01afd1e-transcription-transcription-1/raw/measurements.jsonl.gz) |
| 2026-12-24 | whisper-large-v3-float16 · openai-whisper | transcribe · succeeded | 9 tasks × 3 measured attempts | 27/27 | WER 4.41% (10/227 words), 9/9 clips scored, RTF 0.981 | 10.3 | not recorded | not recorded | [Report](../../../transcription/campaign-20261224T020825Z-ed91db93-transcription-transcription-1/README.md) · [Config](../../../transcription/campaign-20261224T020825Z-ed91db93-transcription-transcription-1/resolved-config.json) · [Manifest](../../../transcription/campaign-20261224T020825Z-ed91db93-transcription-transcription-1/manifest.json) · [CSV](../../../transcription/campaign-20261224T020825Z-ed91db93-transcription-transcription-1/summary.csv) · [Raw](../../../transcription/campaign-20261224T020825Z-ed91db93-transcription-transcription-1/raw/measurements.jsonl.gz) |
