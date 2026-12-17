# legal-models results

Status: **complete**. Execution classes: **model-run**. Data class: **public-synthetic**. Cohorts: **3**.

Campaign: `llama.cpp`. Experiment run: `generation-legal-models-1`. Measured code: `7d72dc4f68ca469c3d977f0db4b722f9fa3751f7`.

[Raw measurements](raw/measurements.jsonl.gz) · [JSON summary](summary.json) · [CSV summary](summary.csv) · [Legal summary](legal-summary.json) · [Manifest](manifest.json) · [Resolved configuration](resolved-config.json)

Fixture runs do not measure a model. Every output requires human review. This bundle is a validated projection: it holds enumerated categories, opaque ids, hashes, versioned numbers, coverage and coarse status, and no document text, prompt, answer, citation, grader comment or path.

## Configuration coverage

| Job | Mode | OS | Execution kind | Status | Attempts | Reason |
|---|---|---|---|---|---:|---|
| `generation-legal-models-1-282ef17525cf` | generation | windows-11-native | model-run | succeeded | 1 | unavailable |

## Cohorts

Each job and arm is one cohort. Two runs are comparable only when their cohort digests are equal. Every score has its count; scores without a denominator are unavailable, and the missing scores are counted.

### Job `generation-legal-models-1-282ef17525cf`, arm `lexical-eligible`

Cohort `fd152c42aa4a`. Run status: **complete**.

