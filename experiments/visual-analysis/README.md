# Visual analysis

[Top 5 model and server combinations by hardware and OS](../../docs/RANKINGS.md#visual-analysis)

Evaluate a locally served vision model on frozen images and ordered, timestamped frames. The experiment records exact task answers, field accuracy, format validity, latency, token usage when the backend supplies it, and host telemetry. It follows the existing campaign, attempt, report, and publication workflow.

The [published model runs](../../docs/results/index/experiment/visual-analysis.md) use `evaluate` mode to measure real local models on five tasks and seven original PNGs. The `fixture` mode supplies deterministic answers without calling a model and is excluded from the rankings. The small suite cannot establish accuracy on representative photographs, documents, or videos.

Models have been measured on Ollama, LM Studio, since 2026-12-15 on llama.cpp and ik_llama.cpp, and since 2026-12-18 on KoboldCpp. At `40d4ad0` ik_llama.cpp has no projector support for Nemotron 3 33B or Muse Glimmer 30B, it does not start with Muse Glimmer 1.5 30B, which [`4b410dc` runs](../../docs/results/README.md#muse-glimmer-15-30b-on-newer-ik_llamacpp-and-koboldcpp-windows-and-wsl2-2026-12-24), and Granite Vision 3.2 2B returns only dots on it because of an [error in that server](../../docs/results/README.md#gemma-4-31b-with-a-smaller-cache-and-the-cause-of-granite-visions-dots-on-ik_llamacpp-windows-2026-12-17). Gemma 4 gets a different number of image tokens there than on the other servers; see the [runs of 2026-12-15](../../docs/results/README.md#categorization-summarization-and-visual-analysis-on-llamacpp-and-ik_llamacpp-windows-2026-12-15).

## Test data

[See the scored task matrix and play the three-frame example](../../docs/VISUAL_GUIDE.md#why-do-answer-format-and-accuracy-get-separate-scores).

[Five authored tasks](workloads/original-v1.json) use four stills and one three-frame sequence. They exercise counting, position, chart reading, OCR and ordering.

Add licensed scenes, charts and legible or ambiguous text across resolutions. Keep all frames from a source video in one split. Include blank input, text-only and reversed-frame controls. Score strict output and blinded semantic content separately. Label answers that frame timestamps reveal. [Test-data reporting guide](../../docs/TEST_DATA.md).

## Modes and cases

| Mode | Case alias | What runs |
|---|---|---|
| `fixture` | `original-fixture` | Deterministic expected answers; `synthetic: true`; backend timings, token counts, and rates are unavailable |
| `evaluate` | `ollama-gemma4` | Streaming local Ollama `/api/chat` with base64 image inputs |
| `evaluate` | `lmstudio-gemma4` | Streaming local LM Studio `/v1/chat/completions` with image content blocks |

The measured cases are **templates with unresolved provenance**. They plan as shipped and refuse execution until the operator records the actual loaded artifact, template, runtime, quantization, vision encoder, and placement. Their model names are selection examples, not evidence that the exact local runtime/artifact pair supports vision. Both servers must be prepared externally; this plugin installs, launches, and downloads nothing.

## Frozen original workload

The versioned [suite](workloads/original-v1.json) contains the answer contract and each asset's SHA256, byte count, PNG dimensions, and timestamp. Its provenance records the generator's SHA256 and MIT license. The [generator](../../scripts/generate_visual_fixtures.py) draws original geometric scenes, a bar chart, and bitmap lettering with no image library, system font, downloaded data, or model-generated labels.

| Category | Task | Expected evidence |
|---|---|---|
| Counting | Count red circles and blue squares | Two integer counts |
| Spatial | Describe two relative positions | Exact `left`/`below` string fields |
| Chart | Read three labeled bars and the largest | Three values and one label |
| OCR | Read an order card | String order ID and integer total |
| Sequence | Follow a circle crossing a vertical line | Direction, starting/ending side, elapsed milliseconds |

![Original counting fixture](workloads/assets/scene-a.png)

Regenerate the assets and suite from the repository root:

```bash
python scripts/generate_visual_fixtures.py
```

The generator uses fixed PNG bytes and stored DEFLATE blocks so installed fonts and zlib compression choices cannot alter the files. Regeneration is checked against the committed assets in the tests. The small asset set is deliberately uncompressed inside PNG, about 2 MiB in total.

Planning validates and pins every referenced image through the plugin's `input_files` hook. Execution validates again, and message construction verifies the bytes immediately before sending them. A changed byte, wrong size or dimensions, invalid PNG encoding, path escape, or symlink is rejected. Input images are capped at 8 MiB each and 4096 pixels per dimension; one task is capped at 32 MiB. A suite has at most 1,000 tasks and is capped at 4 MiB of JSON.

The v1 PNG subset is **noninterlaced 8-bit RGB or RGBA** with one initial `IHDR`, one or more consecutive `IDAT` chunks, and one final `IEND`. Other chunks, including palettes, animation, and ancillary metadata, are rejected; prepare inputs in this subset before hashing them. The validator checks chunk CRCs, all header encoding fields, the complete zlib stream, exact scanline lengths, and filter bytes. Decompression stops at the declared image size plus one byte, bounded by the validated dimensions; it never expands arbitrary additional image data. The images sent to the backend retain their original bytes.

Each image task contains exactly one frame at `timestamp_ms: 0`. Each sequence contains 2–16 frames with strictly increasing integer timestamps. The harness preserves that order and includes the timestamps in the prompt. These are **sampled frame sequences**, not encoded video: the experiment does not decode video, sample frames, measure video ingestion, or infer the events between supplied frames. An external frame extraction step must freeze its files, timestamps, and provenance before evaluation.

### Prepare frames from an MP4

With FFmpeg/FFprobe on `PATH` and the harness installed, the following preparation script selects decoded frames **0, 30, and 60** from `input.mp4`; change these indices for your clip. It reads their actual presentation timestamps, so it does not assume a fixed frame rate. Install Pillow separately with `python -m pip install Pillow` for this optional preparation step. Save the script as `prepare_frames.py` beside the MP4 and run `python prepare_frames.py` in that directory; `prepared-video` must not already exist.

```python
import hashlib
import json
import subprocess
from decimal import Decimal
from pathlib import Path
import PIL
from PIL import Image
from llm_eval.experiments.visual_analysis.workload import image_bytes

video, selected, out = Path('input.mp4'), (0, 30, 60), Path('prepared-video')
(out / 'raw').mkdir(parents=True)
(out / 'assets').mkdir()
probe = json.loads(subprocess.check_output([
    'ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_frames',
    '-show_entries', 'frame=best_effort_timestamp_time', '-of', 'json', str(video)]))
pts = [Decimal(probe['frames'][index]['best_effort_timestamp_time']) for index in selected]
timestamps = [int(round((time - pts[0]) * 1000)) for time in pts]
assert timestamps == sorted(set(timestamps)), 'Selected timestamps must remain distinct at millisecond resolution'
select = '+'.join(f'eq(n,{index})' for index in selected)
subprocess.run(['ffmpeg', '-v', 'error', '-n', '-noautorotate', '-i', str(video),
    '-map', '0:v:0', '-vf', f"select='{select}'", '-fps_mode', 'passthrough',
    '-frames:v', str(len(selected)), '-pix_fmt', 'rgba', str(out / 'raw/frame-%03d.png')], check=True)
raw_frames = sorted((out / 'raw').glob('frame-*.png'))
assert len(raw_frames) == len(selected), 'The clip must contain every selected frame'
frames = []
for index, (source, timestamp) in enumerate(zip(raw_frames, timestamps), 1):
    target = out / 'assets' / f'frame-{index:03d}.png'
    with Image.open(source) as image:
        rgba = image.convert('RGBA')
        clean = Image.frombytes('RGBA', rgba.size, rgba.tobytes())
        clean.save(target, format='PNG', compress_level=9)
    frame = {'file': target.relative_to(out).as_posix(), 'mime': 'image/png',
             'sha256': hashlib.sha256(target.read_bytes()).hexdigest(), 'bytes': target.stat().st_size,
             'width': clean.width, 'height': clean.height, 'timestamp_ms': timestamp}
    image_bytes(out, frame)  # Validate the final bytes with the same check used by planning.
    frames.append(frame)
with video.open('rb') as handle:
    video_hash = hashlib.file_digest(handle, 'sha256').hexdigest()
details = {'source_mp4_sha256': video_hash, 'selected_frame_indices': selected,
           'source_pts_s': [str(time) for time in pts], 'timestamp_origin_s': str(pts[0]),
           'preprocessing': 'No autorotation or resizing; decode to RGBA; fresh pixels without inherited metadata; timestamps relative to first selected PTS, rounded to milliseconds',
           'ffmpeg': subprocess.check_output(['ffmpeg', '-version'], text=True).splitlines()[0],
           'pillow': PIL.__version__}
prepared = {'provenance': {'origin': 'source-video-frames', 'license': 'REPLACE_WITH_SOURCE_LICENSE_OR_PERMISSION',
                           'description': json.dumps(details, sort_keys=True)}, 'frames': frames}
(out / 'preparation.json').write_text(json.dumps(prepared, indent=2) + '\n', encoding='utf-8')
```

The fresh `Image.frombytes` object retains the decoded frame's dimensions and alpha values while dropping inherited PNG metadata; FFmpeg's raw PNGs may contain ancillary chunks that this experiment rejects. No scaling or autorotation is applied. For a rotated clip, choose and record the intended orientation explicitly. See the [FFmpeg select filter](https://ffmpeg.org/ffmpeg-filters.html#select_002c-aselect) and [Pillow image construction](https://pillow.readthedocs.io/en/stable/reference/Image.html#PIL.Image.frombytes).

Copy the final `assets/` directory into a new workload, the `frames` list into its sequence task, and the `provenance` object into its suite after recording the actual source license/permission. Add a new benchmark ID, question, and reviewed expected answer. `description` records the source MP4 hash, exact selected source timestamps, timestamp origin, and preprocessing without adding unsupported suite keys. Frame timestamps must describe those selected images: do not replace them with guessed values such as `index / nominal_fps`. Freeze the **normalized** PNG hashes and sizes, keep `preparation.json` with your source evidence, and re-plan if any final image or timestamp changes.

## Start with a fixture campaign

Install the existing report and telemetry extras, then exercise the campaign worker and report generation:

```bash
python -m pip install -e '.[telemetry,reporting]'
python -m llm_eval plan --campaign configs/examples/visual-analysis/fixture-campaign.json
python -m llm_eval run --campaign configs/examples/visual-analysis/fixture-campaign.json --output results/visual-analysis
```

This fixture uses the existing Raider profile only as a campaign binding; it needs no model server or GPU. Its synthetic label is preserved in every request, metadata, report, and manifest. Deterministic quality scores confirm that the harness works. They are not a model's quality score or a latency measurement.

## Prepare a measured local run

The [example configurations](../../configs/examples/visual-analysis/README.md) include separate Ollama and LM Studio campaigns for Windows, WSL, and Ubuntu. Run one prepared backend/model at a time so another loaded model does not contaminate memory observations.

1. Copy the appropriate `configs/examples/visual-analysis/raider-OS/` directory into ignored `configs/local/visual-analysis/`.
2. Copy the desired case from this experiment's `cases/` directory beside the copied campaign. In the case, change `suite` to `../../../experiments/visual-analysis/workloads/original-v1.json`. Change the campaign's `cases` list from its built-in alias to that copied case's filename.
3. Prepare and load a vision-capable model in the selected local backend. Verify image input support with that exact artifact/runtime combination, including its vision projector. Preserve the actual endpoint and served-model identifier. The supported endpoint spellings use literal loopback IPs, such as `127.0.0.1`; remote services and DNS hostnames are not part of this experiment. A case with `sampling: greedy` (temperature 0 only) also sends the platform's penalty fields at their neutral values (`adapters.GREEDY_PENALTIES`, defined for Ollama, LM Studio, KoboldCpp, llama.cpp and ik_llama.cpp): otherwise LM Studio 0.4.30+2 applies a repeat penalty of 1.1, where Ollama 0.40.21 and KoboldCpp 1.126.1 apply none, and llama-server, at the commits checked for [model offloading](../model-offloading/README.md#sampling), applies none unless the GGUF's `general.sampling.penalty_repeat` sets one. On llama-server, `greedy` also switches the DRY and XTC samplers off, as that section explains. The default, `engine`, sends nothing beyond the seed and the temperature. With `greedy`, `request_options` may not set any of these fields.
4. Fill every `REPLACE_` value with observed provenance. `model_sha256` identifies the actual model artifact, `template_sha256` identifies the actual chat template, and `model_revision`/`backend_version` identify the loaded model source and serving build. For a sharded artifact, record a stable manifest digest and describe the manifest in placement notes. These are operator attestations; the harness cannot prove what an independently managed server loaded.
5. Record the vision encoder: use `encoder: separate` and its `projector_sha256`, or `encoder: integrated` and `projector_sha256: null` when the encoder is covered by the model artifact hash. Record the backend's image resizing/cropping/frame limits in `preprocessing_notes`. A separate encoder needs its own exact hash before execution.
6. Record CPU/GPU layer placement, vision encoder placement, KV-cache placement, context size, threads, and any CPU offload in `placement_notes`; add actual hardware observations to the inventory's `attestation` field. The template neither forces all-GPU loading nor promises a memory fit.
7. For WSL, replace the inherited shared-lock placeholder and use the same Windows host lock directory as native Windows, as explained in the [WSL walkthrough](../../docs/WSL_RAIDER_WALKTHROUGH.md#share-the-windows-physical-host-reservation). Both environments retain physical host identity `raider`.

Then plan and run the edited campaign on its declared host:

```bash
python -m llm_eval plan --campaign configs/local/visual-analysis/campaign.json
python -m llm_eval run --campaign configs/local/visual-analysis/campaign.json --output results/visual-analysis
python -m llm_eval status --campaign-dir results/visual-analysis/CAMPAIGN_DIRECTORY
```

Use `lmstudio-campaign.json` when selecting the copied LM Studio campaign. The existing worker verifies the host and code revision for measured runs. The harness keeps each attempt separate, serializes measurements on the physical host, and checks all frozen input hashes on resume.

### Candidate selection and the laptop budget

The existing [model catalog](../../docs/MODELS.md) includes Google Gemma 4, Meta Muse, and Thinking Machines Inkling 2 Mini as non-Chinese candidate families. The examples here name `gemma4-26b-moe` consistently across two runtimes to make a matched comparison possible. Muse can be substituted after confirming the perception encoder and exact backend support. Inkling 2 Mini reads images too: it answered all five tasks on Ollama (only without `format: json`), LM Studio, llama.cpp and ik_llama.cpp ([notes](../../docs/results/README.md#content-candidates-of-batch-1-on-llamacpp-and-ik_llamacpp-windows-2026-12-20-to-2026-12-23)).

The target profile is the RTX 5090 Laptop with 24 GiB VRAM and 64 GiB system RAM. Model weights, the vision encoder, KV cache, image processing, and runtime buffers all consume memory. CPU offload is compatible with this external-server design: configure it in the backend and attest the observed placement. Compare the same quantization, context budget, image preprocessing, and frame limits before interpreting accuracy or latency differences. WSL telemetry describes its guest; Windows host memory must be observed separately. The plugin supplies no claim that a particular model fits this laptop.

## Output contract and metrics

The model returns one JSON object with the fields and scalar types requested by the task. The v1 gold schema allows string, integer, and boolean fields. Matching is case-sensitive and exact: integer `3`, floating-point `3.0`, string `"3"`, and boolean `true` are distinct. Markdown fences, duplicate keys, and nonfinite values are rejected. No generated text is executed and no model judge is used.

| Metric | Definition |
|---|---|
| Exact task accuracy | Correct complete object with exactly the expected keys and types, divided by all distinct tasks |
| Field accuracy | Correct, correctly typed fields divided by all expected fields; partial credit is independent of extra/missing-field format failures |
| Valid format rate | Exact expected key set with matching scalar types, divided by all distinct tasks |
| Macro category task accuracy | Mean exact task accuracy across represented categories |
| Coverage and failures | Unique tasks, measured requests, first-request statuses, all-request statuses, and per-category denominators |
| Timing | Successful measured repetitions only: request latency, first output, first visible output, and backend-usage-based output tokens/s when available |

Task metrics use the **first scheduled measured repetition per unique task from the latest attempt**, including a failed one. A later success does not replace a failed first request. Failed requests contribute zero correct fields/tasks while retaining their expected-field denominator. Warmups are kept in the raw records and excluded from every aggregate. All measured repetitions contribute status counts; successful repetitions contribute timing. Missing usage or sensors remain `null`, never estimated from text length or replaced with zero.

The sequence task's elapsed time is supplied metadata, so its elapsed-time field checks timestamp handling rather than visual perception. The other sequence fields require image evidence. Category scores allow this distinction to remain visible; the small fixture score is not a general visual leaderboard.

## Default lane: JSON output

The answer is one JSON object, so the default lane of this experiment asks the server for JSON output. The [top five](../../docs/RANKINGS.md#visual-analysis) rank a model file on a server by its JSON-lane run when it has one ([rule](../../docs/RESULTS.md#default-lane-and-exclusion-counts)). A case is in the JSON lane when its `config.request_options` hold one of these options.

On Ollama:

```json
"request_options": {"format": "json"}
```

On the OpenAI-protocol servers (LM Studio, llama.cpp, ik_llama.cpp, KoboldCpp):

```json
"request_options": {
  "response_format": {
    "type": "json_schema",
    "json_schema": {
      "name": "answer",
      "schema": {
        "type": "object"
      }
    }
  }
}
```

This `json_schema` object is copied from a published LM Studio JSON-lane job of this experiment, `muse-glimmer-1.5-30b-json` in [this resolved configuration](../../docs/results/visual-analysis/campaign-20261223T210215Z-ce492039-visualanalysis-visual-analysis-1/resolved-config.json). It asks for a JSON object and does not name the fields of a task: the scorer checks keys and types as before. A `response_format` of type `json_object` counts as the JSON lane too.

By convention the model label of a JSON-lane case ends in `-json`: set `identity.model` to the label of the plain case plus `-json`, for example `gemma4-26b-moe-json`. `config.model_id` can stay, because a label may extend it by a suffix. Keep `config.model_sha256`: the hash is what makes the two cases one model file. Record the option in `placement_notes` as a controlled setting of the case.

A case without such an option is in the plain lane. The cases under `cases/` are plain-lane cases; add the option to your copy. A plain-lane run stays in the index and in its report. It is diagnostic for a model file and server that also has a JSON-lane run on the same workload version, and earns no place there, also when the JSON-lane run failed. A pair that has plain-lane runs only is ranked by them.

## Attempts, telemetry, and reports

An attempt writes `requests.jsonl`, `metadata.json`, and `telemetry.json` using the shared content runner. Requests retain hashes, frame sizes/dimensions/timestamps, repetition and synthetic labels, numeric scores, backend usage, timings, and error types. Raw outputs are opt-in through `save_outputs`; the default omits them. Image payloads and base64 data are never written into the request records. The frozen suite and generated assets remain the input evidence.

Telemetry uses the existing sampler: sampled GPU/system use and optional backend process-tree RSS. Supply `backend_pid` if the local backend process can be identified. Other processes may affect system/GPU counters; process-tree RSS may double-count shared pages; sampled peaks can miss transients. Missing observations remain unavailable. Successful inference does not by itself prove a memory ceiling or stable long-run operation.

The existing report exporter produces raw sanitized measurements, JSON/CSV summaries, a manifest, and the resolved configuration. This plugin adds `visual-analysis-summary.json` and a Markdown task-score table. The supplement contains per-category scores, denominators, failed-request counts, and timing coverage. Reports retain synthetic labeling and exclude this experiment from the generic cross-experiment top ranking. All examples set `publish.mode: none`; publishing measured results uses the existing [results workflow](../../docs/RESULTS.md).

## Extending the suite

Copy the suite into a new versioned workload directory, add only images you have permission to evaluate, record source/license/preprocessing in provenance, and pin every byte. Use new task IDs and a new benchmark ID when the task population or answers change. Keep the questions separate from `expected`: only the questions, frame ordering/timestamps, and image bytes reach the model. Avoid embedding an answer in an asset filename or question. Use held-out representative images and reviewed annotations before drawing deployment conclusions from a new suite.

The currently supported answer contract is deliberately small. Tasks requiring segmentation masks, bounding-box matching, open-ended caption judgment, or native audio/video need separately defined metrics and provenance rather than coercion into exact-field accuracy.

## Verification and sources

```bash
python -m unittest discover -s tests -p test_visual_analysis.py
python -m unittest discover -s tests
```

Tests exercise deterministic regeneration, asset mutations/path boundaries, timestamps, malformed answers, failed-first-request scoring, actual loopback Ollama/OpenAI-style streams, fixture scheduling, report export, and all example plans. Loopback servers return controlled protocol fixtures; these tests establish no model, hardware, or production-backend performance result.

Protocol documentation checked 2026-11-30:

- [Ollama vision](https://docs.ollama.com/capabilities/vision): REST image payloads are base64 in the message's `images` array.
- [LM Studio chat completions](https://lmstudio.ai/docs/developer/openai-compat/chat-completions): OpenAI-compatible streaming chat endpoint and message semantics.
- [LM Studio image input](https://lmstudio.ai/docs/typescript/llm-prediction/image-input): image-enabled models and supported image formats.
- [LM Studio model listing](https://lmstudio.ai/docs/developer/rest/list): the runtime's advertised vision capability, which should be checked alongside an actual image-input smoke request.
- [W3C PNG specification](https://www.w3.org/TR/png-3/): header fields, chunk ordering, scanline filters, and zlib image-data requirements. The harness accepts the narrower subset documented above.
