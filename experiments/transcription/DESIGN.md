# Transcription experiment design

The experiment compares transcripts from local ASR systems on frozen audio or video inputs. It plugs into the existing campaign planner, worker and report exporter; the scheduler remains experiment independent.

## Contract

- A suite pins every input by SHA256, declares its duration and language, and holds the reference transcript only in the evaluator. Synthetic protocol suites are explicitly labeled and cannot run as measured speech suites.
- Each request prepares mono, 16 kHz, 16-bit PCM audio. Compatible WAV files need no conversion; other audio and MP4 use FFmpeg. The prepared bytes, source bytes, duration and conversion method are recorded.
- A local Python wrapper receives a small JSON object on stdin containing the prepared audio path, language and selected backend settings. It receives no reference, suite path or expected answer. Wrappers return JSON with a transcript. The supplied Whisper wrapper accepts an existing checkpoint and runs on CPU or CUDA; the Ollama wrapper uses the publisher's audio-capable CLI contract. A custom wrapper can bridge another installed local ASR runtime or container.
- One bounded process invocation serves one request. End-to-end wall time includes audio preparation, wrapper startup, model loading and transcription; component timings distinguish preparation and adapter execution. No hot-model throughput is inferred. The deadline includes output draining. Cleanup terminates the owned group and observed descendants; custom wrappers must await owned children before exit, because detached/background descendants have only best-effort cleanup and are unsupported. Output sizes are bounded.
- Unicode NFKC, case folding, punctuation-to-space and whitespace collapse define the versioned normalization policy. Word and character Levenshtein counts use a deterministic substitution/deletion/insertion tie order. CER excludes spaces. Corpus rates divide summed errors by summed reference lengths, never average clip rates.
- The first measured repetition of each distinct task supplies corpus accuracy; all successful measured repetitions supply timing and RTF. Warmups, errors and missing observations remain visible. Missing transcripts are not silently treated as empty successful transcripts.
- Standard request, metadata and telemetry files retain provenance. A report supplement provides transcript-specific counts, coverage and rates. Synthetic response fixtures have no model timing or token measurements and do not establish speech quality. The plugin opts out of generic rankings.

## Implementation and verification plan

1. Add hand-calculated edit-distance, normalization and corpus aggregation tests, then the metric implementation.
2. Add suite/hash validation and subprocess leakage, timeout, malformed response and output-bound tests, then local execution.
3. Add optional Whisper and Ollama wrappers with controlled dependency-boundary tests; exercise FFmpeg preparation with generated local media when installed.
4. Ship a deterministic mock-response campaign, local media preparation helper, native/WSL examples, reproducibility documentation and report integration tests.
5. Run the focused tests and full existing test suite, inspect the diff, and commit the independent experiment change.

No downloaded model or GPU is required by the deterministic tests. Hardware/model quality claims require a later real run on supplied speech media.
