# Code generation tiers

How the [code generation experiment](../experiments/code-generation/README.md) places a model in one of five tiers by the weight bytes of its locked artifact, which lane each tier runs in and the verdict it can end in, and the stages every measured job passes. The sizes are those of the MSI Raider profile.

```mermaid
flowchart TD
  artifact["Locked artifact: weight bytes and hashes"]
  rule["Tier rule: the case states a tier, the plan checks it against the lock"]
  profile["Hardware profile and OS: VRAM, GPU budget, host RAM budget"]
  invram["small: up to 6 GiB medium: up to 12 GiB large: up to 18.7 GiB"]
  xlarge["xlarge: above 24 GiB, up to 74 GiB (68 under WSL2)"]
  xxlarge["2xlarge: above 74 GiB (68 under WSL2)"]
  control["control lane: every layer on the GPU verdict in_vram or not_in_vram"]
  offload["offload lane: GPU layers and host RAM verdict offloaded_resident, offloaded_paging or offloaded_unknown"]
  disk["disk lane: weights read from the drive while it runs; verdict disk_streamed, disk_unobserved or load_failed"]
  run["Managed server on the locked file: frozen suite, warmups and measured requests, static checks of every reply"]
  grade["Isolated container, after the server stopped: hidden tests of the saved programs"]
  report["Report row for each job: tier, placement verdict, static checks, hidden tests passed, speed"]
  artifact --> rule
  profile --> rule
  rule --> invram
  rule --> xlarge
  rule --> xxlarge
  invram --> control
  xlarge --> offload
  xxlarge --> disk
  control --> run
  offload --> run
  disk --> run
  run --> grade
  grade --> report
```

[View PNG rendering](code-generation-tiers.png).
