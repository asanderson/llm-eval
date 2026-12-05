# Local embedding model campaigns

These examples measure retrieval quality and embedding speed on a frozen suite of passages and queries. Each OS campaign has seven jobs for five models: EmbeddingGemma 2, nomic-embed-text v1.5, Granite Embedding 311M multilingual R2, LFM2.5-Embedding-350M and llama-nemotron-embed-1b-v2 through Ollama, and nomic-embed-text v1.5 again through LM Studio and KoboldCpp. Candidate names are editable slots, and all model provenance is deliberately unresolved. The files plan as shipped; real execution refuses unresolved provenance before sending a request. No model or GPU measurements are included.

| Environment | Read-only planning command |
|---|---|
| Windows 11 | `python -m llm_eval plan --campaign configs/examples/embedding-models/raider-windows/campaign.json` |
| WSL2 / Ubuntu | `python -m llm_eval plan --campaign configs/examples/embedding-models/raider-wsl/campaign.json` |
| Native Ubuntu | `python -m llm_eval plan --campaign configs/examples/embedding-models/raider-ubuntu/campaign.json` |

Run from the repository root. The Python command and forward-slash paths also work in PowerShell. The inventory selects the repository's matching OS profile. All targets use the shared physical host identity `raider`, run one job at a time, and disable automatic publication.

## Prepare an operator-owned copy

1. Copy the selected OS campaign and inventory into `configs/local/embedding-models/`. Their relative `inventory.json` reference remains valid.
2. Copy the desired files from `experiments/embedding-models/cases/*.example.json` into that same directory. Set each copied case's `parameters.suite` to the absolute path of `experiments/embedding-models/workloads/original-v1.json`, or to a suite you froze with the [conversion helper](../../../experiments/embedding-models/README.md#public-datasets). Paths in a case resolve relative to that case.
3. In the copied campaign, replace the case aliases with the filenames of those copied cases, for example `"cases": ["ollama-nomic-embed-text.example.json"]`. Remove candidate slots that are not installed.
4. Complete each case's `config`: `served_model`, `model_revision`, `model_sha256`, `backend_version`, `quantization` and observed `placement_notes`. Record hardware observations in `hardware_attestation`. Keep `identity.model` and `config.model_id` as matching labels; `identity.harness` must match `config.platform`.
5. Check `embedding` against the card of the exact model file: `dimensions`, `query_prefix` and `document_prefix`. A wrong prefix lowers the score without an error.
6. Start the local server and load the exact model with the context length in `context_tokens`.
7. For WSL, fill `lock_root` with the shared Windows lock directory as described in the [WSL host reservation instructions](../../../docs/WSL_RAIDER_WALKTHROUGH.md#share-the-windows-physical-host-reservation). A Windows-host service must be reachable through the configured loopback endpoint from the WSL worker.

## Serve one model file on each server

To compare servers, serve the same GGUF file on each and record its SHA-256 in `model_sha256`.

| Server | Serve the file | `served_model` | Endpoint |
|---|---|---|---|
| Ollama | Write a Modelfile with the line `FROM /absolute/path/to/model.gguf`, then run `ollama create NAME -f Modelfile` | `NAME` | `http://127.0.0.1:11434/api/embed` |
| LM Studio | `lms import /absolute/path/to/model.gguf --user-repo local/NAME --hard-link --yes` (`--user-repo` names the folder it is filed under, `--yes` answers the questions, and without `--hard-link` or `--copy` the command moves the file), then `lms load MODEL_KEY --identifier NAME --context-length N --gpu max`, then `lms server start` | `NAME` | `http://127.0.0.1:1234/v1/embeddings` |
| KoboldCpp | `koboldcpp --embeddingsmodel /absolute/path/to/model.gguf --embeddingsgpu --embeddingsmaxctx N --host 127.0.0.1 --port 5001 --skiplauncher` | The file name without `.gguf` | `http://127.0.0.1:5001/v1/embeddings` |

`served_model` must be the name the server reports in its replies: a job fails with `WrongModel` when the two differ. Ollama receives the context length with every request. LM Studio and KoboldCpp take it when the model is loaded, so load with the same `N` as `context_tokens`. KoboldCpp runs the embedding model on the CPU unless `--embeddingsgpu` is given. Change a port if needed while preserving a literal loopback address.

A run fails before it measures when the server does not embed the longest input (`FirstRequestFailed`) or drops part of it without an error (`InputsTruncated`). The job's `worker.log` holds the message. Raise the context length, or set `embedding.max_input_chars`, as the [experiment guide](../../../experiments/embedding-models/README.md#truncated-input-and-the-wrong-model) describes.

Run the completed local copy:

```bash
python -m pip install -e ".[telemetry,reporting]"
python -m llm_eval plan --campaign configs/local/embedding-models/campaign.json
python -m llm_eval run --campaign configs/local/embedding-models/campaign.json
```

The default local campaign uses one warmup pass and three measured passes. The model remains externally served; campaign execution does not load or unload it. Ensure that each selected job's exact model is loaded and that other measurements do not compete for the host. To run models with manual server switching, use one selected case per campaign and retain each result directory.

Use the printed campaign directory for status, resume, or report regeneration:

```bash
python -m llm_eval status --campaign-dir results/CAMPAIGN
python -m llm_eval resume --campaign-dir results/CAMPAIGN --retry-failed
python -m llm_eval report --input results/CAMPAIGN/experiments/embed-embedding-models-1
```

The report includes `embedding-models-summary.json`, raw records, generic JSON/CSV summaries, and a manifest. Superseded attempts remain in raw data; only the latest attempt contributes to the supplement. Quality uses the first measured repetition of every planned query, while timing uses all successful measured requests.

For a software-only check without a model server, use [the fixture campaign](../../../campaigns/embedding-models-smoke.json). See the [experiment guide](../../../experiments/embedding-models/README.md) for the settings, the input checks, the metric definitions and the measured behaviour of each server.
