# transcription on raider-windows

[Setup evidence](../README.md) · [Results index](../../README.md)

**One recent run** · 2026-12-03 · gemma4-e4b on ollama-api-audio. 9 tasks × 3 measured attempts. 27/27 requests completed and unscored checks passed.

[Report](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/README.md) · [Config](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/resolved-config.json) · [CSV](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/summary.csv) · [Raw](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/raw/measurements.jsonl.gz)

## Reproduce a run

Choose a dated report in the table. The manifest pins the code revision. Config records the planned job, input hashes and launch settings. CSV contains category summaries. Raw contains the published measurements. Some older bundles omit artifacts or runtime details. Local paths have been removed.

[Read the reproduction recipe](../../../../REPRODUCE.md) · [Download the comparison manifest](transcription.json).

For the newest listed job (gemma4-e4b) run this from the repository root.

```sh
llm-eval result-inputs --input docs/results/transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1 --job transcription-transcription-1-801cc6ae0a7a
```

## Run history

One row per published job, newest first. A completed request can still fail its check. Output-cap and reload conditions can differ between rows. Use a matched group for a controlled comparison. Projection rows count candidate settings. Legal jobs expose aggregate evidence by cohort.

| Date | Model / runtime | Mode and status | Actual workload | Completed | Checks passed | Median wall s | First visible text s | Backend decode tok/s | Evidence |
|---|---|---|---|---:|---:|---:|---:|---:|---|
| 2026-12-03 | gemma4-e4b · ollama-api-audio | transcribe · succeeded | 9 tasks × 3 measured attempts | 27/27 | unscored | 0.393 | not recorded | not recorded | [Report](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/README.md) · [Config](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/resolved-config.json) · [Manifest](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/manifest.json) · [CSV](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/summary.csv) · [Raw](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | lfm3-audio-2b · ollama-api-audio | transcribe · succeeded | 9 tasks × 3 measured attempts | 27/27 | unscored | 0.355 | not recorded | not recorded | [Report](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/README.md) · [Config](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/resolved-config.json) · [Manifest](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/manifest.json) · [CSV](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/summary.csv) · [Raw](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/raw/measurements.jsonl.gz) |
| 2026-12-03 | whisper-large-v3-turbo-float16 · openai-whisper | transcribe · succeeded | 9 tasks × 3 measured attempts | 27/27 | unscored | 6.8 | not recorded | not recorded | [Report](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/README.md) · [Config](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/resolved-config.json) · [Manifest](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/manifest.json) · [CSV](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/summary.csv) · [Raw](../../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | granite-speech-5.0-2b-q8_0 · ollama-audio-cli | transcribe · succeeded | 9 tasks × 3 measured attempts | 27/27 | unscored | 0.569 | not recorded | not recorded | [Report](../../../transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/README.md) · [Config](../../../transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/resolved-config.json) · [Manifest](../../../transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/manifest.json) · [CSV](../../../transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/summary.csv) · [Raw](../../../transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/raw/measurements.jsonl.gz) |
| 2026-12-02 | whisper-large-v3-float16 · openai-whisper | transcribe · succeeded | 9 tasks × 3 measured attempts | 27/27 | unscored | 11.2 | not recorded | not recorded | [Report](../../../transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/README.md) · [Config](../../../transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/resolved-config.json) · [Manifest](../../../transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/manifest.json) · [CSV](../../../transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/summary.csv) · [Raw](../../../transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/raw/measurements.jsonl.gz) |
