# transcription results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `transcription-raider-windows-run5`. Experiment run: `transcription-transcription-1`. Measured code: `fbe3c87e1a6148f5f64f115afb4b114807cbc9b1`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](transcription-summary.json)

## Transcription measurements

Corpus WER and CER sum substitutions, deletions and insertions before dividing by reference length. Quality uses the first measured repetition per task; errors and missing tasks remain in coverage and are never replaced by later successes. Rates describe returned transcripts; compare coverage alongside the rates. CER excludes spaces.

RTF is total successful request wall seconds divided by the corresponding decoded audio seconds over all measured repetitions. The request includes audio preparation, wrapper startup, model loading and transcription. Warmups and errors are excluded from rates and timings, and remain in raw records. Synthetic fixtures measure no speech quality or model performance.

| Job | Category | Scored / planned tasks | Errors / missing tasks | Corpus WER | Corpus CER | Word S / D / I | RTF |
|---|---|---:|---:|---:|---:|---:|---:|
| transcription-transcription-1-74350ec7a244 | all categories | 9 / 9 | 0 / 0 | 0.0572687 | 0.0223124 | 11 / 2 / 0 | 0.0553045 |
| transcription-transcription-1-74350ec7a244 | read-audiobook | 8 / 8 | 0 / 0 | 0.0634146 | 0.0243632 | 11 / 2 / 0 | 0.0557482 |
| transcription-transcription-1-74350ec7a244 | speech-address | 1 / 1 | 0 / 0 | 0 | 0 | 0 / 0 / 0 | 0.051821 |
| transcription-transcription-1-ed72236227f8 | all categories | 9 / 9 | 0 / 0 | 0.0440529 | 0.0294118 | 9 / 1 / 0 | 1.05361 |
| transcription-transcription-1-ed72236227f8 | read-audiobook | 8 / 8 | 0 / 0 | 0.0487805 | 0.0321152 | 9 / 1 / 0 | 1.05745 |
| transcription-transcription-1-ed72236227f8 | speech-address | 1 / 1 | 0 / 0 | 0 | 0 | 0 / 0 / 0 | 1.02354 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| granite | raider-windows | windows-11-native | ollama-audio-cli | granite-speech-5.0-2b-q8_0 | succeeded |
| whisper | raider-windows | windows-11-native | openai-whisper | whisper-large-v3-float16 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| ollama-audio-cli | granite-speech-5.0-2b-q8_0 | read-audiobook | 24 | 0 | unavailable | unavailable | 0.5736 | unavailable | `74350ec7a244` |
| ollama-audio-cli | granite-speech-5.0-2b-q8_0 | speech-address | 3 | 0 | unavailable | unavailable | 0.564 | unavailable | `74350ec7a244` |
| openai-whisper | whisper-large-v3-float16 | read-audiobook | 24 | 0 | unavailable | unavailable | 11.2 | unavailable | `ed72236227f8` |
| openai-whisper | whisper-large-v3-float16 | speech-address | 3 | 0 | unavailable | unavailable | 11.26 | unavailable | `ed72236227f8` |

![Request latency](../../../../diagrams/results/transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
