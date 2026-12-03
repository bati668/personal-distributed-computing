# Offloading and failure semantics — provisional gap, 2026-12-04

Evidence: [P004 and P011 method review](../evidence/2026-12-04-offload-method-review.md). Status: unverified candidate gap, not a new hypothesis or baseline decision.

Adaptive placement, selective state migration, and retry to another server are prior art. A PDC comparison should distinguish (a) replay-safe pure computation, (b) work that is recoverable on the carried device but not yet accepted by an external authority, and (c) uncertain external outcomes for which retry can duplicate an effect. Faster remote execution is not sufficient when migration, timeout, rework, and reconciliation costs are included. A non-offload control and a simple adaptive placement comparator would be relevant candidates, not adopted baselines.

Potential counterevidence: prior systems for idempotent transactional workflows, durable execution, and mobile offloading may already cover this combination. A future bounded comparison should include equal semantics and all required preparation. If safe retries and equivalent semantics are already achieved by a relevant comparator with no meaningful disadvantage, the proposed distinction fails. No new acceptance thresholds, implementation changes, or promotion.
