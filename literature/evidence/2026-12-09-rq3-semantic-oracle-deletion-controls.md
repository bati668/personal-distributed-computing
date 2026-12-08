# RQ3 — Semantic recovery oracle: deletion and replay controls

Date: 2026-12-09 JST. Milestone ID: 1 (open). Start: b5202853b5caafd070762267ef910747c85a491b. JPY 0 additional spending. Static primary-source inspection and public fixture design only, no executed application experiment, baseline adoption, acceptance change, or claim of novelty.

## Scope and search

Follow up the [M1/public protocol brief](../research_gaps/2026-12-07-m1-exit-and-h3-public-protocol-decision.md), [restart oracle](2026-12-07-rq3-stable-storage-restart-oracle.md), [composition counterevidence](../research_gaps/2026-12-08-rq3-composition-counterevidence.md), [durable relay probe](2026-12-08-rq3-durable-relay-recovery-probe.md), and [native dependency boundary](2026-12-09-rq3-native-feature-remediation-boundary.md). The earlier plans require canonical text and edit identities; this increment adds concrete counterexamples to inadequate oracles rather than another dependency scan. Earliest milestone remains open; this is incidental evidence about comparator semantics and feasibility within the existing H3 scope, not a transition to a later milestone.

Targeted queries on 2026-12-09: "Yjs official documentation state vector delete set transaction update idempotent binary updates Yjs internal"; "Yjs docs shared types Y.Text insert delete toString transaction origin local first"; "Automerge documentation change hashes history heads conflicts text CRDT". Include official API and pinned source for the previously proposed Yjs 13.6.1 comparator; exclude duplicate papers, generic claims and unrelated dependencies. No search hit/exclusion denominator established. No new paper or DOI (technical source inspection); existing local-first paper P016 DOI 10.1145/3359591.3359737 not recounted.

## Inspected evidence