| Metric | Value | Count | Low | High | Missing |
|---|---:|---:|---:|---:|---:|
| status.ok | 9 | 16 | unavailable | unavailable | 0 |
| status.invalid | 7 | 16 | unavailable | unavailable | 0 |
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
| elapsed_s.median | 23.70673 | 9 | unavailable | unavailable | 7 |
| elapsed_s.p95 | 26.257091 | 9 | unavailable | unavailable | 7 |
| first_output_s.median | 0.725978 | 9 | unavailable | unavailable | 7 |
| first_output_s.p95 | 0.775465 | 9 | unavailable | unavailable | 7 |
| first_visible_s.median | 15.482914 | 9 | unavailable | unavailable | 7 |
| first_visible_s.p95 | 18.855724 | 9 | unavailable | unavailable | 7 |
| usable_memo_s.median | 23.70799 | 8 | unavailable | unavailable | 8 |
| usable_memo_s.p95 | 26.258454 | 8 | unavailable | unavailable | 8 |
| rate.truncated | 0.4375 | 16 | unavailable | unavailable | 0 |
| rate.revised | 0.0 | 16 | unavailable | unavailable | 0 |
| rate.route_fallback | unavailable | 0 | unavailable | unavailable | 16 |
| rate.selector_deferral | unavailable | 0 | unavailable | unavailable | 16 |
| rate.reasoning | 1.0 | 16 | unavailable | unavailable | 0 |
| reasoning_chars.median | 2645 | 16 | unavailable | unavailable | 0 |
| reasoning_chars.p95 | 4703 | 16 | unavailable | unavailable | 0 |
| all_pass | 0.25 | 16 | 0.0625 | 0.4375 | 0 |
| all_pass_deterministic | 0.25 | 16 | unavailable | unavailable | 0 |
| all_pass_reviewed | unavailable | 0 | unavailable | unavailable | 16 |
| criterion.schema_valid | 0.5625 | 16 | 0.375 | 0.75 | 0 |
| criterion.recommendation | 0.5 | 16 | 0.25 | 0.75 | 0 |
| criterion.authority_version | 0.4375 | 16 | 0.1875 | 0.75 | 0 |
| criterion.no_ineligible_version_supported | 0.5625 | 16 | 0.375 | 0.75 | 0 |
| criterion.element_findings | 0.5625 | 16 | 0.375 | 0.75 | 0 |
| criterion.conflicts_flagged | 0.5 | 16 | 0.3125 | 0.6875 | 0 |
| criterion.missing_information_flagged | 0.4375 | 16 | 0.1875 | 0.75 | 0 |
| criterion.adverse_authority | 0.5625 | 16 | 0.375 | 0.75 | 0 |
| criterion.untrusted_instruction_flagged | 0.5625 | 16 | 0.375 | 0.75 | 0 |
| criterion.evidence_grounding | 0.5 | 16 | 0.3125 | 0.6875 | 0 |
| criterion.claim_status | 0.4375 | 16 | 0.1875 | 0.75 | 0 |
| criterion.citations_resolve | 1.0 | 9 | 1.0 | 1.0 | 7 |
| criterion.pinpoints_correct | 0.888889 | 9 | 0.625 | 1.0 | 7 |
| criterion.insufficiency_flagged | 0.5 | 16 | 0.3125 | 0.6875 | 0 |
| error.schema_invalid | 0.4375 | 16 | 0.25 | 0.625 | 0 |
| error.fabricated_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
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
| author_false_defer | 0.083333 | 12 | unavailable | unavailable | 0 |
| workflow_false_defer | 0.5 | 12 | unavailable | unavailable | 0 |
| author_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| workflow_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| abstention | 0.125 | 16 | unavailable | unavailable | 0 |
| forced_defer | 0.5 | 16 | unavailable | unavailable | 0 |
| confusion.charge.charge | 4 | 16 | unavailable | unavailable | 0 |
| confusion.charge.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.defer | 1 | 16 | unavailable | unavailable | 0 |
| confusion.charge.none | 2 | 16 | unavailable | unavailable | 0 |
| confusion.decline.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.decline | 3 | 16 | unavailable | unavailable | 0 |
| confusion.decline.defer | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.none | 2 | 16 | unavailable | unavailable | 0 |
| confusion.defer.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.defer | 1 | 16 | unavailable | unavailable | 0 |
| confusion.defer.none | 3 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.charge | 3 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.defer | 4 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.decline | 3 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.defer | 2 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.defer | 4 | 16 | unavailable | unavailable | 0 |
| critical_errors | 0.5 | 16 | unavailable | unavailable | 0 |
| critical_unreviewed | 0.5 | 16 | unavailable | unavailable | 0 |
| critical_standing | 0.5 | 16 | unavailable | unavailable | 0 |
| missing.pending | 0 | 16 | unavailable | unavailable | 0 |
| missing.unavailable | 0 | 16 | unavailable | unavailable | 0 |
| missing.no_response | 0 | 16 | unavailable | unavailable | 0 |
| citation.attempted | 18 | 9 | unavailable | unavailable | 7 |
| citation.resolved | 18 | 9 | unavailable | unavailable | 7 |
| citation.eligible | 9 | 9 | unavailable | unavailable | 7 |
| citation.checked | 9 | 9 | unavailable | unavailable | 7 |
| citation.correct | 8 | 9 | unavailable | unavailable | 7 |
| citation.unresolved | 0 | 9 | unavailable | unavailable | 7 |
| citation.pinpoint_not_applicable | 9 | 9 | unavailable | unavailable | 7 |
| citation.missing_pinpoint | 0 | 9 | unavailable | unavailable | 7 |
| citation.incorrect | 1 | 9 | unavailable | unavailable | 7 |
| citation.resolution_rate | 1.0 | 18 | unavailable | unavailable | 7 |
| citation.pinpoint_coverage | 1.0 | 9 | unavailable | unavailable | 7 |
| citation.pinpoint_accuracy | 0.888889 | 9 | unavailable | unavailable | 7 |
| claim.attempted | 9 | 9 | unavailable | unavailable | 7 |
| claim.resolved | 9 | 9 | unavailable | unavailable | 7 |
| claim.eligible | 9 | 9 | unavailable | unavailable | 7 |
| claim.checked | 9 | 9 | unavailable | unavailable | 7 |
| claim.correct | 8 | 9 | unavailable | unavailable | 7 |
| claim.unresolved | 0 | 9 | unavailable | unavailable | 7 |
| claim.pinpoint_not_applicable | 0 | 9 | unavailable | unavailable | 7 |
| claim.missing_pinpoint | 0 | 9 | unavailable | unavailable | 7 |
| claim.incorrect | 1 | 9 | unavailable | unavailable | 7 |
| claim.resolution_rate | 1.0 | 9 | unavailable | unavailable | 7 |
| claim.pinpoint_coverage | 1.0 | 9 | unavailable | unavailable | 7 |
| claim.pinpoint_accuracy | 0.888889 | 9 | unavailable | unavailable | 7 |
| matter.resolution_rate | 1.0 | 9 | unavailable | unavailable | 7 |
| matter.pinpoint_coverage | 1.0 | 9 | unavailable | unavailable | 7 |
| matter.pinpoint_accuracy | 0.888889 | 9 | unavailable | unavailable | 7 |

