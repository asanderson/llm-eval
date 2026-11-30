# Local categorization campaigns

These examples evaluate a frozen content taxonomy in both single-label and multi-label modes. Each OS campaign has six jobs: the two modes for Inkling2 Mini (Ollama), Gemma4 (LM Studio), and Muse (Ollama). Candidate names are editable slots, and all model provenance is deliberately unresolved. The files plan as shipped; real execution refuses unresolved provenance before sending a request. No model or GPU measurements are included.

| Environment | Read-only planning command |
|---|---|
| Windows 11 | `python -m llm_eval plan --campaign configs/examples/categorization/raider-windows/campaign.json` |
| WSL2 / Ubuntu | `python -m llm_eval plan --campaign configs/examples/categorization/raider-wsl/campaign.json` |
| Native Ubuntu | `python -m llm_eval plan --campaign configs/examples/categorization/raider-ubuntu/campaign.json` |

Run from the repository root. The Python command and forward-slash paths also work in PowerShell. The inventory selects the repository's matching OS profile. All targets use the shared physical host identity `raider`, run one job at a time, and disable automatic publication.

## Prepare an operator-owned copy

1. Copy the selected OS campaign and inventory into `configs/local/categorization/`. Their relative `inventory.json` reference remains valid.
2. Copy the desired files from `experiments/categorization/cases/*.example.json` into that same directory. Set each copied case's `parameters.suite` to the absolute path of `experiments/categorization/workloads/original-v1/suite.json`, or to an independently frozen corpus. Paths in a case resolve relative to that case, so preserve or update every relative path when copying.
3. In both mode selections of the copied campaign, replace the case aliases with filenames of those copied cases. For example, use `"cases": ["ollama-inkling2-mini.example.json"]` to evaluate one chosen model in each mode. Remove candidate slots that are not installed.
4. Complete each case's `config`: exact `served_model`, `model_revision`, `model_sha256`, `template_sha256`, `backend_version`, `quantization`, and observed `placement_notes`. Record hardware observations in `hardware_attestation`. Keep `identity.model` and `config.model_id` as meaningful matching labels; `identity.harness` must match `config.platform`.
5. Start the local server and select the exact model. Ollama uses `http://127.0.0.1:11434/api/chat`; the LM Studio example uses `http://127.0.0.1:1234/v1/chat/completions`. Change the port if needed while preserving a literal loopback address. Match the server's context setting to `context_tokens`; use the backend's actual loaded ID for `served_model`, not the example's display label.
6. For WSL, fill `lock_root` with the shared Windows lock directory as described in the [WSL host reservation instructions](../../../docs/WSL_RAIDER_WALKTHROUGH.md#share-the-windows-physical-host-reservation). Follow that walkthrough's local serving/network preparation. A Windows-host service must be reachable through the configured loopback endpoint from the WSL worker. Collect Windows host memory evidence separately when interpreting WSL runs.

Run the completed local copy:

```bash
python -m pip install -e ".[telemetry,reporting]"
python -m llm_eval plan --campaign configs/local/categorization/campaign.json
python -m llm_eval run --campaign configs/local/categorization/campaign.json
```

The default local campaign uses one warmup and three measured requests per task. The model remains externally served; campaign execution does not load or unload it. Ensure that each selected job's exact model is available and that other measurements do not compete for the host. To run models with manual server switching, use one selected case per campaign and retain each result directory.

Use the printed campaign directory for status, resume, or report regeneration:

```bash
python -m llm_eval status --campaign-dir results/CAMPAIGN
python -m llm_eval resume --campaign-dir results/CAMPAIGN --retry-failed
python -m llm_eval report --input results/CAMPAIGN/experiments/categorize-categorization-1
```

`categorize-categorization-1` is the single-label experiment and `categorize-categorization-2` is the multi-label experiment. Each report includes `categorization-summary.json`, raw records, generic JSON/CSV summaries, and a manifest. Superseded attempts remain in raw data; only the latest attempt contributes to the supplement. Primary accuracy/F1 use the first measured response per task, while timing uses all successful measured responses.

For a software-only check without a model server, use [the fixture campaign](../../../campaigns/categorization-smoke.json). See the [experiment guide](../../../experiments/categorization/README.md) for the response contract, source hashes, metric definitions, and limitations.