- Yjs tag v13.6.1 resolves through GitHub's commit endpoint to 2e9a648d081990fcd74f18f662a2ce416d078a76. [INTERNALS.md, lines 99–134](https://github.com/yjs/yjs/blob/2e9a648d081990fcd74f18f662a2ce416d078a76/INTERNALS.md#L99-L134), blob a7874076f8944a4bbae83d6a52fff44367a5d6da: deletion sets a deletion flag and does not increment the client clock; deletion actor/time is not retained as a general history record. Snapshots use both clocks and deleted IDs. Garbage collection can discard deleted contents. [encoding.js, lines 598–646](https://github.com/yjs/yjs/blob/2e9a648d081990fcd74f18f662a2ce416d078a76/src/utils/encoding.js#L598-L646), blob 56e5dac17a08f17b4b935543aef3c0430714a980: state-vector encoding serializes client/clock pairs; the document form uses the struct store. Same file line 508 writes the delete set when encoding document state.
- [Document Updates](https://docs.yjs.dev/api/document-updates) describes update idempotence, commutativity and associativity. This property applies to replay of the same encoded update, not automatically to an application issuing a fresh insertion twice after a lost acknowledgment. [Y.Text API](https://docs.yjs.dev/api/shared-types/y.text) documents UTF-16 index semantics and text-only vs delta representation. [Shared Types](https://docs.yjs.dev/getting-started/working-with-shared-types) describes transaction grouping. Public documentation is not version-pinned; the deletion observation is supported separately by the pinned source.
- [Automerge Concepts](https://automerge.org/docs/reference/concepts/) and [Glossary](https://automerge.org/docs/reference/glossary/) describe documents as histories of changes and atomic change groupings. Do not require Automerge's history/hash representation from Yjs or equate internal history equality with cross-library semantic equivalence. No Automerge executable or version-specific history test here.

Inference from the inspected Yjs design, not a reproduced failure: a state vector alone is insufficient as a document-recovery oracle for deletion-only work; equal visible text also cannot certify recovery of all intermediate operations. A plain document fixture must not demand an edit audit history unless that history is explicitly part of equivalent application semantics, otherwise it changes the workload unfairly. Provider synchronization still does not establish persistence or custody.

## Public fixture proposal (manual expected values; not executed)

Use a single writer, plain ASCII text, no formatting, no external effect, and no concurrent user edits in the initial diagnostic. The base document is generated once per arm and transferred as needed; for same-library peer checks it must share the same CRDT identities (do not initialize two peers independently by typing identical text). Fix edit IDs in the public driver, not from candidate-generated acknowledgments. Zero-based positions, apply exactly one operation per stage. Expected text follows directly from the stated string edits.

| Checkpoint | Operation | Expected text | Interpretation |
| --- | --- | --- | --- |
| F0 | Base | AB | no user edits |
| F1 | e1: insert X at 2 | ABX | insertion |
| F2 | e2: delete 1 character at 2 | AB | inverse edit; same visible text as F0 |
| F3 | e3: delete 1 character at 1 | A | deletion-only recovery requirement |
| F4 | e4: insert Z at 1 after isolated recovery from F3 | AZ | useful local continuation |

Use separate matched runs and fresh storage for different fault positions. For F1 versus F2 and F2 versus F3, the prediction of equal Yjs state vectors is conditional on no additional inserted structures (including instrumentation) and no unrelated edits. This is an intended negative oracle control; it is not a claim that the library's complete synchronization protocol loses deletes. At F2, a missing pair e1/e2 can yield the expected final string even though both edits were missed; for text-only task semantics this may be a valid final state, but it is not evidence of intermediate edit history. Check F1 and F3 in separate trials rather than requiring invisible history retention from every ordinary comparator.

| Fault/control | Expected observation or classification (not measured) |
| --- | --- |
| No fault, F1/F3 | exact expected text after restart |
| Lose e2 while retaining F1, recover at F2 | ABX instead of AB; a clock-only check can miss it |
| Lose e3 while retaining F2, recover at F3 | AB instead of A; a clock-only check can miss it |
| Recover F0 at F2 | AB matches, history preservation indeterminate under text-only contract |
| Replay the exact encoded e1 update twice | same result as one application per documented update semantics |
| Reissue the application insert e1 twice | ABXX if naively applied twice; separate optional application request-dedup fixture, not a failure of binary update idempotence |
| Recover F3 but remove required runtime | text may be recoverable yet F4 cannot run |
| Recover F3 with runtime and no source/network | F4 should reach AZ |

For the first isolated read use only the designated surviving carried profile C and cached assets; deny access to borrowed B and relay, and verify network isolation at the observation boundary. The oracle driver must not feed expected text back into the application, reconstruct missing edits on behalf of the arm, or allow a warm peer to repopulate C before the cold probe. Record requested, executed, observed acknowledgment, transaction completion, surviving content, restart and continuation separately, including absent events and timeouts. Measure recovery after a cold new profile separately from restart with the original persistent profile; distinguish logical profile unavailability from physical device loss. Do not use application output to derive the reference.

A semantic oracle compares visible text at each selected cutoff and subsequent operation outcome, and records missing history as unknown unless independently observable under an agreed history contract. A Yjs-native diagnostic may additionally record deletion state and state vector; it is not the common comparator pass rule. If durable edit receipts are later required, define a separate matched workload with persistent operation identity and atomicity semantics and charge the extra journal/metadata bytes and write costs for all arms; do not retrofit a ledger into an unmodified comparator. Separate encoded-message duplicates from regenerated logical operations. Concurrent edits, UTF-16/non-ASCII edge cases, rich text, undo history and external authority need separate semantic specifications. Authority outcome is not applicable for this text-only test.

Record preparation, runtime assets, state/update bytes at a consistent boundary, persistence storage, outage/blocked and recovery times, and reconciliation costs. Record fixture and actual input hashes, source and environment, raw observations and failures in future execution. No numeric threshold, effect size, comparator adoption or sample size fixed. H3 is challenged if ordinary matched local-first preserves the same correct work at comparable or lower cost, or fallback omits needed data/runtime, loses required acknowledged results, or fails continuation. No new PDC mechanism is needed merely to avoid a defective oracle.

## Limits

No candidate or library executed, no dependency installation, no actual state-vector comparison, no fault injection, no scientific experiment or independent reproduction. No new literature registration. Historical synthetic custody model and bounded checks are not this application test. This note is public development evidence, not private holdout or approved scoring logic. H1–H3 remain unvalidated. Prior isolation failure persists as last observed repository evidence; the current local environment lacks bwrap in PATH and Git DNS failed. No protected path or baseline edits, no new paid API or cloud launch. Human review of M1 exit, public protocol, comparator/license and separate evaluator remains required.
