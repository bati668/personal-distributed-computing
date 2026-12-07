# Provisional comparison: client custody versus authority record lifetime

2026-12-08 JST. Extends [ambiguous external effect](2026-12-08-rq3-ambiguous-external-effect.md) using [P028 revisit](../evidence/2026-12-08-rq2-rq3-rifl-retention.md). Not a novelty claim, protocol selection, or approved evaluation definition.

Illustrative traces (not executed): a borrowed host submits a non-idempotent operation to a cooperating authority and loses the response. The phone retains the original intent and identifier. If the logical client remains valid and the authority has the atomic completion record, retrying with the same identifier can retrieve the outcome without duplicating the effect. If the lease expires and the authority discards the record, rejecting the old request protects against replay but may leave the outcome unknown. Allocating a new identity is not a safe retry for an unresolved effect. Separately, if the host receives the response and advances the acknowledgment frontier before the phone durably stores the outcome, server-side reclamation may precede recovery on the phone. RIFL does not promise recovery of an acknowledged result after client-state loss. A status query or independently durable receipt can change these cases.

Comparison dimensions (provisional, no thresholds):
- State: durable intent and stable operation identity, acknowledgment frontier, durable result, authority status; do not copy raw credentials or assume concurrent hosts may share sequence allocation.
- Failure: source departure before/after receipt, before/after local durability, valid/expired lease, authority unreachable, no deduplication, concurrent stale source.
- Observables: duplicate/omitted effects, unresolved outcomes and time to resolve, recoverable local work, retained authority bytes, renewal traffic and user reconciliation.
- Competing explanation: a durable client proxy or existing transactional outbox/inbox and service status API may provide equivalent semantics. Longer retention alone does not address absent service cooperation. A viable comparator must include the same external semantics and trust assumptions.

An eventual protocol should evaluate both safety (no replay of a resolved operation) and progress (when an outcome can be established), separately from local data survival. Compare before making any claim about phone-held authority or cost. No new formal theorem, experiment, baseline selection, criteria change or promotion.
