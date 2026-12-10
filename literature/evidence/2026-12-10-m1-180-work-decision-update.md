# Milestone 1 — 180-work documentary audit and bounded comparison decision update

Date: 2026-12-10 JST. Milestone ID: 1 (open). Starting revision `9c2ce6337fce6c3ba578fd1890e3667cc7f17949`. Additional expenditure JPY 0. Follow-up to the [167-work audit](2026-12-08-m1-incremental-exit-audit.md), [decision brief](../research_gaps/2026-12-07-m1-exit-and-h3-public-protocol-decision.md) and [fixed-version handoff](2026-12-10-rq3-minimal-fixed-version-handoff.md). This is a documentary audit and prioritization aid for human review, not an approved milestone closure, scientific protocol, adopted baseline or result.

## Incremental documentary audit

Recomputed from the immutable start index using JavaScript: 180 rows; 180 unique IDs; 180 normalized titles (NFKC, lowercase, replace nonletters/non-digits with spaces, trim); 144 nonempty and distinct case-normalized DOI strings; 36 without DOI; all 180 have source URLs; 87 distinct current evidence paths. Depth labels: 140 full_text_relevant_sections and 40 preprint_full_text_relevant_sections_published_metadata. Zero independent-reproduction flags. Directory listings contain all 180 indexed note paths and all 87 referenced evidence paths. These are index and path observations, not fresh independent verification of all paper identities, DOI resolutions, relevance, method extraction, or repository integrity checker execution.

The earlier audit covered the 76 evidence files for 167 works. Retrieved the 11 additional current evidence files below and inspected their documented search/selection passages. Each contains search expressions and inclusion/selection and deduplication information; previous source access depths and limitations remain as recorded. No new external search or primary-source reinspection in this iteration. No reconstructed total search-hit/exclusion denominator. Do not describe this targeted review as an exhaustive systematic review.

| Additional evidence file | New IDs since 167 | Primary use in this decision update |
| --- | --- | --- |
| [Endpoint retirement reasons](2026-12-09-endpoint-retirement-reasons.md) | P168–P169 | Cross-cutting lifecycle and support; not causal PC substitution evidence |
| [PC replacement risk sets](2026-12-09-pc-replacement-risk-set.md) | P170 | Cross-cutting ownership/lifetime model; not PDC adoption data |
| [Trusted mobile I/O](2026-12-09-trusted-mobile-io-lifecycle.md) | P171 | Cross-cutting trusted endpoint design; host trust remains |
| [Trusted display](2026-12-09-trusted-display-action-binding.md) | P172 | Cross-cutting UI/approval binding; TCB assumptions remain |
| [Lease and session boundaries](2026-12-09-lease-clock-session-boundaries.md) | P173–P174 | RQ2/RQ3 authority transition, conditional timing assumptions |
| [Multi-service compensation](2026-12-09-multi-service-compensation-boundaries.md) | P175 | RQ2/RQ3 partial effects and compensation, not measured migration |
| [Migration endpoints](2026-12-10-rq2-migration-continuation-endpoints.md) | P176 | RQ2 optimized VM comparator; resume is not source retirement |
| [Checkpoint state exclusion](2026-12-10-rq2-checkpoint-state-exclusion.md) | P177 | RQ2 app-specific checkpoint comparator; omitted-state cost |
| [Dependency-validated replay](2026-12-10-rq2-dependency-validated-replay.md) | P178 | RQ2 dependency-aware replay; graph-startup results not recovery metrics |
| [Cache result binding](2026-12-10-rq2-cache-result-binding.md) | P179 | RQ2/RQ3 provenance, not semantic correctness or availability |
| [Provenance freshness](2026-12-10-rq2-provenance-freshness.md) | P180 | RQ2/RQ3 freshness, not current authority during disconnection |

Eight of the 13 additions are assigned to RQ2/RQ3 system or semantic support and five to cross-cutting feasibility. The earlier 167-work audit gave an illustrative conservative count of 117 (94 earlier primary-RQ navigation allocations + 23 system/semantic additions); extending that illustrative count by 8 yields 125. This is a sensitivity illustration based on analyst-selected categories, not an alternate acceptance rule, uniform systematic reclassification, or 125 independently certified papers. Documentary coverage now extends to all 87 current evidence paths by combining the historical 76-file audit and these 11 inspected records.

## Comparison decision: keep three distinct workload contracts

Prior work now gives strong competing explanations for each individual mechanism. Do not combine all optional cases into the first public fixture or substitute an easy negative control for an established comparator. Use the already proposed M0–M2 RQ3 document fixture unchanged pending approval. The following decision map separates what the evidence can inform from what each later protocol would have to demonstrate.

| Workload contract | Existing comparator families (not selected) | Outcome and counterevidence |
| --- | --- | --- |
| Fixed-version single-writer document (RQ3, first public exploration candidate) | Remote-only negative control R0; established local-first L0 | Exact expected text from carried C alone after effective B/R loss; M2 additionally exercises offline continuation. Charge setup/custody/restore. If ordinary L0 suffices, no candidate for this narrow claim. Do not require external effects or change the fixed version/origin. |
| Deterministic file-producing computation (RQ2, separate later protocol candidate) | Optimized pre/post-copy VM, application checkpoint/rebind, dependency-aware workflow replay; authenticated cache provenance where the trust contract requires it | Same independently checked output and useful continuation; include preparation, reconstruction and source-dependency end. Distinguish intact output bytes from correct execution. If an established task-level or optimized VM alternative matches or exceeds total recovery performance, a new PDC method is not justified by this comparison. |
| Workflow with an authoritative external effect (RQ2/RQ3, separate later extension) | Durable workflow/receipts, endpoint deduplication and fencing, scoped authority, saga/compensation as applicable | Preserve a permitted local intent without treating it as committed externally. Verify actual outcome/unknowns and authority on reconnection, under declared endpoint contracts. Historical signature or authentic stale metadata cannot establish current authorization. Equivalent existing composition is counterevidence to novelty. |

The first workload deliberately excludes external authority and arbitrary computation. Its success cannot validate the other two. A later file task must fix semantics and dependency versions and distinguish planned handoff from unplanned source loss; compare cold and matched warm preparation separately and record failures without conditioning on successful transfer. Do not merge three incompatible task contracts into one pooled completion rate. No new experimental cells, thresholds, effect sizes, sample size, licenses or baseline changes are adopted here. No claim that these workload categories or mechanisms are novel.

## Human decision material

The 100-work screening target is surpassed, and documentary search/selection coverage is traceable. Milestone 1 still requires verified relevance under the existing criterion; a count alone is insufficient. Recommend a human closure review against the existing milestone and prior decision brief rather than indefinite collection. Retain the limitations of purposive search, 40 manuscript-plus-publication-metadata depth labels, unresolved identity/version and peer-review details, heterogeneous study types, and no independent replication. If closure is not accepted, specify a bounded relevance/method verification tranche. Continue the already proposed minimal RQ3 fixture only after protocol/comparator/license approval, dependency clearance and real application-capable isolation. Do not expand M0–M2 in response to the later RQ2/RQ3 authority literature. H1 remains in scope and untested.

Local Git DNS resolution failed (exit 128); no checkout in /mnt/data; Python 3.13.5 and bwrap absent from PATH. Repository checker not executed; run_checks.py not applicable to documentation-only changes. No new sandbox preflight, candidate execution, package install, scientific experiment, formal proof, independent reproduction, promotion, protected-path or index edits, holdout access, paid API or cloud provisioning. Historical sandbox failure and missing independent evaluator/holdout controls remain unchanged. No workflow invoked. Additional expenditure JPY 0.