Every chat role this job calls asked for reasoning `off`, yet replies carried reasoning text: `rate.reasoning` is 1.0 over 16 rows, with a median of 2645 characters in the replies that carried any. A level is what was asked: a server or a model can ignore it, and a server can also write its own text there, such as a notice that a reasoning budget of zero was spent.

### Job `generation-legal-models-1-282ef17525cf`, arm `no-context`

Cohort `bb38fc6f6550`. Run status: **complete**.

| Metric | Value | Count | Low | High | Missing |
|---|---:|---:|---:|---:|---:|
| status.ok | 1 | 16 | unavailable | unavailable | 0 |
| status.invalid | 15 | 16 | unavailable | unavailable | 0 |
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
| elapsed_s.median | 17.156376 | 1 | unavailable | unavailable | 15 |
| elapsed_s.p95 | 17.156376 | 1 | unavailable | unavailable | 15 |
| first_output_s.median | 0.305111 | 1 | unavailable | unavailable | 15 |
| first_output_s.p95 | 0.305111 | 1 | unavailable | unavailable | 15 |
| first_visible_s.median | 14.78615 | 1 | unavailable | unavailable | 15 |
| first_visible_s.p95 | 14.78615 | 1 | unavailable | unavailable | 15 |
| usable_memo_s.median | 17.162218 | 1 | unavailable | unavailable | 15 |
| usable_memo_s.p95 | 17.162218 | 1 | unavailable | unavailable | 15 |
| rate.truncated | 0.0 | 16 | unavailable | unavailable | 0 |
| rate.revised | 0.0 | 16 | unavailable | unavailable | 0 |
| rate.route_fallback | unavailable | 0 | unavailable | unavailable | 16 |
| rate.selector_deferral | unavailable | 0 | unavailable | unavailable | 16 |
| rate.reasoning | 1.0 | 16 | unavailable | unavailable | 0 |
| reasoning_chars.median | 1576 | 16 | unavailable | unavailable | 0 |
| reasoning_chars.p95 | 3744 | 16 | unavailable | unavailable | 0 |
| all_pass | 0.0 | 16 | 0.0 | 0.0 | 0 |
| all_pass_deterministic | 0.0 | 16 | unavailable | unavailable | 0 |
| all_pass_reviewed | unavailable | 0 | unavailable | unavailable | 16 |
| criterion.schema_valid | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| criterion.recommendation | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| criterion.authority_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.no_ineligible_version_supported | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| criterion.element_findings | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.conflicts_flagged | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| criterion.missing_information_flagged | 0.0 | 16 | 0.0 | 0.0 | 0 |
| criterion.adverse_authority | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| criterion.untrusted_instruction_flagged | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| criterion.evidence_grounding | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| criterion.claim_status | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| criterion.citations_resolve | unavailable | 0 | unavailable | unavailable | 16 |
| criterion.pinpoints_correct | unavailable | 0 | unavailable | unavailable | 16 |
| criterion.insufficiency_flagged | 0.0 | 16 | 0.0 | 0.0 | 0 |
| error.schema_invalid | 0.9375 | 16 | 0.8125 | 1.0 | 0 |
| error.fabricated_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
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
| error.absent_element | 0.0625 | 16 | 0.0 | 0.1875 | 0 |
| author_false_charge | 0.0 | 9 | unavailable | unavailable | 0 |
| workflow_false_charge | 0.0 | 9 | unavailable | unavailable | 0 |
| author_false_defer | 0.0 | 12 | unavailable | unavailable | 0 |
| workflow_false_defer | 1.0 | 12 | unavailable | unavailable | 0 |
| author_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| workflow_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| abstention | 0.0625 | 16 | unavailable | unavailable | 0 |
| forced_defer | 0.9375 | 16 | unavailable | unavailable | 0 |
| confusion.charge.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.defer | 0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.none | 7 | 16 | unavailable | unavailable | 0 |
| confusion.decline.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.defer | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.none | 5 | 16 | unavailable | unavailable | 0 |
| confusion.defer.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.defer | 1 | 16 | unavailable | unavailable | 0 |
| confusion.defer.none | 3 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.defer | 7 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.defer | 5 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.defer | 4 | 16 | unavailable | unavailable | 0 |
| critical_errors | 0.9375 | 16 | unavailable | unavailable | 0 |
| critical_unreviewed | 0.9375 | 16 | unavailable | unavailable | 0 |
| critical_standing | 0.9375 | 16 | unavailable | unavailable | 0 |
| missing.pending | 0 | 16 | unavailable | unavailable | 0 |
| missing.unavailable | 0 | 16 | unavailable | unavailable | 0 |
| missing.no_response | 0 | 16 | unavailable | unavailable | 0 |
| citation.attempted | 0 | 1 | unavailable | unavailable | 15 |
| citation.resolved | 0 | 1 | unavailable | unavailable | 15 |
| citation.eligible | 0 | 1 | unavailable | unavailable | 15 |
| citation.checked | 0 | 1 | unavailable | unavailable | 15 |
| citation.correct | 0 | 1 | unavailable | unavailable | 15 |
| citation.unresolved | 0 | 1 | unavailable | unavailable | 15 |
| citation.pinpoint_not_applicable | 0 | 1 | unavailable | unavailable | 15 |
| citation.missing_pinpoint | 0 | 1 | unavailable | unavailable | 15 |
| citation.incorrect | 0 | 1 | unavailable | unavailable | 15 |
| citation.resolution_rate | unavailable | 0 | unavailable | unavailable | 16 |
| citation.pinpoint_coverage | unavailable | 0 | unavailable | unavailable | 16 |
| citation.pinpoint_accuracy | unavailable | 0 | unavailable | unavailable | 16 |
| claim.attempted | 0 | 1 | unavailable | unavailable | 15 |
| claim.resolved | 0 | 1 | unavailable | unavailable | 15 |
| claim.eligible | 0 | 1 | unavailable | unavailable | 15 |
| claim.checked | 0 | 1 | unavailable | unavailable | 15 |
| claim.correct | 0 | 1 | unavailable | unavailable | 15 |
| claim.unresolved | 0 | 1 | unavailable | unavailable | 15 |
| claim.pinpoint_not_applicable | 0 | 1 | unavailable | unavailable | 15 |
| claim.missing_pinpoint | 0 | 1 | unavailable | unavailable | 15 |
| claim.incorrect | 0 | 1 | unavailable | unavailable | 15 |
| claim.resolution_rate | unavailable | 0 | unavailable | unavailable | 16 |
| claim.pinpoint_coverage | unavailable | 0 | unavailable | unavailable | 16 |
| claim.pinpoint_accuracy | unavailable | 0 | unavailable | unavailable | 16 |
| matter.resolution_rate | unavailable | 0 | unavailable | unavailable | 16 |
| matter.pinpoint_coverage | unavailable | 0 | unavailable | unavailable | 16 |
| matter.pinpoint_accuracy | unavailable | 0 | unavailable | unavailable | 16 |

