# Workflow identity portability — provisional comparison

2026-12-05 JST. Milestone ID: 1. Start: `06ae9a9cb710c4760d18d0fe595b5c946df15734`. Based on [workflow lifecycle contracts](../evidence/2026-12-05-workflow-identity-lifecycle.md) and [receipt lifetime comparison](2026-12-05-outbox-receipt-lifetime.md). No adopted baseline, criteria change, or new hypothesis.

Distinguish three identifiers: (1) logical user task/approved intent, (2) engine-local execution and run, (3) logical external effect identity scoped to destination and operation. Mapping these is conventional application design, not a novelty claim. Engine-local replay and compaction already address worker failure. Cross-engine continuation is a different boundary because neither engine necessarily knows the other's history.

Illustrative synthetic document submission: engine A executes an approved intent, then becomes unreachable before the phone receives confirmation. Engine B can start a new workflow with the same human-facing task identifier, yet this does not deduplicate across engines. If the external endpoint still recognizes the same stable effect identity, conventional idempotency may suffice; if it cannot be queried and the dedup record is gone, preserve unknown rather than assume safe retry. Retaining the exact approved revision, pending effect identity and outcome evidence is required for a meaningful comparison. A missing entry in an eventually consistent workflow status response is not authoritative evidence of absence.

| Public conceptual condition | Conventional alternative / issue |
|---|---|
| Worker change, same history service | Ordinary durable replay; no PDC-specific contribution shown |
| Same engine, history rollover | Explicit state handoff (e.g. Continue-As-New); verify pending intent references included |
| Reset to earlier point | External effects after the point may survive; stable effect identity and outcome reconciliation needed |
| Engine A unavailable, engine B available | Carried intent/receipt log plus conventional idempotent receiver; compare with replicated same-engine history where available |
| Old engine returns during recovery | Concurrent dispatch possible; fencing or receiver dedup under a defined scope; lease alone cannot undo already-issued requests |
| Both engine records inaccessible, receiver outcome unknown | No safe automatic completion claim without stronger endpoint assumptions |

The last three cases extend the earlier A–F controls by making history-service failure and overlapping ownership explicit. For fair comparison, equalize receiver semantics, retention, prepositioned state, task quality, outage traces and total replication/transfer costs. Include a strong conventional comparator (durable workflow plus carried outbox and endpoint dedup, or replicated engine with equivalent dependencies); do not compare only with a naive run-ID retry. Possible future descriptive observations: durable state bytes, replay/repair time, useful continuation, unresolved external outcomes, duplicates, omissions, and human review cost. Not official evaluation settings.

Disconfirmation: if ordinary engine replication or application-level intent/receipt persistence achieves equivalent recovery and resource costs under matched assumptions, a novel distributed OS mechanism is not justified for this bounded task. No experiment, proof, novelty determination, or protocol selection has been performed.

Next: examine durable ownership transfer and fencing under engine overlap, especially the limits when the old worker can still reach a receiver. Treat receiver capabilities as assumptions, not candidate advantages.
