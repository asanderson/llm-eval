# Transcription

[Top 5 model and server combinations by hardware and OS](../../docs/RANKINGS.md#transcription)

Evaluate local automatic speech recognition (ASR) on frozen audio or video files. The experiment reports word and character error rates with their substitution, deletion and insertion counts, decoded audio duration, request wall time and real-time factor (RTF). It uses the normal campaign planner, isolated worker attempts, telemetry, raw exporter and result manifest.

**The shipped campaign is a synthetic protocol test.** Its tiny WAV files contain silence and its adapter returns fixed mock transcripts. They do not contain the reference speech and establish no model accuracy, speed or hardware capability. Real evaluation requires your own speech recordings and reviewed reference transcripts. The rankings use the separate [published speech measurements](../../docs/results/index/experiment/transcription.md).

## Test data

The [checked-in protocol fixture](workloads/protocol-smoke.json) is two silent clips with mock responses. The [published Windows audio](../../docs/results/README.md#transcription-on-windows-of-2026-12-02) is eight LibriSpeech utterances from one speaker and one speech-address clip, about 97 s and 227 reference words. The measured suite was local.

Add rights-cleared, independently transcribed speakers, channels, accents, background noise, overlap, silence, names and numbers. Split by speaker and recording session. Pin audio and reference hashes, normalization and adjudicated reference variants. Report corpus WER, critical-word errors and failed audio minutes. [Test-data reporting guide](../../docs/TEST_DATA.md).

## Run the deterministic protocol check

From a prepared checkout:

```bash
python -m pip install -e ".[telemetry,reporting]"
python -m llm_eval plan --campaign campaigns/transcription-smoke.json
python -m llm_eval run --campaign campaigns/transcription-smoke.json
```

The campaign has two original mock-response tasks, one warmup and two measured repetitions per task. The first response agrees with its reference; the second deliberately substitutes one word. This checks scoring and reporting. All synthetic model timings, token counts and token rates remain `null`.

Regenerate the tracked fixture bytes deterministically:

```bash
python -m llm_eval.experiments.transcription.fixtures --output experiments/transcription/workloads
```

## Supported local execution paths

| Adapter | Input/runtime contract | What to prepare |
|---|---|---|
| `whisper` | Maintained wrapper around the OpenAI Whisper Python package; CPU `float32`, or CUDA `float16` / `float32` | Optional ASR environment, FFmpeg and an existing, SHA256-pinned `.pt` checkpoint |
| `ollama` | Maintained wrapper around IBM's documented `ollama run MODEL AUDIO.wav PROMPT` interface | A running loopback Ollama server with an audio-capable build and an already installed supported speech package |
| `command` | A pinned local Python wrapper receives JSON on stdin and returns transcript JSON | Any installed local ASR tool, an existing local service, or a container launcher that implements the contract below |
| `fixture` | Fixed mock responses selected by exact fixture audio hash | Nothing beyond the base harness and campaign extras |

The optional ASR packages are not base dependencies, and `setup` does not install them. No model downloads happen in the Whisper wrapper: it passes a verified existing checkpoint path to Whisper. The Ollama wrapper checks `ollama show` before `run`; install the model before starting a campaign. Custom wrappers must use local artifacts and local inference. Their code is trusted operator code, not a sandbox.

### Model candidates and precise naming

These are independently prepared candidates; support and fit must be checked on the installed runtime. The table does not assert that every serving platform can run every model.

| Candidate | Local route | Precision/identity to record |
|---|---|---|
| OpenAI Whisper `large-v3` | Supplied `whisper` wrapper | Exact checkpoint SHA256, installed `openai-whisper` version, CPU/CUDA device and `float32` / `float16` |
| IBM Granite Speech **5.0 2B** | Supplied `ollama` wrapper for `ibm/granite5-speech:2b-q8_0` or `:2b-bf16` | Exact Ollama model digest and runtime version; distinguish Q8_0/BF16 language-model weights from the F16 audio projector |
| Cohere Transcribe `CohereLabs/cohere-transcribe-03-2026` | `command` wrapper around a prepared local Transformers environment or local ASR service | Exact local model snapshot, package versions, device, precision and wrapper hash |
| Google MedGemma 2 **E4B** (`google/medgemma-2-E4B-it`, catalog `medgemma2-e4b`) | `command` wrapper that sends the audio to the chat API of a local Ollama server (`medgemma2:e4b`); the supplied `ollama` wrapper records a thinking model's reasoning as transcript | Exact Ollama model digest, runtime version, thinking setting and wrapper hash. Clips of at most 30 seconds |

IBM's publisher listing names the family **Granite Speech 5.0**, and its model is **2B**. The currently listed full-precision weight tag is **BF16**; F16 is also used for the audio projector. Those are separate facts, so the examples do not invent a 5B/F16 weight package. The Cohere candidate is from Cohere/Cohere Labs, IBM's from IBM, Whisper's from OpenAI and MedGemma from Google; these are the non-Chinese developer examples considered here. Model origin is distinct from the languages a model supports.

Primary references, checked 2026-11-30: [OpenAI Whisper installation and local use](https://github.com/openai/whisper), [Whisper checkpoint-loading implementation](https://github.com/openai/whisper/blob/main/whisper/__init__.py), [IBM's Granite Speech Ollama instructions](https://ollama.com/ibm/granite5-speech), [IBM's exact Ollama tags](https://ollama.com/ibm/granite5-speech/tags), and [Cohere's model card and local Transformers API](https://huggingface.co/CohereLabs/cohere-transcribe-03-2026). Added on 2026-12-03: [Google's MedGemma 2 model card](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card) and [Ollama's MedGemma 2 page](https://ollama.com/library/medgemma2).

LM Studio's text chat interface is not treated as an ASR endpoint. Use a `command` wrapper only when an installed LM Studio extension/runtime exposes a documented audio transcription interface, or run the separate local Whisper/Cohere tool beside LM Studio. A text-only model does not receive a reference transcript as a substitute for audio. The current [LM Studio voice-input documentation](https://lmstudio.ai/docs/bionic/voice-input) describes a product-specific voice path; it does not establish a general audio API contract for these models.

## Prepare real recordings

Use short clips with reviewed, verbatim reference text. Keep different speakers, noise conditions and languages in explicit categories. Record the source, author/license or permitted use, and how references were prepared. The harness supports WAV, FLAC, MP3, MP4, M4A, AAC, OGG, WebM and MOV when the installed FFmpeg can decode them.

For one recording, this helper copies its bytes into a new corpus directory, computes its SHA256, decodes it to determine the audio duration, and writes a suite. It refuses an existing output directory.

```bash
python -m llm_eval.experiments.transcription.prepare --media /recordings/meeting.mp4 --reference /recordings/meeting.txt --language en --provenance "Original meeting recording; permitted evaluation use; reference manually reviewed" --output artifacts/transcription-corpus
```

Use native paths in PowerShell, for example `C:/recordings/meeting.mp4`. `--ffmpeg` can select an explicit executable. The helper does not listen to the recording or certify its reference; review both. For multiple clips, add uniquely identified tasks and their media files to the same suite before planning. Every media path is relative to the suite directory and must stay within it. Each task requires:

```json
{
  "id": "meeting-001",
  "category": "meeting-clean",
  "media": "media/meeting-001.mp4",
  "sha256": "REPLACE_WITH_64_LOWERCASE_HEX_DIGITS",
  "duration_s": 18.4,
  "language": "en",
  "reference": "The reviewed verbatim transcript belongs only in this suite."
}
```

The suite also declares `schema_version: 1`, its ID, `synthetic: false`, `content_kind: "speech"`, provenance and `normalization: "unicode-nfkc-casefold-punctuation-space-v1"`. See the generated suite for the complete shape. The planner pins the suite, all source media, custom wrapper files and the Whisper checkpoint. Execution rechecks the copied bytes before passing them to an adapter.

Bounded clips keep deterministic scoring practical: references must have 1–2,000 normalized non-space characters; an alignment is limited to 4,000,000 reference-by-hypothesis cells. Split long recordings into fixed, independently referenced clips. Sources are limited to 1 GiB and one hour; FFmpeg stops after one hour plus a small sentinel interval, and any over-limit decoded clip is rejected rather than silently truncated. These bounds do not imply that every backend supports clips that long. IBM recommends segments up to approximately two minutes in its linked model instructions.

## Run Whisper on CPU or GPU

Prepare Whisper and FFmpeg in an environment appropriate for the host, following the linked upstream installation instructions. Pin and record the selected package versions. Download the desired checkpoint during preparation and retain its exact bytes. Choose the wrapper's optional `python` field when that environment differs from the campaign worker's interpreter.

Copy [the Whisper case template](cases/whisper-local.example.json) into ignored `configs/local/`, then set **absolute paths** for `suite` and `adapter.model.data` because the template's relative paths were based on its original directory. Complete these fields:

- `adapter.model.sha256`: SHA256 of the existing checkpoint, also verified before model loading.
- `adapter.model_revision`: exact upstream artifact/revision identifier or the checkpoint SHA256 identity.
- `adapter.backend_version`: installed `openai-whisper` version/commit; the wrapper records its observed package version too.
- `adapter.device` and `adapter.precision`: `cpu` with `float32`, or `cuda` with `float16`/`float32`.
- `identity.model`: label the actual model and precision, for example `whisper-large-v3-float32`; for a real run it must equal `adapter.model_id` or extend it with a hyphen and suffix.

For example, obtain the checkpoint digest with `python -m llm_eval`'s normal Python environment:

```bash
python -c "from llm_eval.common import sha256_file; print(sha256_file('artifacts/whisper/large-v3.pt'))"
python -c "import importlib.metadata; print(importlib.metadata.version('openai-whisper'))"
```

The supplied wrapper fixes task to transcription, temperature to zero, previous-text conditioning off, and the configured language. It supplies no reference text or vocabulary prompt. Whisper's own internal audio loading and decoding work is inside adapter time. Each request starts a new process and reloads the checkpoint; warmups do not turn this into a persistent-model service.

## Run Granite Speech in Ollama

Copy either [Q8_0](cases/granite-ollama-q8.example.json) or [BF16](cases/granite-ollama-bf16.example.json) to ignored local configuration and set an absolute corpus path. Prepare the selected model with Ollama before evaluation. Complete `model_revision` with its full digest, `backend_version` with the installed version, and record the actual precision/placement. The example `device: "external"` describes an independently managed server; the worker requires the hardware-profile GPU unless `require_gpu: false` explicitly describes a CPU deployment.

The wrapper forces its configured literal loopback `OLLAMA_HOST`, checks that the model is installed, and uses the publisher's audio CLI invocation. The harness supplies a separate mono 16 kHz WAV and a fixed transcription instruction. It records the observed Ollama CLI version. Model digest, precision and server placement remain operator attestations: the CLI response does not prove which buffers were resident on which device. Record those observations independently when making hardware claims.

The request wall time includes the CLI checks and invocation. A separately running Ollama server may retain its model between requests; the generic `model_load_s` receipt is unavailable for this path. Compare complete request time only under the same recorded deployment/cache conditions.

## Campaigns for native Windows, WSL and Ubuntu

Templates are provided in [the platform examples](../../configs/examples/transcription/README.md). Copy the relevant inventory and campaign into ignored `configs/local/`. Point the campaign's `cases` entries to your completed local case files, and point `inventory` to the copied inventory. Use the matching worker OS and the same physical host identity across native/WSL runs. Windows and WSL must share the underlying reservation directory, using each OS's path spelling.

```bash
python -m llm_eval plan --campaign configs/local/transcription-campaign.json
python -m llm_eval run --campaign configs/local/transcription-campaign.json
```

The real templates intentionally require operator-owned media, checkpoints and provenance before they can plan/run. Keep edits in ignored local configuration; the real worker requires a clean, version-matched code checkout. CPU Whisper requests skip the GPU check through the plugin hook while retaining the worker's other host checks. Containers are also supported through a `command` wrapper: mount only the prepared audio and local model artifacts and arrange process cleanup inside the wrapper. Native/WSL examples do not imply that a container runtime is installed.

## A custom ASR wrapper, including Cohere

Set `adapter.kind: "command"`, `adapter.data` to an existing local Python script, optional `adapter.python` to its environment, and optional `adapter.args` to a literal argv list. The planner hashes the script. The wrapper receives JSON on stdin with only:

```json
{"schema_version": 1, "audio_path": "/temporary/audio/source.wav", "language": "en", "model_id": "cohere-transcribe-03-2026", "model_revision": "YOUR_PINNED_SNAPSHOT", "precision": "float32", "device": "cpu"}
```

It writes exactly one JSON object to stdout, for example `{"text": "recognized words"}`. An empty string is a valid returned transcript and incurs deletions. Missing/non-string text, malformed JSON, excessive output, nonzero exit and timeout are errors. Send bounded progress to stderr. Optional `receipt` fields are `backend_version`, `python_version`, `model_sha256`, `model_load_s`, `inference_s`, `device`, `precision` and `served_model`. Do not put transcripts in receipt fields.

For Cohere, implement this small bridge against the exact API in its pinned model card: load a pre-downloaded local model/processor using `local_files_only=True`, use the prepared 16 kHz waveform and request language, generate and decode, and return only the recognized text plus provenance. Record the local snapshot revision and all package versions. Keep downloads, remote-code review and model conversion in the preparation step. A custom wrapper's model artifacts and container image are operator-controlled dependencies; record/pin them separately because the harness cannot infer them from script arguments.

The harness never passes the reference, task answer, source-suite path or scoring instructions to a wrapper. It copies only media into a temporary request directory, then removes that directory. This is an evaluation boundary, not an OS sandbox: a trusted local wrapper can still access other files allowed by the OS. The process runner uses argv directly, bounds stdout/stderr, and applies the request deadline through process exit, output draining and successful cleanup. It terminates the owned process group and descendants observed while the wrapper was alive.

**Custom wrappers must keep their descendants owned and await them before exiting. Detached or background descendants are unsupported.** Process discovery is sampled, so a child created immediately before its parent exits can escape discovery; cleanup of such descendants is best effort, especially on Windows after the root PID has exited. This implementation does not use Windows Job Objects and does not claim reliable ownership of arbitrary detached process trees. A timeout never becomes a successful response merely because the wrapper exited while an inherited output pipe remained open. Prepare separately managed services, such as the Ollama server, before evaluation rather than starting detached services from a wrapper.

## Metrics and report interpretation

Normalization is versioned and identical for references/hypotheses: Unicode NFKC, Unicode case folding, replace every Unicode punctuation character with a space, then collapse whitespace. Accents and symbols are retained; numbers are not expanded. Apostrophes therefore split words. WER uses whitespace-separated tokens; CER uses normalized Unicode code points with spaces removed. This is an explicit general policy, not a claim of linguistic equivalence for every language. Metadata records the Python Unicode database version.

Levenshtein alignment uses a fixed substitution/deletion/insertion tie order. Each row contains reference/hypothesis lengths, S/D/I counts, total errors and the resulting rate for words and characters. Rates may exceed 1. Empty references are refused by suite validation; the metric primitive returns `null` for zero denominators.

Corpus WER is `sum(S + D + I) / sum(reference words)`; CER uses character counts. Quality uses **repetition 0 once per task**, so repeat count cannot increase a clip's influence. A failed or missing first repetition is reported as such even if a later repetition succeeds. These rates describe successfully returned first transcripts: always compare scored/planned task counts, failed tasks and missing tasks beside them. Errors are not fabricated as empty transcripts and do not disappear from coverage.

All successful measured repetitions contribute to latency and RTF. RTF is `sum(request wall seconds) / sum(decoded audio seconds)` over paired successful observations; lower values are faster, and below 1 means faster than real time under the recorded request boundary. Media copying/hashing, audio conversion, wrapper startup, checkpoint loading and recognition are included. Scoring and initial telemetry setup are excluded. `preprocessing_s` and `adapter_s` separate harness audio preparation from the adapter invocation; optional backend load/inference receipts describe narrower components. Failed request time remains in raw records and is excluded from successful timing summaries. No audio duration is converted into LLM token counts or token throughput.

The standard bundle includes `raw/measurements.jsonl.gz`, generic JSON/CSV summaries, resolved configuration and an integrity manifest. `transcription-summary.json` adds complete job/category corpus counts, coverage, warmup counts and paired timing totals. Warmups and earlier attempts remain in raw data; only the latest attempt enters summaries. The experiment opts out of generic quality rankings. Original media and reference bodies are not copied into the report; transcript output is retained only when `save_outputs` is true, and publication still requires the separate `include_outputs` setting. Default reports retain hashes, counts and provenance.

Sampling reports host/GPU counters and the current invocation process tree, with unavailable sensors left null. External Ollama server memory is not a child of the CLI and is not attributed as CLI process memory. WSL samples exclude Windows host usage. A successful fixture or ASR call proves neither representative quality nor fit within a hardware budget.

Implementation rationale and verification sequence: [DESIGN.md](DESIGN.md). Tests: `python -m unittest discover -s tests -p test_transcription.py -v`.