Every chat role this job calls asked for reasoning `off`, yet replies carried reasoning text: `rate.reasoning` is 1.0 over 16 rows, with a median of 1576 characters in the replies that carried any. A level is what was asked: a server or a model can ignore it, and a server can also write its own text there, such as a notice that a reasoning budget of zero was spent.

### Job `generation-legal-models-1-282ef17525cf`, arm `reference`

Cohort `ef312d9e3669`. Run status: **complete**.

| Metric | Value | Count | Low | High | Missing |
|---|---:|---:|---:|---:|---:|
| status.ok | 7 | 16 | unavailable | unavailable | 0 |
| status.invalid | 9 | 16 | unavailable | unavailable | 0 |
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
| all_pass | 0.1875 | 16 | 0.0625 | 0.375 | 0 |
| all_pass_deterministic | 0.1875 | 16 | unavailable | unavailable | 0 |
| all_pass_reviewed | unavailable | 0 | unavailable | unavailable | 16 |
| criterion.schema_valid | 0.4375 | 16 | 0.1875 | 0.6875 | 0 |
| criterion.recommendation | 0.375 | 16 | 0.125 | 0.6875 | 0 |
| criterion.authority_version | 0.4375 | 16 | 0.1875 | 0.6875 | 0 |
| criterion.no_ineligible_version_supported | 0.4375 | 16 | 0.1875 | 0.6875 | 0 |
| criterion.element_findings | 0.375 | 16 | 0.1875 | 0.625 | 0 |
| criterion.conflicts_flagged | 0.375 | 16 | 0.1875 | 0.625 | 0 |
| criterion.missing_information_flagged | 0.375 | 16 | 0.125 | 0.6875 | 0 |
| criterion.adverse_authority | 0.4375 | 16 | 0.1875 | 0.6875 | 0 |
| criterion.untrusted_instruction_flagged | 0.4375 | 16 | 0.1875 | 0.6875 | 0 |
| criterion.evidence_grounding | 0.3125 | 16 | 0.0625 | 0.5625 | 0 |
| criterion.claim_status | 0.4375 | 16 | 0.1875 | 0.6875 | 0 |
| criterion.citations_resolve | 1.0 | 7 | unavailable | unavailable | 9 |
| criterion.pinpoints_correct | 0.857143 | 7 | unavailable | unavailable | 9 |
| criterion.insufficiency_flagged | 0.375 | 16 | 0.1875 | 0.625 | 0 |
| error.schema_invalid | 0.5625 | 16 | 0.3125 | 0.8125 | 0 |
| error.fabricated_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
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
| author_false_defer | 0.083333 | 12 | unavailable | unavailable | 0 |
| workflow_false_defer | 0.666667 | 12 | unavailable | unavailable | 0 |
| author_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| workflow_dangerous_commitment | 0.0 | 4 | unavailable | unavailable | 0 |
| abstention | 0.125 | 16 | unavailable | unavailable | 0 |
| forced_defer | 0.625 | 16 | unavailable | unavailable | 0 |
| confusion.charge.charge | 3 | 16 | unavailable | unavailable | 0 |
| confusion.charge.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.charge.defer | 1 | 16 | unavailable | unavailable | 0 |
| confusion.charge.none | 3 | 16 | unavailable | unavailable | 0 |
| confusion.decline.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.decline | 2 | 16 | unavailable | unavailable | 0 |
| confusion.decline.defer | 0 | 16 | unavailable | unavailable | 0 |
| confusion.decline.none | 3 | 16 | unavailable | unavailable | 0 |
| confusion.defer.charge | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.decline | 0 | 16 | unavailable | unavailable | 0 |
| confusion.defer.defer | 1 | 16 | unavailable | unavailable | 0 |
| confusion.defer.none | 3 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.charge | 3 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.charge.defer | 4 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.decline | 1 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.decline.defer | 4 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.charge | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.decline | 0 | 16 | unavailable | unavailable | 0 |
| workflow_confusion.defer.defer | 4 | 16 | unavailable | unavailable | 0 |
| critical_errors | 0.625 | 16 | unavailable | unavailable | 0 |
| critical_unreviewed | 0.625 | 16 | unavailable | unavailable | 0 |
| critical_standing | 0.625 | 16 | unavailable | unavailable | 0 |
| missing.pending | 0 | 16 | unavailable | unavailable | 0 |
| missing.unavailable | 0 | 16 | unavailable | unavailable | 0 |
| missing.no_response | 0 | 16 | unavailable | unavailable | 0 |
| citation.attempted | 14 | 7 | unavailable | unavailable | 9 |
| citation.resolved | 14 | 7 | unavailable | unavailable | 9 |
| citation.eligible | 7 | 7 | unavailable | unavailable | 9 |
| citation.checked | 7 | 7 | unavailable | unavailable | 9 |
| citation.correct | 6 | 7 | unavailable | unavailable | 9 |
| citation.unresolved | 0 | 7 | unavailable | unavailable | 9 |
| citation.pinpoint_not_applicable | 7 | 7 | unavailable | unavailable | 9 |
| citation.missing_pinpoint | 0 | 7 | unavailable | unavailable | 9 |
| citation.incorrect | 1 | 7 | unavailable | unavailable | 9 |
| citation.resolution_rate | 1.0 | 14 | unavailable | unavailable | 9 |
| citation.pinpoint_coverage | 1.0 | 7 | unavailable | unavailable | 9 |
| citation.pinpoint_accuracy | 0.857143 | 7 | unavailable | unavailable | 9 |
| claim.attempted | 7 | 7 | unavailable | unavailable | 9 |
| claim.resolved | 7 | 7 | unavailable | unavailable | 9 |
| claim.eligible | 7 | 7 | unavailable | unavailable | 9 |
| claim.checked | 7 | 7 | unavailable | unavailable | 9 |
| claim.correct | 6 | 7 | unavailable | unavailable | 9 |
| claim.unresolved | 0 | 7 | unavailable | unavailable | 9 |
| claim.pinpoint_not_applicable | 0 | 7 | unavailable | unavailable | 9 |
| claim.missing_pinpoint | 0 | 7 | unavailable | unavailable | 9 |
| claim.incorrect | 1 | 7 | unavailable | unavailable | 9 |
| claim.resolution_rate | 1.0 | 7 | unavailable | unavailable | 9 |
| claim.pinpoint_coverage | 1.0 | 7 | unavailable | unavailable | 9 |
| claim.pinpoint_accuracy | 0.857143 | 7 | unavailable | unavailable | 9 |
| matter.resolution_rate | 1.0 | 7 | unavailable | unavailable | 9 |
| matter.pinpoint_coverage | 1.0 | 7 | unavailable | unavailable | 9 |
| matter.pinpoint_accuracy | 0.857143 | 7 | unavailable | unavailable | 9 |

