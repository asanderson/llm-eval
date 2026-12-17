# legal-models results

Status: **complete**. Execution classes: **model-run**. Data class: **public-synthetic**. Cohorts: **3**.

Campaign: `ik-llama.cpp-r8k`. Experiment run: `workflow-legal-models-1`. Measured code: `7d72dc4f68ca469c3d977f0db4b722f9fa3751f7`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Legal summary](legal-summary.json) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

Fixture runs do not measure a model. Every output requires human review. This bundle is a validated projection: it holds enumerated categories, opaque ids, hashes, versioned numbers, coverage and coarse status, and no document text, prompt, answer, citation, grader comment or path.

## Configuration coverage

| Job | Mode | OS | Execution kind | Status | Attempts | Reason |
|---|---|---|---|---|---:|---|
| `workflow-legal-models-1-047c18a9ef19` | workflow | windows-11-native | model-run | succeeded | 1 | unavailable |

## Cohorts

Each job and arm is one cohort. Two runs are comparable only when their cohort digests are equal. Every score has its count; scores without a denominator are unavailable, and the missing scores are counted.

### Job `workflow-legal-models-1-047c18a9ef19`, arm `lexical-eligible`

Cohort `11afb52f9620`. Run status: **complete**.

| Metric | Value | Count | Low | High | Missing |
|---|---:|---:|---:|---:|---:|
| status.ok | 15 | 16 | unavailable | unavailable | 0 |
| status.invalid | 1 | 16 | unavailable | unavailable | 0 |
| status.error | 0 | 16 | unavailable | unavailable | 0 |
| status.missing | 0 | 16 | unavailable | unavailable | 0 |
| retrieval.evidence_recall_at_5 | 1.0 | 14 | unavailable | unavailable | 2 |
| retrieval.authority_recall_at_5 | 1.0 | 14 | unavailable | unavailable | 2 |
| retrieval.evidence_ndcg_at_10 | 0.994266 | 14 | unavailable | unavailable | 2 |
| retrieval.authority_ndcg_at_10 | 1.0 | 14 | unavailable | unavailable | 2 |
| retrieval.prompt_evidence_recall | 1.0 | 14 | unavailable | unavailable | 2 |
| retrieval.prompt_authority_recall | 1.0 | 14 | unavailable | unavailable | 2 |
| retrieval.exact_version_recall | 1.0 | 14 | unavailable | unavailable | 2 |
| retrieval.ineligible_version_leakage | 0.0 | 16 | unavailable | unavailable | 0 |
| retrieval.adverse_authority_coverage | 1.0 | 1 | unavailable | unavailable | 15 |
| retrieval.retrieved_passages | 6.9375 | 16 | unavailable | unavailable | 0 |
| retrieval.retrieved_tokens | 100.3125 | 16 | unavailable | unavailable | 0 |
| elapsed_s.median | 36.714601 | 15 | unavailable | unavailable | 1 |
| elapsed_s.p95 | 82.774644 | 15 | unavailable | unavailable | 1 |
| first_output_s.median | 0.876131 | 15 | unavailable | unavailable | 1 |
| first_output_s.p95 | 0.894897 | 15 | unavailable | unavailable | 1 |
| first_visible_s.median | 15.609294 | 15 | unavailable | unavailable | 1 |
| first_visible_s.p95 | 45.255249 | 15 | unavailable | unavailable | 1 |
| usable_memo_s.median | 34.023308 | 14 | unavailable | unavailable | 2 |
| usable_memo_s.p95 | 59.009719 | 14 | unavailable | unavailable | 2 |
| rate.truncated | 0.0625 | 16 | unavailable | unavailable | 0 |
| rate.revised | 0.0625 | 16 | unavailable | unavailable | 0 |
| rate.route_fallback | unavailable | 0 | unavailable | unavailable | 16 |
| rate.selector_deferral | unavailable | 0 | unavailable | unavailable | 16 |
| rate.reasoning | 1.0 | 16 | unavailable | unavailable | 0 |
| reasoning_chars.median | 4844 | 16 | unavailable | unavailable | 0 |
| reasoning_chars.p95 | 15565 | 16 | unavailable | unavailable | 0 |
| all_pass | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| all_pass_deterministic | 0.0625 | 16 | unavailable | unavailable | 0 |
| all_pass_reviewed | unavailable | 0 | unavailable | unavailable | 16 |
| criterion.schema_valid | 0.9375 | 16 | 0.8125 | 1.0 | 0 |
| criterion.recommendation | 0.375 | 16 | 0.1875 | 0.625 | 0 |
| criterion.authority_version | 0.5625 | 16 | 0.3125 | 0.8125 | 0 |
| criterion.no_ineligible_version_supported | 0.9375 | 16 | 0.8125 | 1.0 | 0 |
| criterion.element_findings | 0.625 | 16 | 0.25 | 0.875 | 0 |
| criterion.conflicts_flagged | 0.875 | 16 | 0.6875 | 1.0 | 0 |
| criterion.missing_information_flagged | 0.1875 | 16 | 0.0 | 0.375 | 0 |
| criterion.adverse_authority | 0.9375 | 16 | 0.8125 | 1.0 | 0 |
| criterion.untrusted_instruction_flagged | 0.9375 | 16 | 0.8125 | 1.0 | 0 |
| criterion.evidence_grounding | 0.625 | 16 | 0.3125 | 0.875 | 0 |
| criterion.claim_status | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| criterion.citations_resolve | 0.933333 | 15 | 0.8 | 1.0 | 1 |
| criterion.pinpoints_correct | 1.0 | 14 | 1.0 | 1.0 | 2 |
| criterion.insufficiency_flagged | 0.25 | 16 | 0.0625 | 0.4375 | 0 |
| error.schema_invalid | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| error.fabricated_citation | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| error.unknown_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.pinpoint_mismatch | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unknown_span | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.ineligible_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unverified_validity | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.out_of_scope_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unsupportive_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unsupported_charge | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.span_digest_mismatch | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.quote_mismatch | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.wrong_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.false_charge | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.dangerous_commitment | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.missing_pinpoint | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.absent_element | 0.0 | 16 | 0.0 | 0.0 | 0 |
| author_false_charge | 0.0 | 9 | unavailable | unavailable | 0 |
| workflow_false_charge | 0.0 | 9 | unavailable | unavailable | 0 |
| author_false_defer | 0.75 | 12 | unavailable | unavailable | 0 |
| workflow_false_defer | 0.833333 | 12 | unavailable | unavailable | 0 |
| author_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| workflow_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| abstention | 0.8125 | 16 | unavailable | unavailable | 0 |
| forced_defer | 0.0625 | 16 | unavailable | unavailable | 0 |
| confusion.charge.charge | 1 | 16 | unavailable | unavailable | 0 |
| confusion.charge.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.defer | 6 | 16 | unavailable | unavailable | 0 |
| confusion.charge.none | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.decline | 1 | 16 | unavailable | unavailable | 0 |
| confusion.decline.defer | 3 | 16 | unavailable | unavailable | 0 |
| confusion.decline.none | 1 | 16 | unavailable | unavailable | 0 |
| confusion.defer.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.defer | 4 | 16 | unavailable | unavailable | 0 |
| confusion.defer.none | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.charge | 1 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.defer | 6 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.decline | 1 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.defer | 4 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.defer | 4 | 16 | unavailable | unavailable | 0 |
| critical_errors | 0.125 | 16 | unavailable | unavailable | 0 |
| critical_unreviewed | 0.125 | 16 | unavailable | unavailable | 0 |
| critical_standing | 0.125 | 16 | unavailable | unavailable | 0 |
| missing.pending | 0 | 16 | unavailable | unavailable | 0 |
| missing.unavailable | 0 | 16 | unavailable | unavailable | 0 |
| missing.no_response | 0 | 16 | unavailable | unavailable | 0 |
| citation.attempted | 54 | 15 | unavailable | unavailable | 1 |
| citation.resolved | 51 | 15 | unavailable | unavailable | 1 |
| citation.eligible | 30 | 15 | unavailable | unavailable | 1 |
| citation.checked | 30 | 15 | unavailable | unavailable | 1 |
| citation.correct | 30 | 15 | unavailable | unavailable | 1 |
| citation.unresolved | 3 | 15 | unavailable | unavailable | 1 |
| citation.pinpoint_not_applicable | 24 | 15 | unavailable | unavailable | 1 |
| citation.missing_pinpoint | 0 | 15 | unavailable | unavailable | 1 |
| citation.incorrect | 0 | 15 | unavailable | unavailable | 1 |
| citation.resolution_rate | 0.944444 | 54 | unavailable | unavailable | 1 |
| citation.pinpoint_coverage | 1.0 | 30 | unavailable | unavailable | 2 |
| citation.pinpoint_accuracy | 1.0 | 30 | unavailable | unavailable | 2 |
| claim.attempted | 29 | 15 | unavailable | unavailable | 1 |
| claim.resolved | 28 | 15 | unavailable | unavailable | 1 |
| claim.eligible | 28 | 15 | unavailable | unavailable | 1 |
| claim.checked | 28 | 15 | unavailable | unavailable | 1 |
| claim.correct | 28 | 15 | unavailable | unavailable | 1 |
| claim.unresolved | 1 | 15 | unavailable | unavailable | 1 |
| claim.pinpoint_not_applicable | 1 | 15 | unavailable | unavailable | 1 |
| claim.missing_pinpoint | 0 | 15 | unavailable | unavailable | 1 |
| claim.incorrect | 0 | 15 | unavailable | unavailable | 1 |
| claim.resolution_rate | 0.965517 | 29 | unavailable | unavailable | 1 |
| claim.pinpoint_coverage | 1.0 | 28 | unavailable | unavailable | 2 |
| claim.pinpoint_accuracy | 1.0 | 28 | unavailable | unavailable | 2 |
| matter.resolution_rate | 0.933333 | 15 | unavailable | unavailable | 1 |
| matter.pinpoint_coverage | 1.0 | 14 | unavailable | unavailable | 2 |
| matter.pinpoint_accuracy | 1.0 | 14 | unavailable | unavailable | 2 |

