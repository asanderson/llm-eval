# Candidate models for tool use

Review of 2026-12-24 for the [tool use experiment](../../experiments/tool-use/README.md). The rule is the owner's rule for code generation: choose by published evidence, independent sources first and vendor figures never, and measure every chosen file on all five servers. The result is the [matrix](../../experiments/tool-use/matrix.json), 11 files, and [`model-evidence.json`](../../experiments/tool-use/model-evidence.json), which records for each file why it is there.

**This list is provisional.** The figures were read through a summarising fetch tool, not from the pages themselves. Step B1 of the [plan](../superpowers/plans/2026-12-24-tool-use.md#b1-repeat-the-evidence-lookup) reads every source again on the measuring machine before any download, and can change the list.

Nothing on this page has been measured in this experiment, and no file has been downloaded for it. A published figure describes the model as its evaluator ran it, on another machine and server, and figures of different sources cannot be ranked together.

**What counts as evidence.** The best class is an independent test of the same model at about four bits on a local server, with counts and a stated method. Rows of the large public function-calling boards count less: they format their own prompt and held no row for the newest open-weight models. Every independent study found is small: one machine, one server, often one run.

| Tier | Model | Developer | US model | GGUF file and size | Evidence | Known risk |
|---|---|---|---|---|---|---|
| small | [Qwen3.5-9B](https://huggingface.co/Qwen/Qwen3.5-9B), primary | Alibaba (Qwen) | no | bartowski Q4_K_M, 5.75 GiB | 80.0 % of 75 agent-mode attempts on llama.cpp ([study](https://arxiv.org/pdf/2610.11482)); 40 and 44 of 48 on Ollama on two machines ([test](https://mischianti.org/ollama-benchmark-gtx-1050-ti-tesla-p100-dgx-spark-tool-calling/)) | printed calls as text on an older Ollama ([issue](https://github.com/ollama/ollama/issues/14745)) |
| small | [Granite 4.2 8B](https://huggingface.co/ibm-granite/granite-4.2-8b) | IBM | yes | publisher's Q4_K_M, 4.98 GiB | 8 of 10 runs of an agentic refactor ([review](https://simonpcouch.com/blog/2026-09-02-local-agents-3/)) | one sample looped for 58.9 minutes |
| medium | [gpt-oss-20b](https://huggingface.co/openai/gpt-oss-20b), primary | OpenAI | yes | ggml-org MXFP4, 12.11 GB | 48 of 48 agent answers on Ollama ([test](https://mischianti.org/ollama-benchmark-gtx-1050-ti-tesla-p100-dgx-spark-tool-calling/)); 34 of 40 in LM Studio ([comparison](https://www.jdhodges.com/?p=11715)) | reasoning cannot be switched off; parser errors reported in LM Studio ([issue](https://github.com/lmstudio-ai/lmstudio-js/issues/493)) |
| medium | [Gemma 4 12B](https://huggingface.co/google/gemma-4-12B-it) | Google | yes | lmstudio-community Q4_K_M, 7.38 GB | 81.3 % in the data-engineering [study](https://arxiv.org/pdf/2610.11482); 8 of 9 long chains ([benchmark](https://nerdleveltech.com/local-models-long-tool-chains-benchmark)) | its own call notation; older GGUF uploads keep an older template ([thread](https://discuss.huggingface.co/t/gemma-4-bug-fixes-and-research-request/176979)) |
| medium | [Phi-4-reasoning-plus](https://huggingface.co/microsoft/Phi-4-reasoning-plus), control | Microsoft | yes | bartowski Q4_K_M, 8.43 GiB | none: its card does not cover tool calling | expected to fail the preflight, which tests that path |
| large | [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B), primary | Alibaba (Qwen) | no | unsloth UD-Q4_K_XL, 16.45 GiB | 152.6 of 176 on tool-eval-bench hard mode, first of seven ([results](https://prismix.dev/news/15d73b667b99)); 93.3 % at medium effort in the data-engineering [study](https://arxiv.org/pdf/2610.11482) | empty replies after long reasoning at default effort in that study's pilots |
| large | [Gemma 4 26B-A4B](https://huggingface.co/google/gemma-4-26B-A4B-it) | Google | yes | lmstudio-community Q4_K_M, 16.80 GB | 9 of 10 on an agentic refactor ([review](https://simonpcouch.com/blog/2026-09-02-local-agents-3/)); 20 of 33 coding-agent runs ([benchmark](https://dev.to/kuroko1t/benchmarking-local-coding-llms-11-realistic-tasks-232-runs-and-the-bugs-my-bench-found-in-my-46pl)) | stopped after the first call of a sequence in one test ([comparison](https://dev.to/carryologist/model-showdown-round-3-ditching-ollama-in-favor-of-llamacpp-5g8n)) |
| large | [Qwen3.6-27B](https://huggingface.co/Qwen/Qwen3.6-27B) | Alibaba (Qwen) | no | bartowski Q4_K_M, about 17 GB (as an Ollama tag of the same quantization) | 96.0 % in the data-engineering [study](https://arxiv.org/pdf/2610.11482); 98.61 on an [agentic score board](https://huggingface.co/datasets/witcheer/agentic-score-leaderboard), at Q6_K | none specific found |
| xlarge | [Qwen4 35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B), primary | Alibaba (Qwen) | no | bartowski Q4_K_M, 34.75 GiB | 9 of 9 on a 28-call chain, on another runtime and precision ([benchmark](https://nerdleveltech.com/local-models-long-tool-chains-benchmark)) | reports of loops and missing calls in December 2026 ([discussion](https://news.ycombinator.com/item?id=50784644)) |
| xlarge | [gpt-oss-120b](https://huggingface.co/openai/gpt-oss-120b) | OpenAI | yes | ggml-org MXFP4, 59.03 GiB | 45 of 48 agent answers on Ollama ([test](https://mischianti.org/ollama-benchmark-gtx-1050-ti-tesla-p100-dgx-spark-tool-calling/)) | as gpt-oss-20b |
| xlarge | Qwen3.8-27B, as above | Alibaba (Qwen) | no | unsloth Q8_0, 27.05 GiB | none of its own: the pair of the `large` primary, to compare precision and placement within one model | as the `large` primary |

GiB sizes are exact file sizes from the [code generation review](code-generation.md); seven of these files are that experiment's. GB sizes are listings read for this repository's other reviews and for this one, and the lock decides the tier of a case, not this table.

## Choices

- **Seven files are reused** from code generation. The four new ones are gpt-oss-20b, the two Gemma 4 files and Qwen3.6-27B, about 51 to 53 GB.
- **Three call syntaxes inside VRAM**, so that a model effect can be told from a parser effect: the XML form of Qwen and Granite, gpt-oss's Harmony format and Gemma 4's own notation.
- **A US model in every tier**, by the origin rule of the [catalog](../../catalog/model-origins.json).
- **One negative control**, Phi-4-reasoning-plus.

## Left out

- The 4-bit files of the 35B-A3B models and of Nemotron 3 Nano fall between 18.7 and 24 GiB on the Raider, where the harness assigns no tier.
- The 4-bit files of Gemma 4 31B leave no room for its cache.
- Gemma 4 E4B would give the `small` tier a second call syntax; its evidence is weak. It is the file to add if the owner wants that.

## What was not checked

No model was run and no file downloaded. The Hugging Face file listings of the four new files were not all read, and their exact byte sizes are open until step B1. No independent measurement of one model file's tool calling across several servers was found, and no comparison of thinking on and off for local models of 9B or more.