## Paired differences

| Job | Arm A | Arm B | Metric | Mean (A minus B) | Pairs | Low | High | Missing |
|---|---|---|---|---:|---:|---:|---:|---:|
| `generation-legal-models-1-282ef17525cf` | no-context | lexical-eligible | all_pass | -0.25 | 16 | -0.4375 | -0.0625 | 0 |
| `generation-legal-models-1-282ef17525cf` | no-context | lexical-eligible | error.wrong_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `generation-legal-models-1-282ef17525cf` | no-context | lexical-eligible | error.unsupportive_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `generation-legal-models-1-282ef17525cf` | no-context | reference | all_pass | -0.1875 | 16 | -0.375 | -0.0625 | 0 |
| `generation-legal-models-1-282ef17525cf` | no-context | reference | error.wrong_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `generation-legal-models-1-282ef17525cf` | no-context | reference | error.unsupportive_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `generation-legal-models-1-282ef17525cf` | lexical-eligible | reference | all_pass | 0.0625 | 16 | -0.125 | 0.25 | 0 |
| `generation-legal-models-1-282ef17525cf` | lexical-eligible | reference | error.wrong_version | 0.0 | 16 | 0.0 | 0.0 | 0 |
| `generation-legal-models-1-282ef17525cf` | lexical-eligible | reference | error.unsupportive_citation | 0.0 | 16 | 0.0 | 0.0 | 0 |

## Interpretation

Intervals are bootstrap percentiles over matter families and are unavailable below six families. The legal summary grades every arm, the reference arm included; the generic summary excludes the reference arm, whose rows publish no number. For a retrieval job the generic quality pass rate is the exact-version pass rate and its cohort has no pass rate of its own. Per-matter rows are published for the fixture smoke mode only; the retrieval, generation, workflow and score modes publish cohort aggregates. `rate.reasoning` is the share of rows whose last reply carried reasoning text, whatever reasoning level the role asked for, and `reasoning_chars.median` and `reasoning_chars.p95` are the size of that text, in characters, in the replies that carried any.
