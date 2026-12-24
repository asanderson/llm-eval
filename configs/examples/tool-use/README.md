# Local tool use campaigns

These examples measure [tool use](../../../experiments/tool-use/README.md) on one machine. Each OS has four campaigns: `campaign-conformance.json` (the protocol checks on all six server lanes, 6 jobs), `campaign-in-vram.json` (the primary model of the `small`, `medium` and `large` tiers on every lane, 18 jobs), `campaign-xlarge.json` (6 jobs) and `campaign-stress.json` (the stress suite for each tier's primary on llama.cpp, 4 jobs). Candidate names are editable slots, and all model provenance is deliberately unresolved. The files plan as shipped; real execution refuses unresolved provenance before it starts a server. No model or GPU measurements are included.

| Environment | Read-only planning command |
|---|---|
| Windows 11 | `python -m llm_eval plan --campaign configs/examples/tool-use/raider-windows/campaign-in-vram.json` |
| WSL2 / Ubuntu | `python -m llm_eval plan --campaign configs/examples/tool-use/raider-wsl/campaign-in-vram.json` |
| Native Ubuntu | `python -m llm_eval plan --campaign configs/examples/tool-use/raider-ubuntu/campaign-in-vram.json` |

Run from the repository root. The Python command and forward-slash paths also work in PowerShell. All targets use the shared physical host identity `raider`, run one job at a time and do not publish. Do not edit the files here or under `experiments/tool-use/cases/`: `scripts/tool_use_cases.py` writes them from the [matrix](../../../experiments/tool-use/matrix.json), and a test compares them.

## What a job needs

An `evaluate` or `conformance` job starts and stops its own model server:

1. **The server, installed by setup.** `llm-eval setup --campaign FILE` installs the servers of a campaign's cases under `.platforms/OS_ID/PLATFORM/` and writes the installation state a job reads. LM Studio is installed by the operator at the pinned version; setup verifies it. In the LM Studio app, switch off just-in-time loading, Auto-Evict, MCP and plugins first.
2. **The model file, locked.** One model variant in a directory of its own and the lock `python -m llm_eval lock` wrote for it. The cases expect `models/NAME/` and `artifacts/NAME.lock.json`, where `NAME` is the model id and quantization in lower case, such as `qwen35-9b-q4_k_m`. Qwen3.8-27B at Q8_0 keeps the catalog's name, `qwen38-27b`.
3. **Free ports and no second copy of the server.** 8120 (llama.cpp), 8121 (ik_llama.cpp), 8122 (KoboldCpp), 1234 (LM Studio) and 11435 (Ollama, with a model store of its own). An Ollama of your own on port 11434 is left alone. For Ollama, unset `OLLAMA_GO_TEMPLATE` and `OLLAMA_CONTEXT_LENGTH`: both change the prompt without saying so, and a job refuses to start while either is set.

No container runtime is needed.

## Prepare an operator-owned copy

1. Write `configs/local/tool-use/pins.json` with what you fetched and installed. `models` is keyed by the model id and quantization in lower case; `harnesses` by the lane id of the matrix (`llamacpp`, `ik-llamacpp`, `ollama`, `lmstudio`, `koboldcpp`, `koboldcpp-universal`):

   ```json
   {
     "models_dir": "/absolute/path/to/models",
     "locks_dir": "/absolute/path/to/artifacts",
     "models": {
       "qwen35-9b-q4_k_m": {
         "model_revision": "FULL_COMMIT_OF_THE_GGUF_REPOSITORY",
         "model_sha256": "SHA256_OF_THE_LOCKED_WEIGHT_FILE",
         "template_sha256": "SHA256_OF_THE_CHAT_TEMPLATE_IN_USE",
         "model_file": "WEIGHT_FILE_NAME.gguf"
       }
     },
     "harnesses": {
       "llamacpp": {"backend_version": "EXACT_VERSION_OR_COMMIT"}
     }
   }
   ```

   For an `xlarge` model add `gpu_layers` (and `gpu_offload` for LM Studio) once you have chosen the split; without them the tier's default of the matrix is used.
2. Generate the copy for your OS:

   ```bash
   python scripts/tool_use_cases.py --out configs/local/tool-use --hardware-config raider-windows --pins configs/local/tool-use/pins.json
   ```

   It writes the cases, the inventory and five campaigns in the order of the runbook. A value the pins file does not give stays a `REPLACE_WITH_...` placeholder, so a job for a model you did not fetch refuses to run. Run the command again whenever the pins change: it keeps the `inventory.json` that is there.

   | Campaign | Jobs | What it is for |
   |---|---|---|
   | `campaign-conformance.json` | 12 | protocol checks, two models on six lanes |
   | `campaign-pilot.json` | 6 | one model on five servers, and llama.cpp once more with its prompt cache off |
   | `campaign-primaries.json` | 24 | the primary of each tier on six lanes |
   | `campaign-others.json` | 35 | the other model files on five servers |
   | `campaign-stress.json` | 20 | the stress suite, four primaries on five servers |

3. Record hardware observations in the `attestation` of the inventory's hardware configuration: power mode, driver and the other programs that run.

Read the failed transcripts of the pilot before the large campaigns: a fault of a server or a template looks like a weak model in the totals. The [plan](../../../docs/superpowers/plans/2026-12-24-tool-use.md#part-b-the-first-measurement-on-the-raider) gives the order, the approvals and what is published.

Windows and WSL on the same laptop must share the host reservation described in the [WSL walkthrough](../../../docs/WSL_RAIDER_WALKTHROUGH.md#share-the-windows-physical-host-reservation).
