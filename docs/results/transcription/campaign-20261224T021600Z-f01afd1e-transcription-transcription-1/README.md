# transcription results

Status: **complete**. Synthetic fixtures: **false**.

Campaign: `transcription-wsl-whisper-turbo`. Experiment run: `transcription-transcription-1`. Measured code: `e5fc66944760d696916c91e8fe11e617b89e1e1f`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

[Experiment-specific measurements](transcription-summary.json)

## Transcription measurements

Corpus WER and CER sum substitutions, deletions and insertions before dividing by reference length. Quality uses the first measured repetition per task; errors and missing tasks remain in coverage and are never replaced by later successes. Rates describe returned transcripts; compare coverage alongside the rates. CER excludes spaces.

RTF is total successful request wall seconds divided by the corresponding decoded audio seconds over all measured repetitions. The request includes audio preparation, wrapper startup, model loading and transcription. Warmups and errors are excluded from rates and timings, and remain in raw records. Synthetic fixtures measure no speech quality or model performance.

| Job | Category | Scored / planned tasks | Errors / missing tasks | Corpus WER | Corpus CER | Word S / D / I | RTF |
|---|---|---:|---:|---:|---:|---:|---:|
| transcription-transcription-1-e8c85df2cd43 | all categories | 9 / 9 | 0 / 0 | 0.0528634 | 0.0344828 | 11 / 1 / 0 | 0.566397 |
| transcription-transcription-1-e8c85df2cd43 | read-audiobook | 8 / 8 | 0 / 0 | 0.0585366 | 0.0376523 | 11 / 1 / 0 | 0.565648 |
| transcription-transcription-1-e8c85df2cd43 | speech-address | 1 / 1 | 0 / 0 | 0 | 0 | 0 / 0 / 0 | 0.572277 |

## Configuration coverage

| Case | Hardware | OS | Harness | Model | Status |
|---|---|---|---|---|---|
| whisper-turbo | raider-wsl | windows-11-wsl2-ubuntu-26.04 | openai-whisper | whisper-large-v3-turbo-float16 | succeeded |

## Measurements by harness and model

| Harness | Model | Category | Requests | Errors or missing | Quality passes | Decision accuracy | Median seconds | Output tokens/s | Job |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| openai-whisper | whisper-large-v3-turbo-float16 | read-audiobook | 24 | 0 | unavailable | unavailable | 6.161 | unavailable | `e8c85df2cd43` |
| openai-whisper | whisper-large-v3-turbo-float16 | speech-address | 3 | 0 | unavailable | unavailable | 6.282 | unavailable | `e8c85df2cd43` |

![Request latency](../../../../diagrams/results/transcription/campaign-20261224T021600Z-f01afd1e-transcription-transcription-1/latency.png)

## Interpretation and reproduction

Warmups and superseded attempts remain in raw data and are excluded from summaries. Each job/category is a separate cohort. Missing values remain unknown. Replay cost and generation latency are estimates; an offline oracle is an upper bound. LiveBench upstream grades are exported separately as judgment and benchmark summary records, not relabeled as local smoke scores.

Use the measured code revision and resolved configuration to reconstruct the campaign with your local artifact paths and credential references. Verify the recorded input hashes. Run `llm-eval plan --campaign YOUR_CAMPAIGN.json` before `llm-eval run --campaign YOUR_CAMPAIGN.json`. Synthetic results do not establish model quality or hardware performance.
