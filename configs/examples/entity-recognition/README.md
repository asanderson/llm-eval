# Local entity-recognition campaigns

These examples ask five candidate models in six setups to extract the entities of the original suite's 24 texts: Gemma 4 31B, Llama 3.1 8B, gpt-oss 20B, Nemotron 3 33B and Muse Glimmer 30B through Ollama, and Gemma 4 31B through LM Studio. Candidate names are editable slots, and all model provenance is deliberately unresolved. The files plan as shipped; real execution refuses unresolved provenance before it sends a request. No model or GPU measurement is included.

| Environment | Read-only planning command |
|---|---|
| Windows 11 | `python -m llm_eval plan --campaign configs/examples/entity-recognition/raider-windows/campaign.json` |
| WSL2 / Ubuntu | `python -m llm_eval plan --campaign configs/examples/entity-recognition/raider-wsl/campaign.json` |
| Native Ubuntu | `python -m llm_eval plan --campaign configs/examples/entity-recognition/raider-ubuntu/campaign.json` |

Run from the repository root. The Python command and forward-slash paths also work in PowerShell. Every target uses the shared physical host identity `raider`, runs one job at a time and does not publish automatically.

## Prepare an operator-owned copy

1. Copy the selected OS campaign and inventory into `configs/local/entity-recognition/`. Their relative `inventory.json` reference stays valid.
2. Copy the cases you want from `experiments/entity-recognition/cases/*.example.json` into the same directory. Set each copied case's `parameters.suite` to the absolute path of `experiments/entity-recognition/workloads/original-v1.json`, or of a suite that the [dataset helper](../../../experiments/entity-recognition/README.md#public-datasets) wrote. Paths in a case resolve relative to the case.
3. In the copied campaign, replace the case aliases with the file names of the copied cases, for example `"cases": ["ollama-gemma4-31b.example.json"]`. Remove the slots of models that are not installed.
4. Complete each case's `config`: the exact `served_model`, `model_revision`, `model_sha256`, `template_sha256`, `backend_version`, `quantization` and the observed `placement_notes`. Record hardware observations in `hardware_attestation`. `identity.harness` must match `config.platform`, and `identity.model` must be `config.model_id`, optionally with a suffix such as `-json`.
5. Start the server and load the exact model. Ollama uses `http://127.0.0.1:11434/api/chat`; the LM Studio example uses `http://127.0.0.1:1234/v1/chat/completions`. Another port is fine; the address must stay a literal loopback address. Match the server's context length to `context_tokens` and use the backend's loaded id for `served_model`.
6. Send one unmeasured request with the case's settings and check that the reply is one JSON object within `max_output_tokens`. A thinking model needs `think` in `request_options`, and a model that wraps JSON in Markdown fences needs Ollama's `format: json`; see [Local model campaigns](../../../experiments/entity-recognition/README.md#local-model-campaigns).
7. For WSL, set `lock_root` to the shared Windows lock directory as the [WSL host reservation instructions](../../../docs/WSL_RAIDER_WALKTHROUGH.md#share-the-windows-physical-host-reservation) describe.

Run the completed copy:

```bash
python -m pip install -e ".[telemetry,reporting]"
python -m llm_eval plan --campaign configs/local/entity-recognition/campaign.json
python -m llm_eval run --campaign configs/local/entity-recognition/campaign.json
```

A case runs one warmup and three measured requests for each text. The model stays externally served: the campaign neither loads nor unloads it. To switch models by hand, use one case per campaign and keep each result directory.

Use the printed campaign directory for status, resume or a new report:

```bash
python -m llm_eval status --campaign-dir results/CAMPAIGN
python -m llm_eval resume --campaign-dir results/CAMPAIGN --retry-failed
python -m llm_eval report --input results/CAMPAIGN/experiments/extract-entity-recognition-1
```

The report holds `entity-recognition-summary.json`, the raw records, the generic JSON and CSV summaries and a manifest. Superseded attempts stay in the raw data; only the latest attempt counts. The scores use the first measured reply to each text, and timing uses every successful measured reply.

For a software-only check without a model server, use [the fixture campaign](../../../campaigns/entity-recognition-smoke.json). The [experiment guide](../../../experiments/entity-recognition/README.md) gives the reply contract, the matching rule, the scores and their limits.
