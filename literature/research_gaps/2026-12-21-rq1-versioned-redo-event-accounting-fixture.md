# RQ1 — versioned redo event accounting: public diagnostic fixture

Date: 2026-12-21 JST. Milestone ID: 1 (open). Starting revision: `f1fd5c2399da5e929dfe1891eb823c06b0e090b4`. Additional spending JPY 0. Public hand-derived specification only; not executable, author reproduction, a scientific experiment, holdout, a baseline adoption, or an acceptance threshold.

## Source and scope

Fresh known-item queries: '"When Should Users Check" "Modeling Confirmation Frequency" 2510.05307 correction redo'; 'arxiv 2510.05307 confirmation frequency CDCR redo diagnosis algorithm'. [Author lab record](https://tail.cc.gatech.edu/publications/zhou-chi-2026/) confirms CHI 2026 and DOI [10.1145/3772318.3790655](https://doi.org/10.1145/3772318.3790655). [Author HTML](https://arxiv.org/html/2510.05307), header v4 dated 15 September 2026, accessed 21 December: Sections 5.2–5.4.2 retain the distinction between redo costs and residual replanning; Section 6.1 describes controlled timing and accuracy in a simulated task environment. The published work has a 48-person within-subject study, not a controlled WAN comparison. HTML only in this iteration; no new PDF/image inspection or software artifact/license verification. Existing P107, no new DOI or paper count.

The [full Figure 5 audit](../evidence/2026-12-21-p107-full-figure5-analytic-crosscheck.md) matched the displayed numbers with a non-unique alternate recurrence which charges redo m..j then continues from m+1 (one-based action indices). This alone does not identify actual replay events. Read [prior recurrence fixtures](2026-12-06-h1-recurrence-fixtures.md), [availability fixtures](2026-12-06-h1-availability-event-fixtures.md), [error and approval fixtures](2026-12-06-h1-error-and-approval-fixtures.md), [public workload](2026-12-06-h1-public-workload-candidate.md) and [critical path](2026-12-05-confirmation-critical-path.md). The new contribution is a version-bound replay accounting diagnostic, not another every-step versus final-only comparison.

## Stipulated event fixture

Two pure dependent actions: A calculates a fictional total; B produces a report referencing the exact input version of A. Initial A attempt A1 is incorrect (total 9 instead of 10), B1 uses A1. A2 is deterministically corrected to total 10. A report referencing A1 is stale irrespective of the delivery or acknowledgement event. Each physical action attempt lasts one time unit; no network failures, concurrency or further injected errors. Each notification and response takes one unit. The user becomes available at t=5 and remains available; initial confirmation and diagnosis each take one unit; final confirmation takes one. Correction instruction transmission is part of the response; no separate active correction duration in this artificial trace. Final verification checks both value and provenance, not just a scheduler's success flag. All records and numbers are fictional.

Common prefix: A1 [0,1), B1 [1,2), notification [2,3), wait for user [3,5), confirmation [5,6), diagnosis [6,7), response [7,8). Four suffix alternatives (not four statistical samples):

| Variant | Executed suffix | Scheduler labels | Final review/response | Terminal outcome |
|---|---|---|---|---|
| A full redo | A2 [8,9), B2(A2) [9,10) | both redo | notification 10–11, review 11–12, response 12–13 | correct at 13 |
| B split continuation | A2 [8,9), B2(A2) [9,10) | A2 redo; B2 continuation | same as A | correct at 13 |
| C duplicate continuation | A2 [8,9), B2(A2) [9,10), B3(A2) [10,11) | A2 and B2 redo; B3 continuation | notification 11–12, review 12–13, response 13–14 | correct at 14 |
| D charge-only/stale | A2 [8,9); B1 retained; a redo charge for B without a matching attempt | A2 redo, B redo cost only | notification 9–10, review 10–11, rejection response 11–12 | rejected at 12, no quality-checked completion |

Here “correct at” is the stipulated acknowledged final quality check; no external authority or effect is modeled. B2 and B3 carry the corrected parent version A2; B1 carries A1. Distinct attempt IDs count once even if multiple bookkeeping events refer to the same attempt. A charge-only cost estimate is legitimate in a planning ledger but cannot create a physical execution event or a new version.

| Variant | Physical attempts (including initial) | Physical compute units | Actual repeated logical-action attempts | Active human units | Delivery/response units | Availability wait | Elapsed to terminal event | Quality-checked completion |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| A | 4 | 4 | 2 | 3 | 4 | 2 | 13 | yes |
| B | 4 | 4 | 2 | 3 | 4 | 2 | 13 | yes |
| C | 5 | 5 | 3 | 3 | 4 | 2 | 14 | yes |
| D | 3 | 3 | 1 | 3 | 4 | 2 | 12 | no |

All sums are hand-derived from the nonoverlapping intervals (e.g. A: 4+3+4+2=13). A and B have identical physical schedules, although their explicit redo labels differ. C costs one extra compute and elapsed unit. D is not faster quality-checked work; its terminal event is rejection. Human blocked time remains undefined because no demand or competing-work trace is stipulated; agent waiting for a response is not equivalent to user waiting. The earlier availability fixture already demonstrated why those clocks differ.

## Proposed trace fields and diagnostic expectations

Record logical action ID, unique attempt ID, input/output version IDs, attempt start/end, scheduler label, cost-ledger entry with estimated/observed kind and optional attempt reference, notification ready/delivered, review start/end and reviewed version, response delivered, and quality check outcome. For real parallel work use interval union for elapsed and human active time rather than adding overlapping durations; sum per-attempt resource consumption separately. For this sequential trace, validate that A/B have equal physical work and completion despite labels, C has one additional actual attempt, D cannot complete with stale provenance, and a duplicated ledger reference to B2 does not create an additional actual attempt. These are expected outputs of a public thought fixture, not new protected scoring rules. The fixture cannot establish the authors' repair semantics; even the two-step algebraic overlap is only a potential logical overlap, not an observed double execution.

No implementation, experiment, sample size, statistical estimate or formal proof. No live AI, user study, actual network, or external service. A real protocol needs approved comparators, workload-specific dependency/quality semantics, safe isolation and independent evaluation. No H3 prerequisite or acceptance/baseline change.
