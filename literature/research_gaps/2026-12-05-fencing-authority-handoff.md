# Authority handoff and fencing — provisional gap

2026-12-05 JST. Milestone ID: 1. Start: `a050d65565e09f50985cc6dac980dd4fc6a11ccb`. Sources: [fencing review](../evidence/2026-12-05-fencing-receiver-boundary.md), [workflow identity](2026-12-05-workflow-identity-portability.md), [receipt lifetime](2026-12-05-outbox-receipt-lifetime.md). No adopted comparator or new official criterion.

Separate execution authority (who may act now) from logical effect identity (whether this action already happened). Consider a delayed request from old engine A with epoch 7 and replacement B with epoch 8. A shared receiver must authenticate scope and issuer, durably advance a high-water epoch, and atomically enforce the relevant condition with the effect. A receiver using only highest-seen tokens cannot reject epoch 7 before observing 8; define handoff at receiver acknowledgment or use current-authority validation. Across distinct receivers, updating one does not fence another. Epochs from independent coordinators are not automatically comparable. These are conceptual traces, not executed checks or a proof.

| Conceptual condition | Conventional control / limitation |
|---|---|
| Old worker resumes after lease expiry | Receiver checks ordered epoch; lease-only control insufficient |
| Old request reaches receiver before new epoch observed | Explicit receiver fence barrier or online current-authority validation; otherwise stale acceptance possible |
| Both workers retry the same effect across epochs | Stable effect ID and durable receiver dedup/result lookup; fencing alone does not deduplicate earlier committed effects |
| Receiver has no fencing or dedup support | No unconditional automatic safe retry; reconcile or preserve unknown |
| Independent authority clusters partition | Shared durable authority/quorum or explicitly delegated disjoint rights; cannot assume a local counter is globally ordered |

A strong conventional composition is replicated coordination plus durable intent/receipt log, resource-side conditional writes and stable idempotency identity. Compare equal endpoint capabilities, cache/preparation, authority availability, resource costs and reconciliation semantics; a weak lease-only baseline would overstate contribution. If this composition is equivalent, there is no demonstrated need for a novel PDC mechanism for this bounded problem. Potential descriptive observations: time until receiver fence acknowledgment, blocked time, stale or duplicate effects, unresolved outcomes and bytes. No thresholds fixed. Next: investigate offline delegated rights and authority reachability, with a return to H1 and whole-task tradeoffs to avoid narrowing the program to generic locking.
