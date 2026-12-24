# Candidate models for transcription

Review of 2026-12-08 for the [transcription experiment](../../experiments/transcription/README.md). It is the first candidate review for this experiment. [Candidate models](../MODEL_CANDIDATES.md) has the reviews for the other experiments and explains how to repeat a review. An independent check re-read the figures of most rows. Its corrections are applied here, and the five models it found are listed under [Found by the check](#found-by-the-check-not-yet-reviewed).

**What the experiment needs.** Audio in, text out. Each request gives the model one mono 16 kHz WAV, which FFmpeg prepares from the source file, and a language code. The model returns one plain transcript of at most 20,000 characters, scored by word and character error rate (WER, CER) and by real-time factor. The published suite is nine English clips, 97 s and 227 reference words in all. The longest clip is 29.4 s, so a model must transcribe English clips of up to about 30 s. The experiment reaches a model in one of three ways:

- its `whisper` adapter: the openai-whisper package with a SHA256-pinned `.pt` checkpoint;
- its `ollama` adapter: `ollama run MODEL AUDIO.wav PROMPT` with a fixed English instruction;
- a `command` wrapper: any local tool that reads JSON on stdin and writes JSON on stdout.

Wrappers run offline and must not download anything.

**What was searched.**

- The [Ollama library](https://ollama.com/library): searches for speech, audio, transcribe, asr and whisper, and its [audio filter](https://ollama.com/search?c=audio).
- The [Hugging Face](https://huggingface.co/models) API: the automatic-speech-recognition pipeline, sorted by downloads and by likes, and the publishers of speech models.
- [LM Studio's model catalog](https://lmstudio.ai/models).
- The repository's catalog, [`catalog/models.json`](../../catalog/models.json).

Engine support was read from the release notes and sources of the pinned versions.

**Rules.**

- A model is relevant when this experiment can run it on the MSI Raider (24 GiB of VRAM, 63.4 GiB of RAM, native Windows 11). It must run through a platform the experiment supports, at the versions pinned for this review: Ollama 0.40.21, LM Studio 0.4.30+2, KoboldCpp 1.126.1, or the experiment's own transcription tools (its adapters and `command` wrappers). The weights must fit in VRAM or be offloaded within RAM.
- Open weights are required. A model without them is deferred.
- A gated Hugging Face repository is out unless an ungated copy exists.
- MLX-only Ollama tags do not run on this PC.
- The US model column follows [model origins](../MODELS.md#model-origins). It never decides inclusion.
- Nothing in the table to measure has been measured for this experiment yet, and none of it is installed. Measuring needs approved downloads.

## Measured

Five models ran the nine clips on the Raider under native Windows before this review, and again [in WSL2 on 2026-12-24](../results/README.md#transcription-of-five-models-in-wsl2-and-gemma-4-e4b-again-on-windows-without-drafts-2026-12-24). All five are US models. The results of [2026-12-02](../results/README.md#transcription-on-windows-of-2026-12-02) and [2026-12-03](../results/README.md#transcription-of-three-more-models-on-windows-2026-12-03) give the run conditions. They also explain why the close error rates do not rank the models.

| Model | Developer | Run as | Date | WER (word errors of 227) | Real-time factor | Report |
|---|---|---|---|---:|---:|---|
| Whisper large-v3, float16 | OpenAI | `whisper` adapter, openai-whisper 20250625 on CUDA | 2026-12-02 | 4.41% (10) | 1.054 | [report](../results/transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/README.md) |
| Granite Speech 5.0 2B, Q8_0 | IBM | `ollama` adapter, `ibm/granite5-speech:2b-q8_0` on Ollama 0.40.19 | 2026-12-02 | 5.73% (13) | 0.055 | [report](../results/transcription/campaign-20261202T204512Z-a96d9e35-transcription-transcription-1/README.md) |
| Whisper large-v3-turbo, float16 | OpenAI | `whisper` adapter, openai-whisper 20250625 on CUDA | 2026-12-03 | 5.29% (12) | 0.632 | [report](../results/transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/README.md) |
| Gemma 4 E4B, Q4_K_M | Google | `command` wrapper to the chat API of Ollama 0.40.19, `gemma4:e4b`, thinking off, temperature 0 | 2026-12-03 | 6.61% (15) | 0.040 | [report](../results/transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/README.md) |
| LFM3-Audio-2B, Q4_K_M | Liquid AI | the same wrapper, `lfm3-audio:2b` | 2026-12-03 | 33.48% (76) | 0.033 | [report](../results/transcription/campaign-20261203T104113Z-92ba8913-transcription-transcription-1/README.md) |

- The three Ollama jobs ran on a separately started Ollama 0.40.19 server, not on the pinned 0.40.21. The wrapper used for the last two models is a local file and is not in the repository.
- 69 of LFM3-Audio's 76 word errors are on the 29.4 s clip, where it restated the instruction. Its card prescribes ASR through the system prompt "Perform ASR in English.", which the run did not send. A rerun with that prompt would be a separate cohort.
- Gemma 4 E4B ran with speculative decoding from the MTP draft in its package. On 2026-12-24 it ran again on Windows without it, on Ollama 0.40.21: WER 7.05% (16), real-time factor 0.054 ([report](../results/transcription/campaign-20261224T030137Z-70b9c1d7-transcription-transcription-1/README.md)).

The same five models in WSL2 on 2026-12-24, with the same model files and adapters, Ollama 0.40.21 and no drafts ([notes](../results/README.md#transcription-of-five-models-in-wsl2-and-gemma-4-e4b-again-on-windows-without-drafts-2026-12-24)):

| Model | WER (word errors of 227) | Real-time factor | Report |
|---|---:|---:|---|
| Whisper large-v3, float16 | 4.41% (10) | 0.981 | [report](../results/transcription/campaign-20261224T020825Z-ed91db93-transcription-transcription-1/README.md) |
| Whisper large-v3-turbo, float16 | 5.29% (12) | 0.566 | [report](../results/transcription/campaign-20261224T021600Z-f01afd1e-transcription-transcription-1/README.md) |
| Granite Speech 5.0 2B, Q8_0 | 5.73% (13) | 0.031 | [report](../results/transcription/campaign-20261224T022112Z-cc522e10-transcription-transcription-1/README.md) |
| Gemma 4 E4B, Q4_K_M | 6.61% (15) | 0.034 | [report](../results/transcription/campaign-20261224T022347Z-966ab781-transcription-transcription-1/README.md) |
| LFM3 Audio 2B, Q4_K_M | 33.48% (76) | 0.020 | [report](../results/transcription/campaign-20261224T022523Z-1a754d40-transcription-transcription-1/README.md) |
- These were not run: Whisper on CPU, Granite's BF16 tag, Gemma 4 E4B's Q8_0 (9.0 GB) and BF16 (16 GB) tags, and native Ubuntu. They are cohorts of the measured models, not new candidates.

## To measure

The Note column starts with the tier of each model's route:

- **Tier A** runs through an adapter or wrapper that already exists. That is the `whisper` adapter, the `ollama` adapter, or the `command` wrapper to Ollama's chat API that ran Gemma 4 E4B and LFM3-Audio. The table calls that last one the Ollama chat wrapper.
- **Tier B** needs a new `command` wrapper to one of three pinned tools, which the table calls the KoboldCpp, llama-server and transformers wrappers:
  - KoboldCpp's transcription endpoint (`--transcribemodel`, `/v1/audio/transcriptions`);
  - llama-server of llama.cpp 1579b02;
  - transformers 5.26.0 with torch 2.11.0+cu128. That is the version this review read; see [open questions](#open-questions).
- **Tier C** needs a runtime that is not pinned.

The Platforms column gives support on Ollama, LM Studio and KoboldCpp at the pinned versions, then the experiment's route. LM Studio 0.4.30+2 documents chat with text and images only, and the experiment does not treat its chat interface as an ASR endpoint. Transcription through KoboldCpp would be a cohort of its own. Every Ollama tag in the table uses the llama.cpp or ggml runner, not MLX. Sizes are those of the files to download, in GB of 10^9 bytes. Scores on the model cards use different test sets and are not compared here.

| Model | Developer | US model | Parameters | File or tag and size | Platforms | Note |
|---|---|---|---|---|---|---|
| [Gemma 4 E2B](https://huggingface.co/google/gemma-4-E2B-it) | Google | yes | 5.12B total | Ollama `gemma4:e2b-it-q4_K_M`, 4.59 GB with projector and MTP draft | Ollama yes · LM Studio no · KoboldCpp unverified · Ollama chat wrapper | Tier A, the route of the measured E4B. Audio is capped at 30 s, enough for the 29.4 s clip; record or disable the draft. |
| [Gemma 4 12B Unified](https://huggingface.co/google/gemma-4-12B-it) | Google | yes | 11.96B | Ollama `gemma4:12b-it-q4_K_M`, 8.02 GB with projector and MTP draft | Ollama unverified for audio · LM Studio no · KoboldCpp unverified · Ollama chat wrapper, else llama-server wrapper | Tier A if Ollama passes the audio, else tier B. Google's card lists audio input, but Ollama's spec table lists audio only for E2B and E4B and omits the 12B, so probe one clip first. |
| [MedGemma 2 E4B](https://ollama.com/library/medgemma2/tags) | Google | yes | 8.0B total, 4.5B effective | Ollama `medgemma2:e4b-q4_K_M`, 6.64 GB with projector, no draft | Ollama yes by its listing, untried on the Raider · LM Studio no · KoboldCpp unverified for audio · Ollama chat wrapper | Tier A. Catalogued as `medgemma2-e4b`, named in the experiment README, and gated on Hugging Face, but the Ollama tag needs no login. |
| [Nemotron 3 Nano Omni 30B-A3B](https://huggingface.co/nvidia/Nemotron-3-Nano-Omni-30B-A3B-Reasoning-BF16) | NVIDIA | yes | 33.0B total, about 3B active | Ollama `nemotron3:33b`, 27.64 GB in one model file; see the revision note below the table | Ollama yes by its listing, untried on the Raider · LM Studio unverified: its catalog claims audio · KoboldCpp unverified · Ollama chat wrapper | Tier A; reasoning is on by default. It exceeds VRAM and offloads to RAM, as in its [visual-analysis run](../results/README.md#visual-analysis-of-a-third-model-on-windows-2026-12-03), where 18.7 of its 24.3 GiB were in VRAM. |
| [LFM3-Omni-2B](https://huggingface.co/LiquidAI/LFM3-Omni-2B) | Liquid AI | yes | 2.17B | Ollama `lfm3-omni:2b-q4_K_M`, 2.05 GB with projector | Ollama yes · LM Studio no · KoboldCpp unverified · Ollama chat wrapper | Tier A, the route of the measured LFM3-Audio; non-reasoning. Decide first whether it gets its documented ASR system prompt or the fixed instruction. |
| [Granite Speech 4.1 2B Plus](https://huggingface.co/ibm-granite/granite-speech-4.1-2b-plus) | IBM | yes | 2.11B | Ollama `ibm/granite4.1-speech:2b-plus-q8_0`, 2.91 GB with projector | Ollama yes · LM Studio no · KoboldCpp unverified · `ollama` adapter | Tier A, no new code. IBM documents the same `ollama run` audio call as for the measured Granite 5.0, and Q8_0 matches that run. |
| [Whisper large-v2](https://huggingface.co/openai/whisper-large-v2) and large-v1 | OpenAI | yes | 1.54B | `large-v2.pt`, 3.09 GB; `large-v1.pt` the same size | Ollama no · LM Studio no · KoboldCpp yes · `whisper` adapter | Tier A, no new code. large-v1 is superseded by v2 and v3; add it only if wanted. |
| [Whisper medium.en](https://huggingface.co/openai/whisper-medium.en) and medium | OpenAI | yes | 764M | `medium.en.pt`, 1.53 GB; `medium.pt` 1.53 GB | Ollama no · LM Studio no · KoboldCpp yes · `whisper` adapter | Tier A. A mid-size point; the English-only model matches the English suite. |
| [Whisper small.en](https://huggingface.co/openai/whisper-small.en) and small | OpenAI | yes | 242M | `small.en.pt`, 0.48 GB; `small.pt` 0.48 GB | Ollama no · LM Studio no · KoboldCpp yes, with its `whisper-small-q5_1.bin` (0.19 GB) · `whisper` adapter | Tier A. A small, fast point. |
| [Whisper base.en](https://huggingface.co/openai/whisper-base.en) and [tiny.en](https://huggingface.co/openai/whisper-tiny.en), with base and tiny | OpenAI | yes | 73M and 38M | `base.en.pt`, 0.15 GB; `tiny.en.pt`, 0.08 GB | Ollama no: community uploads have no audio capability · LM Studio no · KoboldCpp yes, with its q5_1 files · `whisper` adapter | Tier A, lowest priority: the speed floor of the family. |
| [Distil-Whisper distil-large-v3.5](https://huggingface.co/distil-whisper/distil-large-v3.5) and distil-large-v3 | Hugging Face | yes | 756M | [`distil-large-v3.5-openai`](https://huggingface.co/distil-whisper/distil-large-v3.5-openai) `model.bin` in OpenAI's format, 1.51 GB | Ollama no · LM Studio no · KoboldCpp unverified: a GGML repository exists, not inspected · `whisper` adapter | Tier A, no new code. Distilled from large-v3, so it compares directly with large-v3-turbo on the same adapter. |
| [Qwen3-ASR 1.7B](https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf) and 0.6B | Alibaba (Qwen) | no | 2.04B and 0.78B | [koboldcpp/whisper](https://huggingface.co/koboldcpp/whisper) `qwen3-asr-1.7b-q8_0.gguf`, 2.47 GB; 0.6B 1.15 GB | Ollama no: community uploads only · LM Studio no · KoboldCpp yes, since 1.125.1 · KoboldCpp wrapper | Tier B. A dedicated ASR model; llama.cpp 1579b02 and transformers 5.26.0 support it too. |
| [SenseVoice Small](https://huggingface.co/FunAudioLLM/SenseVoiceSmall) | FunAudioLLM | not recorded | not read | [koboldcpp/whisper](https://huggingface.co/koboldcpp/whisper) `sensevoice-small-q8-audiocpp-v1.gguf`, 0.25 GB | Ollama no · LM Studio no · KoboldCpp yes, since 1.125.1 · KoboldCpp wrapper | Tier B, lowest priority: a 2024 model under FunASR's own model license. |
| [Parakeet TDT 0.6B v3](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3) | NVIDIA | yes | 627M | `model.safetensors` with configs, 2.51 GB | Ollama no · LM Studio no · KoboldCpp unverified · transformers wrapper | Tier B. A transducer for 25 European languages; CC BY 4.0. |
| [Canary 1B v2](https://huggingface.co/nvidia/canary-1b-v2) | NVIDIA | yes | 979M | `model.safetensors` with configs, 3.92 GB | Ollama no · LM Studio no · KoboldCpp unverified · transformers wrapper | Tier B. An encoder-decoder that also translates speech, in 25 languages; CC BY 4.0. |
| [Nemotron 3.5 ASR Streaming 0.6B](https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b) and [Nemotron Speech Streaming EN 0.6B](https://huggingface.co/nvidia/nemotron-speech-streaming-en-0.6b) | NVIDIA | yes | 638M; EN 618M | `model.safetensors` with configs, 2.55 GB; EN 2.47 GB | Ollama no · LM Studio no · KoboldCpp unverified · transformers wrapper | Tier B. A streaming RNNT, run offline on the short clips. OpenMDW-1.1; the EN model uses the NVIDIA Open Model License. |
| [Parakeet CTC 1.1B](https://huggingface.co/nvidia/parakeet-ctc-1.1b) | NVIDIA | yes | 1.06B | `model.safetensors` with configs, 4.25 GB | Ollama no · LM Studio no · KoboldCpp unverified · transformers wrapper | Tier B, lower priority: a 2023 English model. Parakeet RNNT 1.1B, from the same month, is under [Found by the check](#found-by-the-check-not-yet-reviewed). |
| [Granite Speech 4.1 2B](https://huggingface.co/ibm-granite/granite-speech-4.1-2b) and Granite 4.0 1B Speech | IBM | yes | 2.31B each | [official GGUF](https://huggingface.co/ibm-granite/granite-speech-4.1-2b-GGUF) Q8_0 with F16 projector, 3.12 GB; 4.0 1B the same size | Ollama no: not in IBM's namespace · LM Studio no · KoboldCpp unverified · llama-server or transformers wrapper | Tier B, lower priority: earlier members of the line that Granite 5.0, already measured, continues. |
| [Granite Speech 5.0 470M TurboCTC](https://huggingface.co/ibm-granite/granite-speech-5.0-470m-turboctc) | IBM | yes | 473M | `model.safetensors` with configs, 0.95 GB | Ollama no · LM Studio no · KoboldCpp unverified · transformers wrapper | Tier B. A non-autoregressive CTC model in 7 languages, a speed contrast to the 2B speech LLMs; the -nc variant is non-commercial. |
| [Granite Speech 3.3 8B](https://huggingface.co/ibm-granite/granite-speech-3.3-8b) and [2B](https://huggingface.co/ibm-granite/granite-speech-3.3-2b) | IBM | yes | 8.65B and 3.01B | 8B: safetensors shards with a LoRA adapter, 17.43 GB; 2B about 5.7 GB | Ollama no · LM Studio no · KoboldCpp unverified · transformers wrapper | Tier B, lower priority: the largest Granite speech model, from 2025. No official GGUF. |
| [Phi-4-multimodal-instruct](https://huggingface.co/microsoft/Phi-4-multimodal-instruct) | Microsoft | yes; encoders not traced | 5.57B | base shards and the speech LoRA, 12.07 GB | Ollama no · LM Studio no · KoboldCpp unverified · transformers wrapper, loading unverified | Tier B. Its config names a remote-code class and its card pins transformers 4.48.2, so probe native loading first. |
| [VibeVoice-ASR](https://huggingface.co/microsoft/VibeVoice-ASR) | Microsoft | not recorded: base not named, probably Qwen2.5-7B | 8.33B | [ggml-org GGUF](https://huggingface.co/ggml-org/VibeVoice-ASR-GGUF) Q8_0 with projector, 8.94 GB | Ollama no · LM Studio no · KoboldCpp unverified · llama-server or transformers wrapper | Tier B. Long-form ASR with speakers and timestamps; fits in VRAM at Q8_0. |
| [Moonshine Streaming medium](https://huggingface.co/moonshine-ai/moonshine-streaming-medium), small and tiny, and [Moonshine base](https://huggingface.co/moonshine-ai/moonshine-base) and tiny | Moonshine AI | yes, by a third-party listing | 266M (streaming medium); 61.5M (base) | streaming medium `model.safetensors`, 1.06 GB | Ollama no · LM Studio no · KoboldCpp unverified · transformers wrapper | Tier B. Edge-size English models, a speed floor beside Whisper tiny. |
| [Voxtral Mini 3B 2507](https://huggingface.co/mistralai/Voxtral-Mini-3B-2507) | Mistral AI | no | 4.68B | [ggml-org GGUF](https://huggingface.co/ggml-org/Voxtral-Mini-3B-2507-GGUF) Q4_K_M with Q8_0 projector, 3.19 GB | Ollama no · LM Studio no · KoboldCpp unverified · llama-server or transformers wrapper | Tier B. Mistral's speech LLM. |
| [Voxtral Mini 4B Realtime 2602](https://huggingface.co/mistralai/Voxtral-Mini-4B-Realtime-2602) | Mistral AI | no | 4.43B | [ggml-org GGUF](https://huggingface.co/ggml-org/Voxtral-Mini-4B-Realtime-2602-GGUF) Q8_0 with projector, 4.72 GB | Ollama no · LM Studio no · KoboldCpp unverified · llama-server or transformers wrapper | Tier B. Mistral's streaming transcription model of 2026. |
| [Voxtral Small 24B 2507](https://huggingface.co/mistralai/Voxtral-Small-24B-2507) | Mistral AI | no | 24.26B | 11 BF16 safetensors shards, about 48.5 GB | Ollama no · LM Studio no · KoboldCpp unverified · transformers wrapper with offload | Tier B, lower priority: 45 GiB of BF16 weights across VRAM and RAM. No official GGUF. |
| [Qwen3-Omni 30B-A3B Instruct](https://huggingface.co/Qwen/Qwen3-Omni-30B-A3B-Instruct) | Alibaba (Qwen) | no | 35.26B, about 3B active | [ggml-org GGUF](https://huggingface.co/ggml-org/Qwen3-Omni-30B-A3B-Instruct-GGUF) Q4_K_M with Q8_0 projector, 19.88 GB | Ollama no · LM Studio no · KoboldCpp unverified · llama-server or transformers wrapper | Tier B. An omni model that fits in VRAM at Q4_K_M. |
| [Qwen2.5-Omni 7B](https://huggingface.co/Qwen/Qwen2.5-Omni-7B) and 3B | Alibaba (Qwen) | no | 10.73B and 5.54B, with the speech talker | [ggml-org GGUF](https://huggingface.co/ggml-org/Qwen2.5-Omni-7B-GGUF) Q4_K_M with Q8_0 projector, 6.23 GB | Ollama no · LM Studio no · KoboldCpp yes, by its wiki · KoboldCpp or llama-server wrapper | Tier B, lower priority: superseded by Qwen3-Omni. The 3B is under the Qwen Research License, and the ggml-org GGUF repository is labeled qwen-research. |
| [Ultravox v0.5, Llama 3.1 8B](https://huggingface.co/fixie-ai/ultravox-v0_5-llama-3_1-8b), and its Llama 3.2 1B variant | Fixie.ai | not recorded: US bases (Meta, OpenAI), developer unverified | about 8.7B | [ggml-org GGUF](https://huggingface.co/ggml-org/ultravox-v0_5-llama-3_1-8b-GGUF) Q4_K_M with F16 projector, 6.30 GB | Ollama no · LM Studio no · KoboldCpp unverified · llama-server wrapper | Tier B, lower priority: a conversation model that transcribes by instruction. The Llama 3.1 Community License covers the LLM weights. |
| [Higgs Audio v3 STT](https://huggingface.co/bosonai/higgs-audio-v3-stt) | Boson AI | no: Qwen3 decoder | 2.68B | [ggml-org GGUF](https://huggingface.co/ggml-org/higgs-audio-v3-stt-GGUF) Q8_0 with projector, 2.86 GB | Ollama no · LM Studio no · KoboldCpp unverified · llama-server wrapper | Tier B. A speech-to-text model of 2026 with a Whisper large-v3 encoder. |
| [GLM-ASR-Nano-2512](https://huggingface.co/zai-org/GLM-ASR-Nano-2512) | Z.ai | no | 2.26B | `model.safetensors` with configs, 4.52 GB | Ollama no · LM Studio no · KoboldCpp unverified · transformers wrapper | Tier B. llama.cpp has a projector for it, but no ggml-org GGUF was found. |
| [Kyutai STT 2.6B en](https://huggingface.co/kyutai/stt-2.6b-en-trfs) and [1B en_fr](https://huggingface.co/kyutai/stt-1b-en_fr-trfs) | Kyutai | no: Paris | 2.70B | `stt-2.6b-en-trfs`, two safetensors shards, 5.92 GB | Ollama no · LM Studio no · KoboldCpp unverified · transformers wrapper | Tier B, lower priority: a streaming model of 2025; CC BY 4.0. |
| [Meta Omnilingual ASR v2](https://huggingface.co/hf-audio/omniasr-ctc-1b-v2), CTC and LLM, 300M to 7B | Meta; conversions by Hugging Face's hf-audio | yes for the CTC models; LLM decoder not traced | 0.98B (CTC-1B), 2.29B (LLM-1B), 7.81B (LLM-7B) | `omniasr-ctc-1b-v2` `model.safetensors`, 3.90 GB; LLM-1B 9.15 GB; LLM-7B 31.25 GB in float32 | Ollama no · LM Studio no · KoboldCpp unverified · transformers wrapper | Tier B. 1,600+ languages; start with CTC-1B or LLM-1B. |
| [OLMoASR large.en-v2](https://huggingface.co/allenai/OLMoASR) | Ai2 | yes | 1.5B | two float32 safetensors shards, 6.17 GB | Ollama no · LM Studio no · KoboldCpp unverified · transformers wrapper | Tier B. An English Whisper architecture trained from scratch; whether the `whisper` adapter loads its `.pt` is unverified. |
| [LFM2.5-Audio-1.5B](https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B) and LFM2-Audio-1.5B | Liquid AI | yes | 1.47B | [official GGUF](https://huggingface.co/LiquidAI/LFM2.5-Audio-1.5B-GGUF) Q8_0 with projector, 1.54 GB | Ollama no · LM Studio no · KoboldCpp unverified · llama-server wrapper | Tier B, lower priority: the predecessor of the measured LFM3-Audio. |
| [Audio Flamingo 3](https://huggingface.co/nvidia/audio-flamingo-3-hf) and [Audio Flamingo Next](https://huggingface.co/nvidia/audio-flamingo-next-hf) | NVIDIA | no: Qwen2.5-7B base | 8.27B | `audio-flamingo-3-hf`, about 16.5 GB | Ollama no · LM Studio no · KoboldCpp unverified · transformers wrapper | Tier B, lowest priority: an audio-understanding model under a non-commercial research license. |
| [Moondream Parakeet Ultra](https://huggingface.co/moondream/parakeet-ultra) | Moondream | not recorded: NVIDIA base, developer unverified | 627M | `model.safetensors` with configs, 1.26 GB | Ollama no · LM Studio no · KoboldCpp unverified · transformers wrapper, loading unverified | Tier B. A post-trained Parakeet v3 that its card runs on Moondream's Photon runtime, so probe loading first. |
| [Nemotron 3.5 Transcribe 30B-A4B](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B) | NVIDIA | yes | 34B total, 4.3B active | [official GGUF](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-GGUF) IQ4_NL decoder with F16 encoder, 22.02 GB | Ollama no · LM Studio no · KoboldCpp unverified · wrapper on NeMo-Speech.cpp, not pinned | Tier C: pin NeMo-Speech.cpp first. NVIDIA's card puts 24 GB GPUs on IQ4_NL. |

**Revision of `nemotron3:33b`.** The ID on Ollama's tags page (24f5f4a5b3ea) is not the manifest digest. Record the registry manifest digest (32f4d7534dee) or the model blob (02025860ddde) as its revision. The manifest has changed since the visual-analysis run of 2026-12-03, which recorded f6d8b7ff496c with the same model blob.

The files in the table come to about 272 GB, not counting optional variants: about 58.7 GB for tier A, 191 GB for tier B and 22 GB for tier C.

## Not relevant

| Model | Developer | Reason |
|---|---|---|
| [Nemotron 3.5 Bolt E4B and E2B](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16) | NVIDIA | NVIDIA's cards document text input only, although Ollama tags `nemotron-3.5-bolt` with audio. |
| [Cohere Transcribe 2.0 and 2.0 Nano](https://huggingface.co/CohereLabs/cohere-transcribe-2.0) | Cohere and Cohere Labs | Its class `cohere_asr_v2` is not in transformers 5.26.0, and no other pinned engine runs it on Windows. |
| [Cohere Transcribe 03-2026](https://huggingface.co/CohereLabs/cohere-transcribe-03-2026) | Cohere and Cohere Labs | Gated, and its only ungated copy is a community GGUF for transcribe.cpp, which is not pinned. |
| [SOV-Transcribe-1](https://huggingface.co/salesforce-sovereign-intelligence/SOV-Transcribe-1) | Salesforce | Its remote code needs transformers below 5.23, and native support is not released. |
| [MedASR](https://huggingface.co/google/medasr) | Google | Gated, with no ungated copy. |
| [Gemma 3n E2B and E4B](https://huggingface.co/google/gemma-3n-E4B-it) | Google | Only the gated repository has an audio route: Ollama's tags take no audio, and llama.cpp 1579b02 declares a Gemma 3n audio projector type without implementing it. |
| [Canary-Qwen-2.5B](https://huggingface.co/nvidia/canary-qwen-2.5b) | NVIDIA | A NeMo checkpoint with no transformers config, so no engine is verified on native Windows. |
| NeMo-only checkpoints: [Parakeet TDT 0.6B v2](https://huggingface.co/nvidia/parakeet-tdt-0.6b-v2), [Parakeet Unified EN 0.6B](https://huggingface.co/nvidia/parakeet-unified-en-0.6b), [Nemotron Labs Unified ASR 0.6B](https://huggingface.co/nvidia/nemotron-labs-unified-asr-0.6b), multitalker-parakeet-streaming, [Canary 1B Flash](https://huggingface.co/nvidia/canary-1b-flash), Canary 180M Flash, Canary 1B | NVIDIA | Only the NeMo toolkit runs them, and its native Windows support is unverified. |
| [Granite Speech 4.1 2B NAR](https://huggingface.co/ibm-granite/granite-speech-4.1-2b-nar) | IBM | transformers 5.26.0 has no class for its architecture, and its remote code would need a review. |
| [VibeVoice-ASR Streaming 1.5B and 7B](https://huggingface.co/microsoft/VibeVoice-ASR-Streaming-7B), [VibeVoice-ASR-BitNet](https://huggingface.co/microsoft/VibeVoice-ASR-BitNet) | Microsoft | No pinned engine is verified: the streaming class is not transformers' `vibevoice_asr`, and the BitNet file needs a BitNet runtime. |
| MiMo-V2.5-ASR, Fun-ASR-Nano-2512, MiniCPM-o 4.5, Kimi-Audio-7B, Step-Audio-2-mini | Xiaomi, FunAudioLLM, OpenBMB, Moonshot AI, StepFun | No pinned engine has an audio path for these checkpoints. |
| ARK-ASR-3B, GigaAM-v4, Whistle, Parakeet Redux, Phonon-2 | Edge0, ai-sage, Cactus Compute, Moondream, FermionResearch | They need remote code (ARK-ASR, GigaAM), the Cactus or Photon runtime (Whistle, Parakeet Redux) or MLX (Phonon-2). |
| Fine-tunes of reviewed bases: Reson8 Rumble-2-Flash, NetEase Confucius4-R2T2, FluidVoice fluid-speech-pro, nyralabs CrisperWhisper 2.0, oruk orukeet, Microsoft paza-whisper and paza-Phi-4 | various | Fine-tunes and language or domain adaptations, outside this review, which covers base models. |
| Non-English models: Cohere Transcribe Arabic, Voxtral Mini 4B Realtime Arabic, LFM2.5-Audio-1.5B-JP, Moonshine in other languages, kotoba-whisper, Breeze-ASR-25, indic-conformer, T-one, SraVaani, Vietnamese parakeet-ctc, non-English NeMo `stt_*` models, wav2vec2 XLSR fine-tunes | various | The suite is English; revisit if non-English clips are added. |
| Pre-2024 research checkpoints: wav2vec2, HuBERT, data2vec-audio, UniSpeech, MMS-1B, SpeechT5-ASR, Seamless M4T v1 and v2, Qwen2-Audio, Distil-Whisper large-v2, medium.en and small.en, NVIDIA conformer and citrinet `stt_en_*`, Parakeet TDT 1.1B | Meta, Microsoft, Alibaba, Hugging Face, NVIDIA | Superseded generations, left out to keep the table useful. |
| Format conversions: faster-whisper (CTranslate2), ONNX exports, MLX and Core ML builds, transcribe.cpp GGUFs, whisper.cpp GGML | converters | Conversions of weights reviewed above, in formats that no pinned tool loads except whisper.cpp GGML, which KoboldCpp runs for the Whisper rows. |
| Diarization, voice-activity and alignment models: pyannote, NVIDIA Sortformer and Nemotron 3 Diarization, Qwen3-ForcedAligner, MMS forced aligner, whisper-vad | various | They produce no transcript. |
| Speech output: phonon (Gradium), `robit/phonon-echo`, mannix kokoro, supertonic, kittentts, VibeVoice TTS, Voxtral-4B-TTS, Higgs Audio v2 | various | Text to speech, the opposite direction. |
| d1-omni, 600M and 2B | Liquid AI | A [decision model](../MODEL_CANDIDATES.md#decision-models) that returns choices and ratings, not transcripts. |
| EmbeddingGemma 2, and the community `alibayram/embeddingmagibu2` | Google | An [embedding model](../MODEL_CANDIDATES.md#embedding-models) with no text generation. |
| Muse Spark Open | Meta | [Too large](../MODEL_CANDIDATES.md#too-large-for-the-raider) for the 87 GiB of VRAM and RAM, and served only from the cloud on Ollama and LM Studio. |
| Community Ollama uploads: `dimavz/whisper-tiny`, `mannix/whisper`, `anagram/whispertiny`, `sendmeaiohyeah/whisper-large-v2`, `frozenlab/qwen3-asr`, `samrito/qwen3-asr`, `yangzhang0323/qwen3-asr-0.6b`, `gabegoodhart/granite4.1-speech`, `mrutkows/granite5-speech` and `granite4.1-speech`, `4skl/gemma4-e2b-mtp` and `e4b-mtp`, `Nurmix/fjord`, `robit/*-omni-audio-bridge`, `robit/inkling-2-mini-omni`, `robit/phosphor` | community | Repackagings of models whose official tags are reviewed above; the Whisper uploads carry no audio capability. |
| Catalogued, text input only: `nemotron-nano-30b`, `nemotron-super-49b`, `nemotron-super-120b`, `nemotron-cascade3-30b`, `gpt-oss-120b`, `gpt-oss-safeguard-120b`, `gpt-oss-20b`, `grok-1`, `grok-2`, `llama33-70b`, `llama31-70b`, `llama3-70b`, `laguna-xs21`, `laguna-xs2`, `laguna-s21`, `kimi-linear-48b`, `kimi-dev-72b`, `deepseek-r1-32b`, `deepseek-r1-70b`, `glm45-air`, `phi4-reasoning-plus` | NVIDIA, OpenAI, xAI, Meta, Poolside, Moonshot AI, DeepSeek, Z.ai, Microsoft | No audio input. |
| Catalogued, image and text input only: `gemma4-31b`, `gemma4-26b-moe`, `gemma3-27b`, `medgemma2-26b-moe`, `muse-glimmer-30b`, `muse-glimmer15-30b` (also video, without sound), `kimi-vl-16b`, `qwen38-27b`, `qwen35-35b-moe`, `qwen35-122b-moe`, `qwen4-35b-moe`, `qwen38-flash-next-strata`, `nemotron-super-vl-120b`, `nemotron-super-vl-120b-nvfp4`, `mistral-small31`, `inkling2-mini-26b` | Google, Meta, Moonshot AI, Alibaba (Qwen), NVIDIA, Mistral AI, Thinking Machines Lab | No audio input; `medgemma2-e4b` is the only catalogued model that accepts audio. |

## Deferred

None: the review deferred no candidate. The check suggests a rejection or a deferral for Apriel-Voice-27B-preview ([below](#found-by-the-check-not-yet-reviewed)).

## Found by the check, not yet reviewed

The independent check of this review found five models that the review missed or set aside without a review of their own. None of them has been reviewed yet. Each still needs the same review as the rows above before it gets a decision: weights, license, gating, engine support at the pins and fit. The table gives what the check reported.

| Model | Developer | What the check found | Source |
|---|---|---|---|
| Apriel-Voice-27B-preview | ServiceNow | Released 2026-10-13: MIT, ungated, 27.2B. Its card lists transcription, and it has a Whisper large-v3-turbo encoder on a Gemma 4 26B-A4B backbone, which would make it a US model. Its architecture is not in transformers 5.26.0 and it is served with vLLM, which is Linux-only, so it does not run at the pins today. | [Hugging Face](https://huggingface.co/ServiceNow-AI/Apriel-Voice-27B-preview) |
| SOV-Omni-1-Mini | Salesforce | Released 2026-11-30: Apache 2.0, 31.39B, on Gemma 4 31B and Whisper large-v3-turbo. A voice-agent model whose card says it removes the transcription step, built as remote code of the Ultravox architecture; the check expects a rejection beside SOV-Transcribe-1. | [Hugging Face](https://huggingface.co/salesforce-sovereign-intelligence/SOV-Omni-1-Mini) |
| MOSS-Transcribe-Diarize | OpenMOSS | Apache 2.0, 0.91B, ungated, not a US model; transformers 5.26.0 has `moss_transcribe_diarize`, so it would be tier B. It returns transcripts labelled by speaker, which a wrapper must strip. The diarization row under Not relevant does not cover it. | [Hugging Face](https://huggingface.co/hf-audio/MOSS-Transcribe-Diarize-HF) · [transformers](https://github.com/huggingface/transformers/tree/v5.26.0/src/transformers/models/moss_transcribe_diarize) |
| Parakeet RNNT 1.1B | NVIDIA | transformers 5.26.0 maps `parakeet_rnnt` to ParakeetForRNNT, and `model.safetensors` is 4,282,269,868 bytes. The review grouped it with the pre-2024 checkpoints, but it runs Parakeet CTC 1.1B, from the same month (2023-12), on the same route. | [Hugging Face API](https://huggingface.co/api/models/nvidia/parakeet-rnnt-1.1b) |
| Velvet2-3B-Speech | Almawave | Released 2026-10-23: Apache 2.0, a speech LLM. It is gated with no ungated copy, so the gating rule keeps it out; the check asks to record the rejection. | [Hugging Face](https://huggingface.co/AlmawaveLabs/Velvet2-3B-Speech) |

## Open questions

1. **Engine pins.** This review used KoboldCpp 1.126.1 and read transformers 5.26.0. Both pins have moved since:
   - KoboldCpp is pinned at 1.126.2 since 2026-12-07. Over 1.126.1 it adds an Inkling streaming fix and a fix for a Gemma CUDA speed regression, which matters for Gemma timings.
   - transformers is pinned at 5.27.0 since 2026-12-08. That version was not checked against the tier B routes or against the rejections in item 6.

   The three Ollama jobs of 2026-12-02 and 2026-12-03 ran on a separately started Ollama 0.40.19 server, not on the 0.40.21 pinned for this review. The four of 2026-12-24 ran on 0.40.21.
2. **Wrappers.** Tier A needs the Ollama chat wrapper for Gemma 4, MedGemma 2, Nemotron 3 Nano Omni and LFM3-Omni. That wrapper is a local file, not in the repository: should it become a maintained adapter? The maintained `ollama` adapter writes a thinking model's reasoning into the transcript and sets no sampling options. Tier B needs new KoboldCpp, llama-server and transformers wrappers. The [platform page](../PLATFORMS.md#os-matrix) rates the transformers stack (Accelerate) as conditional on Windows. Tier C needs NeMo-Speech.cpp, which is not pinned.
3. **Prompt policy.** The experiment sends one fixed English instruction. The LFM3-Audio and LFM3-Omni cards prescribe the system prompt "Perform ASR in English.", and Gemma 4's card gives its own ASR prompt, which asks for numbers as digits. LFM3-Audio's 33.48% WER comes mostly from one clip where it restated the instruction, so it may be partly a prompt artifact. Before running LFM3-Omni, decide whether a model's documented prompt is allowed, as a separate cohort.
4. **Unverified audio paths.**
   - Ollama's tags pages list "Text, Image" input even for audio models.
   - On the Raider, audio through Ollama has been shown only for `gemma4:e4b`, `lfm3-audio:2b` and `ibm/granite5-speech`. Probe one clip each with `gemma4:12b`, `nemotron3:33b`, `medgemma2:e4b` and `lfm3-omni` before full campaigns.
   - A probe could reverse the rejection of Nemotron 3.5 Bolt, which Ollama tags with audio although NVIDIA documents text input only.
   - Phi-4-multimodal and Moondream Parakeet Ultra need a probe of whether they load in transformers.
5. **Speculation.** The `gemma4` E2B and 12B tags ship an MTP draft, and the measured E4B ran with speculative decoding on 2026-12-03 ([without it on 2026-12-24](../results/README.md#transcription-of-five-models-in-wsl2-and-gemma-4-e4b-again-on-windows-without-drafts-2026-12-24)). Record or disable it so that results can be compared.
6. **Revisit later.**
   - Cohere Transcribe 2.0 and 2.0 Nano are Apache 2.0 and ungated since 2026-12-04. They wait for a transformers release with `cohere_asr_v2`; the 2.0 card says the code will be in the next release.
   - SOV-Transcribe-1, a US model, waits for native transformers support, since its remote code needs transformers below 5.23.
   - Recheck both against transformers 5.27.0 (item 1).
   - The NeMo-only NVIDIA checkpoints, among them Parakeet TDT 0.6B v2, might run in WSL2 through NeMo. That is untested.
7. **Scope.** Pre-2024 research checkpoints, non-English models, third-party fine-tunes and format conversions are grouped as out of scope rather than reviewed one by one. Several of them run through transformers and can be added on request.
8. **Origins.**
   - The headquarters of Fixie.ai (Ultravox), Moondream and FunAudioLLM are unverified.
   - Moonshine AI's headquarters rest only on a third-party listing.
   - VibeVoice-ASR's base is not named; a Qwen2.5-7B backbone is inferred from its configuration.
   - The decoder of Omnilingual ASR's LLM variants and Phi-4-multimodal's encoders were not traced.

   The new rows need entries in [`catalog/model-origins.json`](../../catalog/model-origins.json) before any US-only ranking.
9. **Clip length and context.** Gemma 4 and MedGemma 2 accept at most 30 s of audio, and the longest clip is 29.4 s. A longer suite would exclude them or need segmentation; the experiment allows sources of up to one hour. Ollama lists a 4K context for the `ibm/granite4.1-speech` tags.
10. **Downloads.** Every download needs approval. Tier A alone is about 58.7 GB, 27.6 GB of it `nemotron3:33b`. Plan one model at a time, delete each after its run, and check free disk space first.