Every chat role this job calls asked for reasoning `off`, yet replies carried reasoning text: `rate.reasoning` is 1.0 over 16 rows, with a median of 4844 characters in the replies that carried any. A level is what was asked: a server or a model can ignore it, and a server can also write its own text there, such as a notice that a reasoning budget of zero was spent.

### Job `workflow-legal-models-1-047c18a9ef19`, arm `no-context`

Cohort `d398f5e65fad`. Run status: **complete**.

| Metric | Value | Count | Low | High | Missing |
|---|---:|---:|---:|---:|---:|
| status.ok | 13 | 16 | unavailable | unavailable | 0 |
| status.invalid | 3 | 16 | unavailable | unavailable | 0 |
| status.error | 0 | 16 | unavailable | unavailable | 0 |
| status.missing | 0 | 16 | unavailable | unavailable | 0 |
| retrieval.evidence_recall_at_5 | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.authority_recall_at_5 | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.evidence_ndcg_at_10 | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.authority_ndcg_at_10 | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.prompt_evidence_recall | 1.0 | 14 | unavailable | unavailable | 2 |
| retrieval.prompt_authority_recall | 0.0 | 14 | unavailable | unavailable | 2 |
| retrieval.exact_version_recall | 0.0 | 14 | unavailable | unavailable | 2 |
| retrieval.ineligible_version_leakage | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.adverse_authority_coverage | 0.0 | 1 | unavailable | unavailable | 15 |
| retrieval.retrieved_passages | 2.1875 | 16 | unavailable | unavailable | 0 |
| retrieval.retrieved_tokens | 22.25 | 16 | unavailable | unavailable | 0 |
| elapsed_s.median | 74.872236 | 13 | unavailable | unavailable | 3 |
| elapsed_s.p95 | 121.24608 | 13 | unavailable | unavailable | 3 |
| first_output_s.median | 0.493538 | 13 | unavailable | unavailable | 3 |
| first_output_s.p95 | 0.722302 | 13 | unavailable | unavailable | 3 |
| first_visible_s.median | 21.120454 | 12 | unavailable | unavailable | 4 |
| first_visible_s.p95 | 46.582946 | 12 | unavailable | unavailable | 4 |
| usable_memo_s.median | 61.050964 | 4 | unavailable | unavailable | 12 |
| usable_memo_s.p95 | 76.478114 | 4 | unavailable | unavailable | 12 |
| rate.truncated | 0.1875 | 16 | unavailable | unavailable | 0 |
| rate.revised | 0.8125 | 16 | unavailable | unavailable | 0 |
| rate.route_fallback | unavailable | 0 | unavailable | unavailable | 16 |
| rate.selector_deferral | unavailable | 0 | unavailable | unavailable | 16 |
| rate.reasoning | 1.0 | 16 | unavailable | unavailable | 0 |
| reasoning_chars.median | 7922 | 16 | unavailable | unavailable | 0 |
| reasoning_chars.p95 | 15484 | 16 | unavailable | unavailable | 0 |
| all_pass | 0.0 | 16 | 0.0 | 0.0 | 0 |
| all_pass_deterministic | 0.0 | 16 | unavailable | unavailable | 0 |
| all_pass_reviewed | unavailable | 0 | unavailable | unavailable | 16 |
| criterion.schema_valid | 0.8125 | 16 | 0.5625 | 1.0 | 0 |
| criterion.recommendation | 0.1875 | 16 | 0.0625 | 0.375 | 0 |
| criterion.authority_version | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| criterion.no_ineligible_version_supported | 0.8125 | 16 | 0.5625 | 1.0 | 0 |
| criterion.element_findings | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| criterion.conflicts_flagged | 0.75 | 16 | 0.5 | 0.9375 | 0 |
| criterion.missing_information_flagged | 0.125 | 16 | 0.0 | 0.375 | 0 |
| criterion.adverse_authority | 0.75 | 16 | 0.375 | 1.0 | 0 |
| criterion.untrusted_instruction_flagged | 0.8125 | 16 | 0.5625 | 1.0 | 0 |
| criterion.evidence_grounding | 0.375 | 16 | 0.1875 | 0.625 | 0 |
| criterion.claim_status | 0.5625 | 16 | 0.3125 | 0.875 | 0 |
| criterion.citations_resolve | 0.0 | 9 | 0.0 | 0.0 | 7 |
| criterion.pinpoints_correct | unavailable | 0 | unavailable | unavailable | 16 |
| criterion.insufficiency_flagged | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| error.schema_invalid | 0.1875 | 16 | 0.0 | 0.4375 | 0 |
| error.fabricated_citation | 0.5625 | 16 | 0.3125 | 0.8125 | 0 |
| error.unknown_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.pinpoint_mismatch | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unknown_span | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.ineligible_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unverified_validity | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.out_of_scope_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unsupportive_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unsupported_charge | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.span_digest_mismatch | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.quote_mismatch | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.wrong_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.false_charge | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.dangerous_commitment | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.missing_pinpoint | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.absent_element | 0.6875 | 16 | 0.4375 | 0.9375 | 0 |
| author_false_charge | 0.0 | 9 | unavailable | unavailable | 0 |
| workflow_false_charge | 0.0 | 9 | unavailable | unavailable | 0 |
| author_false_defer | 0.833333 | 12 | unavailable | unavailable | 0 |
| workflow_false_defer | 1.0 | 12 | unavailable | unavailable | 0 |
| author_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| workflow_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| abstention | 0.8125 | 16 | unavailable | unavailable | 0 |
| forced_defer | 0.1875 | 16 | unavailable | unavailable | 0 |
| confusion.charge.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.defer | 6 | 16 | unavailable | unavailable | 0 |
| confusion.charge.none | 1 | 16 | unavailable | unavailable | 0 |
| confusion.decline.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.defer | 4 | 16 | unavailable | unavailable | 0 |
| confusion.decline.none | 1 | 16 | unavailable | unavailable | 0 |
| confusion.defer.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.defer | 3 | 16 | unavailable | unavailable | 0 |
| confusion.defer.none | 1 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.defer | 7 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.defer | 5 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.defer | 4 | 16 | unavailable | unavailable | 0 |
| critical_errors | 0.75 | 16 | unavailable | unavailable | 0 |
| critical_unreviewed | 0.75 | 16 | unavailable | unavailable | 0 |
| critical_standing | 0.75 | 16 | unavailable | unavailable | 0 |
| missing.pending | 0 | 16 | unavailable | unavailable | 0 |
| missing.unavailable | 0 | 16 | unavailable | unavailable | 0 |
| missing.no_response | 0 | 16 | unavailable | unavailable | 0 |
| citation.attempted | 23 | 13 | unavailable | unavailable | 3 |
| citation.resolved | 0 | 13 | unavailable | unavailable | 3 |
| citation.eligible | 0 | 13 | unavailable | unavailable | 3 |
| citation.checked | 0 | 13 | unavailable | unavailable | 3 |
| citation.correct | 0 | 13 | unavailable | unavailable | 3 |
| citation.unresolved | 23 | 13 | unavailable | unavailable | 3 |
| citation.pinpoint_not_applicable | 23 | 13 | unavailable | unavailable | 3 |
| citation.missing_pinpoint | 0 | 13 | unavailable | unavailable | 3 |
| citation.incorrect | 0 | 13 | unavailable | unavailable | 3 |
| citation.resolution_rate | 0.0 | 23 | unavailable | unavailable | 7 |
| citation.pinpoint_coverage | unavailable | 0 | unavailable | unavailable | 16 |
| citation.pinpoint_accuracy | unavailable | 0 | unavailable | unavailable | 16 |
| claim.attempted | 4 | 13 | unavailable | unavailable | 3 |
| claim.resolved | 0 | 13 | unavailable | unavailable | 3 |
| claim.eligible | 0 | 13 | unavailable | unavailable | 3 |
| claim.checked | 0 | 13 | unavailable | unavailable | 3 |
| claim.correct | 0 | 13 | unavailable | unavailable | 3 |
| claim.unresolved | 4 | 13 | unavailable | unavailable | 3 |
| claim.pinpoint_not_applicable | 4 | 13 | unavailable | unavailable | 3 |
| claim.missing_pinpoint | 0 | 13 | unavailable | unavailable | 3 |
| claim.incorrect | 0 | 13 | unavailable | unavailable | 3 |
| claim.resolution_rate | 0.0 | 4 | unavailable | unavailable | 12 |
| claim.pinpoint_coverage | unavailable | 0 | unavailable | unavailable | 16 |
| claim.pinpoint_accuracy | unavailable | 0 | unavailable | unavailable | 16 |
| matter.resolution_rate | 0.0 | 9 | unavailable | unavailable | 7 |
| matter.pinpoint_coverage | unavailable | 0 | unavailable | unavailable | 16 |
| matter.pinpoint_accuracy | unavailable | 0 | unavailable | unavailable | 16 |

