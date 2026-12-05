# What went into each experiment?

Choose an experiment to see its current workload and the next test that would support a hardware-specific recommendation. These are the checked-in suites and published examples at the December 2026 baseline. Each run selects its own tasks. Use the linked job and its suite hash to establish what actually ran.

| Experiment | Current data and scope | Next data to collect and how to grade it |
|---|---|---|
| [Hardware fit](../experiments/hardware-fit/README.md) | The measured WSL example used nine short prompts from reasoning, coding and math, each three times. The context sweep separately generates token-length probes. Projections have zero prompts. | Pair actual 2K, 4K and near-8K inputs with an output reserve. Hide different facts near the beginning, middle and end, plus unanswerable controls. Grade retrieved facts and sustained residency separately. Freeze the memory forecast before measurement. |
| [Model offloading](../experiments/model-offloading/README.md) | The published jobs used selections from seven authored category-smoke suites of three tasks each. The [four matched timing prompts](../experiments/model-offloading/workloads/matched-v1.json) cover short input, long input and sustained output. | Run the [matched 70B placement study](../experiments/model-offloading/matched/README.md) at 20 and 32 GPU layers. Pair its timing run with the pinned upstream v1 quality release or a source-disjoint, graded task suite. Publish release, category, scoring image, eligible and failed items. Keep v2 agent and v1 one-shot results separate. |
| [Decision models](../experiments/decision-models/README.md) | [Choice smoke](../experiments/decision-models/workloads/decisions.json) has two items. The [family pilot](../experiments/decision-models/workloads/family-split.json) has eight development and 24 test items. Available replay fixtures exercise the protocol. | Add newly authored families including ambiguity, clarification and plausible wrong routes. Collect answers from every feasible local generator on the same items. Freeze a best-fixed generator and a keyword router on development data. Score final-answer quality, paired regret and routing accuracy separately. |
| [Legal models](../experiments/legal-models/README.md) | The [fictional smoke suite](../experiments/legal-models/workloads/original-smoke/matters.json) has 16 matters in eight paired families. Retrieval, served generation, workflow and rescoring have different denominators. | Hold out entire matter families. Add superseded and missing authorities, counterfactual facts, and abstention cases. Pair no retrieval, retrieved sources and reviewer-approved sources. Two blinded reviewers grade dispositions, material claims and pinpoint support and adjudicate disagreements. Preserve the public aggregate projection. |
| [Summarization](../experiments/summarization/README.md) | [Four CC0 documents](../experiments/summarization/workloads/original-v1.json) cover a corrected decision, incident timeline, meeting actions and a technical lesson. Published lexical, key-fact and citation checks are proxies. | Add rights-cleared short and long sources across domains with distractors, negation, dates and corrected numbers. Split by original source. Annotate required facts with evidence spans and acceptable paraphrases. Blind-grade cited claim support, omissions and contradictions in free-text and structured modes. |
| [Categorization](../experiments/categorization/README.md) | The [six-class service taxonomy](../experiments/categorization/workloads/original-v1/suite.json) has eight single-label and six multi-label items, including unknowns. | Add rare classes, overlapping labels, ambiguous and out-of-taxonomy cases plus text, transcripts and visual descriptions. Partition by original source. Publish label support, abstentions and coverage. Freeze thresholds on development data, then compare macro-F1, critical-class recall and exact-set accuracy. |
| [Visual analysis](../experiments/visual-analysis/README.md) | [Five authored tasks](../experiments/visual-analysis/workloads/original-v1.json) use four stills and one three-frame sequence. They exercise counting, position, chart reading, OCR and ordering. | Add licensed scenes, charts and legible or ambiguous text across resolutions. Keep all frames from a source video in one split. Include blank input, text-only and reversed-frame controls. Score strict output and blinded semantic content separately. Label answers that frame timestamps reveal. |
| [Transcription](../experiments/transcription/README.md) | The [checked-in protocol fixture](../experiments/transcription/workloads/protocol-smoke.json) is two silent clips with mock responses. The [published Windows audio](results/README.md#transcription-on-windows-of-2026-12-02) is eight LibriSpeech utterances from one speaker and one speech-address clip, about 97 s and 227 reference words. The measured suite was local. | Add rights-cleared, independently transcribed speakers, channels, accents, background noise, overlap, silence, names and numbers. Split by speaker and recording session. Pin audio and reference hashes, normalization and adjudicated reference variants. Report corpus WER, critical-word errors and failed audio minutes. |
| [Embedding models](../experiments/embedding-models/README.md) | The [original suite](../experiments/embedding-models/workloads/original-v1.json) has 48 fictional passages and 24 queries, four in each of six categories (lexical, paraphrase, hard negative, numeric detail, negation, several relevant passages), with graded judgments. | Freeze a public retrieval set that has published scores (SciFact: 5,183 passages and 300 test queries) and a set from the target domain, both outside the repository. Use the prefixes of each model card. Compare one model file across servers before comparing models. Publish the inputs cut, the queries scored and planned, and the difference from the published nDCG@10 of the same model. |

## What to publish with each result

Place a short **Test data** paragraph immediately before the quality table. A newcomer should be able to answer “what was tested?” without opening a manifest. Link technical details in the same paragraph. Use “unknown” for missing fields. Where public release is restricted, link the permitted aggregate description and reconstruction procedure.

| Field | What to record |
|---|---|
| Source and version | Suite ID, release and digest, source and license per component, acquisition or local reconstruction steps, reference provenance and scorer version. Label generated fixtures, public benchmarks, replayed outputs and live model runs. |
| Composition | Unit, independent source/family count, strata and per-stratum support. Report context and output lengths, document sizes, image resolution/frame count, or audio seconds as appropriate. Describe language/domain and known omissions. |
| Split and leakage | Split rule and freeze date, which inputs or labels were used in development, source/near-duplicate checks, and publicly visible tasks. Reserve a genuinely unseen confirmation set when published pilot items have already been inspected. |
| Denominators | Planned, attempted, returned and actually graded unique items. Separate repeated timing attempts, warmups, skipped/failed inputs, human-reviewed count, and any conditional score over successful responses. |
| Evidence | Exact job and publication, first scored repetition policy, metric direction, coverage and uncertainty. Link config, machine-readable scores and raw evidence. For licensed inputs, publish only what may be shared. |

**Worked example from the Windows speech pilot.** Nine clips from two source groups supplied 227 reference words. Eight clips share one reader. Each of five pipelines returned all nine transcripts. The first measured repetition supplied word errors, while 27 measured requests per pipeline supplied timing. The published references were not independently checked by listening. The fixed normalization counts “Mr.” versus “Mister” as different. Report a separately named sensitivity analysis if an alternative normalization is useful. [Results and limitations](results/README.md#transcription-of-three-more-models-on-windows-2026-12-03)

## Collect enough independent data to decide

1. Estimate paired disagreement, failure rates and variation on development sources. Define the smallest meaningful quality loss, critical-class floors, minimum coverage and the number of independent sources required for a useful interval before opening the test set.
2. Compare the same hashed inputs, references and scorer across finalists. Keep all planned items in the coverage denominator. Source-sharing examples and repeat calls must travel together. Keep an untouched confirmation split if model discovery or prompt tuning has used the pilot repeatedly.
3. Report the paired difference with uncertainty. For corpus error rates, recompute the corpus ratio on each resample of source clusters. For macro-F1, recompute the metric from pooled confusion counts on every resample. For a handful of speakers or matters, publish the raw paired counts and collect more independent units.
4. Record deployment priorities and publish a dated decision scoped to hardware, OS, model artifact, runtime, operating mode and workload. Report uncertainty or missing comparisons beside the result.

### Run a paired analysis

For correctness fractions and corpus error rates on identical reference units, save the paired counts to JSON and run `python scripts/paired_quality.py study.json`. Use the counts from the first scored repetition. The illustrative record below deliberately has too few sources for an interval.

```json
{
  "direction": "lower",
  "max_quality_loss": 0.01,
  "minimum_sources": 20,
  "items": [
    {"id": "clip-1", "source": "speaker-A", "reference": 2, "candidate": 1, "denominator": 40},
    {"id": "clip-2", "source": "speaker-A", "reference": 0, "candidate": 1, "denominator": 25}
  ]
}
```

Here the event counts are word edits, the denominator is reference words and 0.01 means one absolute percentage point. For accuracy, supply correct counts and use `higher`. Set the study's margin and minimum independent sources before scoring. The tool resamples whole source groups with replacement and recomputes candidate minus reference on each draw. It reports whether the interval clears the margin. Inspect planned coverage, critical failures and paired job identities separately before timing or endorsing either candidate. For missing transcripts, report their audio duration and coverage, and apply the study's declared missing-output rule. Macro-F1, quantiles and reviewer adjudications require their own estimators.
