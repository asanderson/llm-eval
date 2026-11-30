# Visual-analysis campaign examples

These files demonstrate configuration and contain no measured model results. The original [experiment guide](../../../experiments/visual-analysis/README.md) describes the frozen images, metrics, model provenance, and local run preparation.

| Campaign | Hardware binding | Endpoint |
|---|---|---|
| `fixture-campaign.json` | Raider Ubuntu profile, synthetic only; usable without that host/GPU | None |
| `raider-windows/campaign.json` | Native Windows 11 | Ollama loopback |
| `raider-windows/lmstudio-campaign.json` | Native Windows 11 | LM Studio loopback |
| `raider-wsl/campaign.json` | WSL2 Ubuntu 26.04 | Ollama loopback inside the selected environment |
| `raider-wsl/lmstudio-campaign.json` | WSL2 Ubuntu 26.04 | LM Studio loopback inside the selected environment |
| `raider-ubuntu/campaign.json` | Native Ubuntu 26.04 | Ollama loopback |
| `raider-ubuntu/lmstudio-campaign.json` | Native Ubuntu 26.04 | LM Studio loopback |

Each measured campaign selects one backend, one external loaded model, and one physical host at a time. Their built-in case aliases point to templates under `experiments/visual-analysis/cases/`. Copy and complete a case and campaign in ignored `configs/local/` before running. Unresolved model, template, runtime, quantization, projector, or placement placeholders refuse execution before the first inference request. All campaigns disable publication.

The inventories match the existing generic Raider inventories. Native Windows and WSL retain physical host identity `raider`; replace WSL's `REPLACE_WITH_SHARED_WINDOWS_LOCK_ROOT` with the correct shared directory before a measured run. Follow the existing [shared lock instructions](../../../docs/WSL_RAIDER_WALKTHROUGH.md#share-the-windows-physical-host-reservation).

Run the deterministic fixture first:

```bash
python -m llm_eval plan --campaign configs/examples/visual-analysis/fixture-campaign.json
python -m llm_eval run --campaign configs/examples/visual-analysis/fixture-campaign.json --output results/visual-analysis
```

The fixture confirms the harness, scheduler, and report path. Its perfect expected-answer score and unavailable backend measurements are synthetic evidence. No model weights are downloaded and no model server is launched.