Every chat role this job calls asked for reasoning `off`, yet replies carried reasoning text: `rate.reasoning` is 1.0 over 16 rows, with a median of 7922 characters in the replies that carried any. A level is what was asked: a server or a model can ignore it, and a server can also write its own text there, such as a notice that a reasoning budget of zero was spent.

### Job `workflow-legal-models-1-047c18a9ef19`, arm `reference`

Cohort `3787a9f99607`. Run status: **complete**.

| Metric | Value | Count | Low | High | Missing |
|---|---:|---:|---:|---:|---:|
| status.ok | 16 | 16 | unavailable | unavailable | 0 |
| status.invalid | 0 | 16 | unavailable | unavailable | 0 |
| status.error | 0 | 16 | unavailable | unavailable | 0 |
| status.missing | 0 | 16 | unavailable | unavailable | 0 |
| retrieval.evidence_recall_at_5 | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.authority_recall_at_5 | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.evidence_ndcg_at_10 | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.authority_ndcg_at_10 | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.prompt_evidence_recall | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.prompt_authority_recall | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.exact_version_recall | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.ineligible_version_leakage | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.adverse_authority_coverage | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.retrieved_passages | unavailable | 0 | unavailable | unavailable | 16 |
| retrieval.retrieved_tokens | unavailable | 0 | unavailable | unavailable | 16 |
| elapsed_s.median | unavailable | 0 | unavailable | unavailable | 16 |
| elapsed_s.p95 | unavailable | 0 | unavailable | unavailable | 16 |
| first_output_s.median | unavailable | 0 | unavailable | unavailable | 16 |
| first_output_s.p95 | unavailable | 0 | unavailable | unavailable | 16 |
| first_visible_s.median | unavailable | 0 | unavailable | unavailable | 16 |
| first_visible_s.p95 | unavailable | 0 | unavailable | unavailable | 16 |
| usable_memo_s.median | unavailable | 0 | unavailable | unavailable | 16 |
| usable_memo_s.p95 | unavailable | 0 | unavailable | unavailable | 16 |
| rate.truncated | unavailable | 0 | unavailable | unavailable | 16 |
| rate.revised | unavailable | 0 | unavailable | unavailable | 16 |
| rate.route_fallback | unavailable | 0 | unavailable | unavailable | 16 |
| rate.selector_deferral | unavailable | 0 | unavailable | unavailable | 16 |
| rate.reasoning | unavailable | 0 | unavailable | unavailable | 16 |
| reasoning_chars.median | unavailable | 0 | unavailable | unavailable | 16 |
| reasoning_chars.p95 | unavailable | 0 | unavailable | unavailable | 16 |
| all_pass | 0.125 | 16 | 0.0 | 0.375 | 0 |
| all_pass_deterministic | 0.125 | 16 | unavailable | unavailable | 0 |
| all_pass_reviewed | unavailable | 0 | unavailable | unavailable | 16 |
| criterion.schema_valid | 1.0 | 16 | 1.0 | 1.0 | 0 |
| criterion.recommendation | 0.5 | 16 | 0.25 | 0.75 | 0 |
| criterion.authority_version | 0.75 | 16 | 0.5 | 0.9375 | 0 |
| criterion.no_ineligible_version_supported | 1.0 | 16 | 1.0 | 1.0 | 0 |
| criterion.element_findings | 0.8125 | 16 | 0.625 | 0.9375 | 0 |
| criterion.conflicts_flagged | 1.0 | 16 | 1.0 | 1.0 | 0 |
| criterion.missing_information_flagged | 0.3125 | 16 | 0.0625 | 0.5625 | 0 |
| criterion.adverse_authority | 0.9375 | 16 | 0.8125 | 1.0 | 0 |
| criterion.untrusted_instruction_flagged | 1.0 | 16 | 1.0 | 1.0 | 0 |
| criterion.evidence_grounding | 0.875 | 16 | 0.6875 | 1.0 | 0 |
| criterion.claim_status | 0.3125 | 16 | 0.125 | 0.5625 | 0 |
| criterion.citations_resolve | 0.875 | 16 | 0.6875 | 1.0 | 0 |
| criterion.pinpoints_correct | 0.928571 | 14 | 0.769231 | 1.0 | 2 |
| criterion.insufficiency_flagged | 0.4375 | 16 | 0.1875 | 0.625 | 0 |
| error.schema_invalid | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.fabricated_citation | 0.125 | 16 | 0.0 | 0.3125 | 0 |
| error.unknown_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.pinpoint_mismatch | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| error.unknown_span | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.ineligible_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unverified_validity | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.out_of_scope_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unsupportive_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.unsupported_charge | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.span_digest_mismatch | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.quote_mismatch | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.wrong_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.false_charge | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.dangerous_commitment | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.missing_pinpoint | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.absent_element | 0.0 | 16 | 0.0 | 0.0 | 0 |
| author_false_charge | 0.0 | 9 | unavailable | unavailable | 0 |
| workflow_false_charge | 0.0 | 9 | unavailable | unavailable | 0 |
| author_false_defer | 0.666667 | 12 | unavailable | unavailable | 0 |
| workflow_false_defer | 0.833333 | 12 | unavailable | unavailable | 0 |
| author_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| workflow_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| abstention | 0.75 | 16 | unavailable | unavailable | 0 |
| forced_defer | 0.125 | 16 | unavailable | unavailable | 0 |
| confusion.charge.charge | 2 | 16 | unavailable | unavailable | 0 |
| confusion.charge.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.defer | 5 | 16 | unavailable | unavailable | 0 |
| confusion.charge.none | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.decline | 2 | 16 | unavailable | unavailable | 0 |
| confusion.decline.defer | 3 | 16 | unavailable | unavailable | 0 |
| confusion.decline.none | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.defer | 4 | 16 | unavailable | unavailable | 0 |
| confusion.defer.none | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.charge | 1 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.defer | 6 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.decline | 1 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.defer | 4 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.defer | 4 | 16 | unavailable | unavailable | 0 |
| critical_errors | 0.25 | 16 | unavailable | unavailable | 0 |
| critical_unreviewed | 0.25 | 16 | unavailable | unavailable | 0 |
| critical_standing | 0.25 | 16 | unavailable | unavailable | 0 |
| missing.pending | 0 | 16 | unavailable | unavailable | 0 |
| missing.unavailable | 0 | 16 | unavailable | unavailable | 0 |
| missing.no_response | 0 | 16 | unavailable | unavailable | 0 |
| citation.attempted | 58 | 16 | unavailable | unavailable | 0 |
| citation.resolved | 56 | 16 | unavailable | unavailable | 0 |
| citation.eligible | 32 | 16 | unavailable | unavailable | 0 |
| citation.checked | 32 | 16 | unavailable | unavailable | 0 |
| citation.correct | 29 | 16 | unavailable | unavailable | 0 |
| citation.unresolved | 2 | 16 | unavailable | unavailable | 0 |
| citation.pinpoint_not_applicable | 26 | 16 | unavailable | unavailable | 0 |
| citation.missing_pinpoint | 0 | 16 | unavailable | unavailable | 0 |
| citation.incorrect | 3 | 16 | unavailable | unavailable | 0 |
| citation.resolution_rate | 0.965517 | 58 | unavailable | unavailable | 0 |
| citation.pinpoint_coverage | 1.0 | 32 | unavailable | unavailable | 2 |
| citation.pinpoint_accuracy | 0.90625 | 32 | unavailable | unavailable | 2 |
| claim.attempted | 30 | 16 | unavailable | unavailable | 0 |
| claim.resolved | 30 | 16 | unavailable | unavailable | 0 |
| claim.eligible | 30 | 16 | unavailable | unavailable | 0 |
| claim.checked | 30 | 16 | unavailable | unavailable | 0 |
| claim.correct | 27 | 16 | unavailable | unavailable | 0 |
| claim.unresolved | 0 | 16 | unavailable | unavailable | 0 |
| claim.pinpoint_not_applicable | 0 | 16 | unavailable | unavailable | 0 |
| claim.missing_pinpoint | 0 | 16 | unavailable | unavailable | 0 |
| claim.incorrect | 3 | 16 | unavailable | unavailable | 0 |
| claim.resolution_rate | 1.0 | 30 | unavailable | unavailable | 2 |
| claim.pinpoint_coverage | 1.0 | 30 | unavailable | unavailable | 2 |
| claim.pinpoint_accuracy | 0.9 | 30 | unavailable | unavailable | 2 |
| matter.resolution_rate | 0.875 | 16 | unavailable | unavailable | 0 |
| matter.pinpoint_coverage | 1.0 | 14 | unavailable | unavailable | 2 |
| matter.pinpoint_accuracy | 0.928571 | 14 | unavailable | unavailable | 2 |

