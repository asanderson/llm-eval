# Local transcription campaign templates

Choose [native Windows](raider-windows/campaign.json), [WSL Ubuntu](raider-wsl/campaign.json), or [native Ubuntu](raider-ubuntu/campaign.json). Each template uses the existing Raider hardware profile and the shared physical host identifier `raider`; run it only in its matching prepared worker environment.

Copy the selected campaign and inventory to ignored `configs/local/`, preserving their relationship, and replace the campaign's case aliases with paths to your completed local transcription cases. For example, a campaign and `whisper.json` in the same directory use `"cases": ["whisper.json"]`. Set absolute suite/checkpoint/wrapper paths in copied cases. The default selection names the shipped Whisper template, which deliberately requires supplied media, a local checkpoint and exact provenance before execution.

The Windows and WSL inventory templates both require a `lock_root`. Replace their markers with path spellings that name the same underlying Windows directory, for example `C:/llm-eval-locks` on Windows and `/mnt/c/llm-eval-locks` in WSL. Do not use separate lock directories for two workers on the same laptop. The native Ubuntu inventory uses the existing default reservation path.

Then run:

```bash
python -m llm_eval plan --campaign configs/local/transcription/campaign.json
python -m llm_eval run --campaign configs/local/transcription/campaign.json
```

For a deterministic check without installed models or recordings, run [the synthetic campaign](../../../campaigns/transcription-smoke.json). Its silent transport files and fixed mock responses are explicitly not a speech benchmark.

See the [experiment guide](../../../experiments/transcription/README.md) for optional Whisper setup, IBM Granite Speech in Ollama, external Cohere/local ASR wrappers, MP4 decoding, normalization, timing boundaries and report coverage.
