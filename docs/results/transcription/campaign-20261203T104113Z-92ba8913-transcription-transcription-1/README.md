# transcription results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `transcription-raider-windows-run12`. Experiment run: `transcription-transcription-1`. Measured code: `2e83eb4ca978d47ffefcb2851166adcaa498f252`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](transcription-summary.json)

## Transcription measurements

Corpus WER and CER sum substitutions, deletions and insertions before dividing by reference length. Quality uses the first measured repetition per task; errors and missing tasks remain in coverage and are never replaced by later successes. Rates describe returned transcripts; compare coverage alongside the rates. CER excludes spaces.

RTF is total successful request wall seconds divided by the corresponding decoded audio seconds over all measured repetitions. The request includes audio preparation, wrapper startup, model loading and transcription. Warmups and errors are excluded from rates and timings, and remain in raw records. Synthetic fixtures measure no speech quality or model performance.

| Job | Category | Scored / planned tasks | Errors / missing tasks | Corpus WER | Corpus CER | Word S / D / I | RTF |
|---|---|---:|---:|---:|---:|---:|---:|
| transcription-transcription-1-1f3fa72fecd8 | all categories | 9 / 9 | 0 / 0 | 0.334802 | 0.303245 | 8 / 67 / 1 | 0.0332853 |
| transcription-transcription-1-1f3fa72fecd8 | read-audiobook | 8 / 8 | 0 / 0 | 0.370732 | 0.331118 | 8 / 67 / 1 | 0.0335999 |
| transcription-transcription-1-1f3fa72fecd8 | speech-address | 1 / 1 | 0 / 0 | 0 | 0 | 0 / 0 / 0 | 0.030816 |
| transcription-transcription-1-47804539b139 | all categories | 9 / 9 | 0 / 0 | 0.0528634 | 0.0344828 | 11 / 1 / 0 | 0.631515 |
| transcription-transcription-1-47804539b139 | read-audiobook | 8 / 8 | 0 / 0 | 0.0585366 | 0.0376523 | 11 / 1 / 0 | 0.632786 |
| transcription-transcription-1-47804539b139 | speech-address | 1 / 1 | 0 / 0 | 0 | 0 | 0 / 0 / 0 | 0.621533 |
| transcription-transcription-1-801cc6ae0a7a | all categories | 9 / 9 | 0 / 0 | 0.0660793 | 0.0344828 | 12 / 3 / 0 | 0.0395977 |
| transcription-transcription-1-801cc6ae0a7a | read-audiobook | 8 / 8 | 0 / 0 | 0.0731707 | 0.0376523 | 12 / 3 / 0 | 0.0402452 |
| transcription-transcription-1-801cc6ae0a7a | speech-address | 1 / 1 | 0 / 0 | 0 | 0 | 0 / 0 / 0 | 0.034515 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| gemma4-e4b | raider-windows | windows-11-native | ollama-api-audio | gemma4-e4b | succeeded |
| lfm3-audio | raider-windows | windows-11-native | ollama-api-audio | lfm3-audio-2b | succeeded |
| whisper-turbo | raider-windows | windows-11-native | openai-whisper | whisper-large-v3-turbo-float16 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama-api-audio | gemma4-e4b | read-audiobook | 24 | 0 | unavailable | unavailable | 0.3954 | unavailable | `801cc6ae0a7a` |
| ollama-api-audio | gemma4-e4b | speech-address | 3 | 0 | unavailable | unavailable | 0.3772 | unavailable | `801cc6ae0a7a` |
| ollama-api-audio | lfm3-audio-2b | read-audiobook | 24 | 0 | unavailable | unavailable | 0.3567 | unavailable | `1f3fa72fecd8` |
| ollama-api-audio | lfm3-audio-2b | speech-address | 3 | 0 | unavailable | unavailable | 0.3451 | unavailable | `1f3fa72fecd8` |
| openai-whisper | whisper-large-v3-turbo-float16 | read-audiobook | 24 | 0 | unavailable | unavailable | 6.798 | unavailable | `47804539b139` |
| openai-whisper | whisper-large-v3-turbo-float16 | speech-address | 3 | 0 | unavailable | unavailable | 6.849 | unavailable | `47804539b139` |

![Request latency](../../../../diagrams/results/transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