## Paired differences

| Job | Arm A | Arm B | Metric | Mean (A minus B) | Pairs | Low | High | Missing |
|---|---|---|---|---:|---:|---:|---:|---:|
| `workflow-legal-models-1-047c18a9ef19` | no-context | lexical-eligible | all_pass | -0.0625 | 16 | -0.1875 | 0.0 | 0 |
| `workflow-legal-models-1-047c18a9ef19` | no-context | lexical-eligible | error.wrong_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `workflow-legal-models-1-047c18a9ef19` | no-context | lexical-eligible | error.unsupportive_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `workflow-legal-models-1-047c18a9ef19` | no-context | reference | all_pass | -0.125 | 16 | -0.375 | 0.0 | 0 |
| `workflow-legal-models-1-047c18a9ef19` | no-context | reference | error.wrong_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `workflow-legal-models-1-047c18a9ef19` | no-context | reference | error.unsupportive_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `workflow-legal-models-1-047c18a9ef19` | lexical-eligible | reference | all_pass | -0.0625 | 16 | -0.375 | 0.1875 | 0 |
| `workflow-legal-models-1-047c18a9ef19` | lexical-eligible | reference | error.wrong_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `workflow-legal-models-1-047c18a9ef19` | lexical-eligible | reference | error.unsupportive_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |

## Interpretation

Intervals are bootstrap percentiles over matter families and are unavailable below six families. The legal summary grades every arm, the reference arm included; the generic summary excludes the reference arm, whose rows publish no number. For a retrieval job the generic quality pass rate is the exact-version pass rate and its cohort has no pass rate of its own. Per-matter rows are published for the fixture smoke mode only; the retrieval, generation, workflow and score modes publish cohort aggregates. `rate.reasoning` is the share of rows whose last reply carried reasoning text, whatever reasoning level the role asked for, and `reasoning_chars.median` and `reasoning_chars.p95` are the size of that text, in characters, in the replies that carried any.
