# Milestone 1 delta audit and bounded external-effect comparison

Date: 2026-12-09 JST. Milestone ID: 1 (open). Start: `8323ad6055e561711eea180a7df3f9e1110376ea`. Routine documentary synthesis extending the [December 8 audit](2026-12-08-m1-incremental-exit-audit.md) and [existing document-only decision brief](../research_gaps/2026-12-07-m1-exit-and-h3-public-protocol-decision.md), not a new protocol, comparator adoption, or milestone transition.

## Incremental evidence for human closure review

Parsed the immutable canonical index: 175 rows, 175 distinct IDs and NFKC/case/punctuation-normalized titles, 141 distinct nonempty DOI strings, 34 missing DOI values, 82 distinct evidence paths, every row with a note path, evidence path and source URLs. Recorded depth: 137 published relevant-section and 38 author-manuscript relevant-section plus published-metadata labels. No fresh all-paper methodological/identity certification; exact field uniqueness does not exclude alternate-title/DOI versions or related study families.

The previous audit reported 167 works and 76 evidence paths. Retrieved all six additional evidence files for P168–P175 at the start revision and inspected their search and inclusion passages:

- [P168–169 endpoint retirement](2026-12-09-endpoint-retirement-reasons.md)
- [P170 replacement risk set](2026-12-09-pc-replacement-risk-set.md)
- [P171 trusted mobile I/O](2026-12-09-trusted-mobile-io-lifecycle.md)
- [P172 trusted display](2026-12-09-trusted-display-action-binding.md)
- [P173–174 leases/session expiry](2026-12-09-lease-clock-session-boundaries.md)
- [P175 compensation](2026-12-09-multi-service-compensation-boundaries.md)

All six record targeted retrieval strings, inclusion rules and duplicate/version handling. The earlier 76-path audit is historical evidence, not repeated. The current pass did not open every individual card or original of the eight added works, reconstruct total search hits or exclusions, certify relevance independently, or run the integrity checker. The two literature README counts (103 and 104) remain stale; index is canonical. P168–170 are cross-cutting lifecycle evidence; P171–172 security prerequisites; P173–175 recovery/coordination evidence. This navigation classification is not a new inclusion criterion. No new distinct paper registered.

Recommendation for review: the documented screening count exceeds the unchanged 100-work target; recognize closure if the existing targeted relevance and source-review evidence is sufficient, retaining the non-exhaustive search and verification limits. Do not claim 175 independent experiments or general PC replacement. No status change.

## Matched prior-art comparison extension (provisional)

Known-item primary text re-opened on 2026-12-09, exact-title/known URL retrieval, include only previously indexed sources (no recount): P123 [SoulPad](https://www.usenix.org/legacy/event/mobisys05/tech/caceres/caceres_html/) introduction and architecture; P151 [Remus](https://static.usenix.org/event/nsdi08/tech/full_papers/cully/cully_html/) introduction and approach; P106 [Chubby](https://www.usenix.org/legacy/event/osdi06/tech/full_papers/burrows/burrows_html/) introduction and §2.1. Original conditions/DOI status are in [SoulPad review](2026-12-06-soulpad-personalraid.md), [Remus review](2026-12-08-rq2-rq3-migration-output-commit.md), [Chubby review](2026-12-05-fencing-receiver-boundary.md); no new measurements. SoulPad decouples personal session from borrowed hardware; Remus buffers network output until replication; Chubby's advisory locks need receiver-side generation validation. All are substantial counterevidence against novelty from mobility, output commitment or fencing alone. P025/P028 and P175 are reviewed in the preceding [receipt GC](2026-12-09-receipt-gc-compensation-recovery.md) and [compensation](2026-12-09-multi-service-compensation-boundaries.md) records; their primary sources were not reopened this pass.

Keep the previously proposed deterministic document-only fixture unchanged. For a separately reviewed future synthetic extension, use a document edit followed by a mock external service operation; optionally a second mock service if evaluating compensation. No real account, provider API, or user data. Treat document correctness, locally recoverable progress, and authoritative effects as separate observable outcomes. Compare planned departure vs abrupt borrowed-host disappearance; keep resource/trust/initial state matched. A possible comparison family is ordinary local-first + durable workflow/outbox + receiver-enforced fencing/deduplication, rather than a weak remote-only comparison. VM/checkpoint family remains relevant to H2 if matched task semantics and setup costs can be obtained. No candidate selected.

| Fault boundary (proposed fixture) | Authority condition | Expected independent public oracle observation (not an executed outcome) |
| --- | --- | --- |
| Host disappears before surviving copy | Any | Latest edit may be unrecoverable; distinguish acknowledged edit from durable copy |
| Host disappears after surviving journal, before external request | Receiver available | Correct recovered edit; request not yet committed |
| Request commits, response lost, then migration | Durable receipt/query and atomic deduplication | Recover existing result; no additional effect |
| Same, but old worker delivers delayed request after receiver fence advances | Receiver validates epoch at commit | Reject old epoch; count effect from new worker only if warranted by logical ID |
| Outcome ambiguous after receipt expiry | No authoritative query, non-idempotent operation | Report unresolved rather than assert completion or automatically replay |
| Two services, one committed and one ambiguous; compensation fails | Per-service outcome tracking | Partial/ambiguous state visible; not falsely rolled back |

Fixture oracle should obtain expected edits and logical operation IDs from the public input, and actual effect counts and final state from an independently maintained mock authority ledger, not candidate logs. This ledger is a public test oracle, not a hidden workload or independent evaluator. Candidate-visible queries must respect the declared service capability (no oracle leakage). Record both duplicate effects and unresolved/omitted effects to prevent a policy that merely refuses every operation from appearing successful. Observe end-to-end useful continuation, preposition/replay/receipt and fencing costs, human reconciliation effort if actually measured, and durable storage; avoid adding overlapping elapsed stages. Require equivalent observable semantics for H2. For H3, report local edits and authoritative completion separately. A matched conventional composition providing the same correct continuation at comparable cost weakens the residual candidate contribution; inability to distinguish two histories is a limitation under the assumptions, not an experimental result. These rows are expected observations under assumptions, not acceptance thresholds or claims about an implementation. The document-only fixture remains the first feasibility proposal; this extension is not adopted or executed.

No new code, proof, scientific experiment, independent reproduction, baseline, numerical threshold, license, or promotion. Additional spending JPY 0.
