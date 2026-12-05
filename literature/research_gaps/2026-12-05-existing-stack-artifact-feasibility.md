# Application composition feasibility and counterexamples — provisional gap

2026-12-05 JST; Milestone ID: 1. Starting revision: `fa171de5fdc8c6400d0ad0813d90011e33e38cad`. Extends [A–F dependency contrasts](2026-12-05-recovery-dependency-controls.md) with [official artifact inspection](../evidence/2026-12-05-existing-stack-artifacts.md). No baseline, protocol, threshold or architecture adopted.

Candidate illustrative task: a user edits and approves a synthetic document revision on a carried device; a borrowed worker processes a deterministic transformation; a synthetic external authority accepts a submission. No LLM API, real accounts or external side effects are required for a future public fixture. This is not an executed test or claim about AI quality, arbitrary apps, phones or AR.

| Contrast | Existing mechanisms to consider | Residual obligation |
|---|---|---|
| A ordinary operation | SQLite local state/intent transaction, optional Automerge document sync, durable workflow | Account for preparation, durable writes and all copies |
| B worker loss, service retained | Temporal development service with disk persistence and replacement worker | Retry is not arbitrary execution-state continuation; count lost work and replay |
| C worker and remote store unreachable | Local SQLite retained working set or persistent Automerge replica | Must retain actual inputs, intent and any needed local runtime before acknowledgment |
| D missing input/rights | Explicit blocked or pending outcome | Cannot infer missing data or current authority; no fabricated success |
| E receipt lost, authority supports lookup/dedup | Stable application operation ID persisted before dispatch, authoritative receipt reconciliation | Same ID and payload binding across new workflow IDs, retention window, atomic authority-side dedup |
| F authority unqueryable and no dedup | Preserve unknown, suspend unsafe retry, seek authorized reconciliation when available | No unconditional external success or liveness guarantee |

Important confound: storing a document in Automerge and an outbox in separate SQLite storage does NOT by itself guarantee atomic persistence of the approved revision and intent. A simpler existing-stack control could keep both in one SQLite transaction, with document replication as a separate optional layer. If split stores are compared, track recoverable revision identity/content and explicit repair of interrupted handoff; do not interpret CRDT convergence as authorization or authoritative submission. A remote service with no stable dedup or receipt lookup remains a boundary for all candidates, not a weakness unique to a chosen library.

Stronger null: a conventional local database and durable worker plus endpoint-supported operation identity could satisfy the bounded task without new OS mechanisms. The hypothesis of necessity of a new OS would be weakened for this task if equal semantics and dependency/resource assumptions were met by that composition. If failure is due only to absent cached input, lack of authority, or a deliberately weak comparison, it does not motivate OS novelty. A residual gap might be cross-store custody and recovery cost under explicitly defined dependencies, but existing transactional outbox and application reconstruction may suffice. Novelty is not established; H1–H3 unchanged.

No adopted workload or baseline, numeric criterion, holdout material, experiment, proof, or implementation. Further work: inspect existing transactional outbox/receipt identity techniques and distinguish single-store and split-store designs; outline a bounded public comparator only within approved governance, with all resource assumptions and preparation/reconciliation cost disclosed.