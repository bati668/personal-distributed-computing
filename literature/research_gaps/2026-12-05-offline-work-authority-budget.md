# Offline work authority budget — provisional gap

2026-12-05 JST. Milestone ID: 1. Start: `17adbfeb198e83f4eef0b01c5d05e79ff205cdb7`. Sources: [offline rights review](../evidence/2026-12-05-offline-rights-and-revocation.md), [fencing](2026-12-05-fencing-authority-handoff.md), [RQ1–3](../../ssots/research_questions.md). No adopted baseline, official metric or validated result.

## Candidate application: preparing and submitting an expense report
A carried phone can retain inputs and a draft, while an AI worker on a borrowed host may classify receipts and prepare a report. The user reviews the output. An organization may authorize at most a certain amount of spending or a bounded subset of approvals. A disconnected worker can prepare a draft from cached receipts but cannot claim that a remote expense service accepted the submission. A scoped capability to submit is distinct from permission to spend an aggregate amount and from an authoritative submission receipt. This is a hypothetical workload, not chosen for the confirmatory protocol.

| Boundary | Strong conventional comparator | Failure / cost to observe |
|---|---|---|
| Data and computation | Local cache, conventional offline editor, durable queue | Missing inputs, preparation, compute/energy and quality |
| Quantity | Escrow or bounded counter with disjoint allocations | Rights stranded at departed host, allocation exhaustion, redistribution |
| Scope and time | Cached scoped credentials or attenuated delegation at equal expiry | Expiry blocks legitimate operations; offline revocation cannot be instantaneous |
| Execution authority | Receiver-enforced fencing plus durable effect ID | Cloned or stale worker, missing receiver support |
| External acceptance | Outbox plus receiver dedup and receipt query, or explicit pending outcome | Unknown result, delayed or duplicate operation |
| Human work | Same AI assistance and review obligations across conditions | Blocked time, correction effort, reauthorization and reconciliation |

Conceptual trace: the organization allows a total of 10 abstract operation units; phone has 4 and borrowed worker has 6. With nonduplicated durable cooperative allocations the phone cannot consume a fifth unit while disconnected merely because the worker is unreachable. Reassigning the worker's units without proof they were unused or safely fenced can violate the bound. A valid token on the phone does not repair this. This is an illustrative arithmetic counterexample to naive rights reclamation, not a formal proof or experiment. Malicious replay/rollback requires additional trust or resource-side enforcement; do not assume a CRDT can prevent adversarial duplication. Conversely, a task that only creates an editable draft may not need external write authority at all.

For RQ1, compare equivalent output quality and AI capabilities in interactive remote, asynchronous remote and local fallback conditions; charge preparation, review, wait for authority, and reconciliation separately, avoiding double-counting overlapping time. For RQ3, report useful local durable output separately from authoritative completion; record unused stranded rights and tasks blocked by expiry versus absent data. If a conventional combination achieves equivalent outcomes and cost, this bounded gap does not establish a novel PDC mechanism. If asynchronous benefit vanishes once review and authority delays are included, that challenges H1 in the chosen workload. No new threshold, distribution, protocol or baseline selected. Future research should move back toward equal-quality H1 evidence rather than continue an unbounded generic locking survey.
