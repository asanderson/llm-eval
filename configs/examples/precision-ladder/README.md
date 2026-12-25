# Local precision ladder campaigns

These examples run one model at several precisions, with everything else fixed, to measure what a lower precision costs on this machine. [catalog/precision-ladders.json](../../../catalog/precision-ladders.json) declares the two ladders, and the [methodology](../../../docs/METHODOLOGY.md#precision-ladders) says how to read the result. No rung has run.

| Ladder | Rungs | Cases |
|---|---|---|
| Gemma 4 31B | Q4_K_M, Q6_K, Q8_0 | `ladder-gemma4-31b-q4_k_m`, `ladder-gemma4-31b-q6_k`, `ladder-gemma4-31b-q8_0` |
| Gemma 4 E4B | Q4_K_M, Q8_0, BF16 | `ladder-gemma4-e4b-q4_k_m`, `ladder-gemma4-e4b-q8_0`, `ladder-gemma4-e4b-bf16` |

Each campaign plans the six cases for entity recognition and for financial analysis, twelve jobs through llama.cpp. The files plan as shipped; real execution refuses the unresolved placeholders.

| Environment | Read-only planning command |
|---|---|
| Windows 11 | `python -m llm_eval plan --campaign configs/examples/precision-ladder/raider-windows/campaign.json` |
| WSL2 / Ubuntu | `python -m llm_eval plan --campaign configs/examples/precision-ladder/raider-wsl/campaign.json` |
| Native Ubuntu | `python -m llm_eval plan --campaign configs/examples/precision-ladder/raider-ubuntu/campaign.json` |

Run from the repository root. Every target uses the shared physical host identity `raider`, runs one job at a time and does not publish automatically.

## What a case already holds

Each `ladder-*` case in `experiments/entity-recognition/cases/` and `experiments/financial-analysis/cases/` has the SHA-256 of its file as `model_sha256`, the precision as `quantization`, and the repository and commit as `model_revision`. A test compares them with the ladder file. The rungs of a ladder differ in nothing but these and the model label: context 8,192, output cap 2,048, seed 1, temperature 0 with `sampling: greedy`, one warmup, three measured requests, a JSON response format, and a timeout of 1,800 seconds for the rungs that do not fit the GPU.

## Prepare an operator-owned copy

1. Download the files of a ladder at its `source_revision` and check each SHA-256 against the ladder file. The six files take 107.5 GB.
2. Copy the selected campaign and inventory into `configs/local/precision-ladder/`, and the cases into the same directory. Set each copied case's `parameters.suite` to the absolute path of a frozen sample of a public set that the dataset helper of [entity recognition](../../../experiments/entity-recognition/README.md#public-datasets) or [financial analysis](../../../experiments/financial-analysis/README.md#public-datasets) wrote. The original suites check the setup; they are too small for an interval. Every rung of a ladder must name the same suite file.
3. In the copied campaign, replace the case aliases with the file names of the copied cases.
4. Use one llama.cpp build for every rung of a ladder. Complete each case's `config`: `served_model`, `template_sha256`, `backend_version`, the observed `placement_notes` and `hardware_attestation`. Leave `model_sha256`, `quantization`, `model_revision` and the measurement settings as they are, or change a measurement setting in every rung alike.
5. The server holds one file. Run one rung per campaign: load its file, send one unmeasured request, run the campaign with that one case, and keep the result directory. A Q6_K or Q8_0 file of the 31B model is larger than 24 GiB; record where its layers were placed.

```bash
python -m pip install -e ".[telemetry,reporting]"
python -m llm_eval plan --campaign configs/local/precision-ladder/campaign.json
python -m llm_eval run --campaign configs/local/precision-ladder/campaign.json
```

## Compare the rungs

```bash
python -m llm_eval report --input results/CAMPAIGN/experiments/EXPERIMENT_RUN
python scripts/precision_ladder.py --results DIRECTORY_OF_BUNDLES
python scripts/precision_ladder.py
```

`--results` takes a directory that holds bundles as `EXPERIMENT/PUBLICATION`, for example the `bundle/docs/results` directories of local reports copied together. Without it the command reads the published bundles under `docs/results`. It prints one table per ladder, experiment, server and system: each rung's difference from the Q8_0 rung, its 95% interval and the verdict against the margin of the ladder file. A rung whose settings match no reference is named below the tables.

The top five of a published experiment show the reference rung only. `python -m llm_eval rank-results --ladder-rungs` prints the guide with every rung.
