# Model: lfm3-audio-2b

[Results index](../README.md) · [Executive summary](../../README.md)

2 published result(s). Generated from the published bundles by `llm-eval index-results`; do not edit by hand. Ranges are the lowest and highest category medians of a job. Cut at cap / invalid / wrong counts requests of the latest attempt, warmups excluded: cut at cap is an invalid reply with finish reason `length`, invalid is a complete reply in the wrong format and wrong is a valid reply that fails the quality check; the first two are part of Errors, and a dash marks a job without request rows. Task-specific quality uses the experiment scorer and its stated denominator. Other quality and decision counts describe applicable checks.

| Date | Experiment | Hardware | Harness | Model | Precision | Case | Output cap | Status | Requests | Errors | Cut at cap / invalid / wrong | Median wall s | Output tok/s | Quality | Decisions | Report |
|---|---|---|---|---|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---|
| [2026-12-24](../date/2026-12-24.md) | [transcription](../experiment/transcription.md) | [raider-wsl](../hardware/raider-wsl.md) | [ollama-api-audio](../harness/ollama-api-audio.md) | [lfm3-audio-2b](../model/lfm3-audio-2b.md) | – | lfm3-audio | – | succeeded | 27 | 0 | 0 / 0 / 0 | 0.21–0.231 | – | WER 33.48% (76/227 words), 9/9 clips scored, RTF 0.020 | – | [report](../../transcription/campaign-20261224T022523Z-1a754d40-transcription-transcription-1/README.md) |
| [2026-12-03](../date/2026-12-03.md) | [transcription](../experiment/transcription.md) | [raider-windows](../hardware/raider-windows.md) | [ollama-api-audio](../harness/ollama-api-audio.md) | [lfm3-audio-2b](../model/lfm3-audio-2b.md) | – | lfm3-audio | – | succeeded | 27 | 0 | 0 / 0 / 0 | 0.345–0.357 | – | WER 33.48% (76/227 words), 9/9 clips scored, RTF 0.033 | – | [report](../../transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/README.md) |
