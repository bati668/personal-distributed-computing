# RQ3 — Replica retirement versus offline work preservation (provisional)

The reviewed P156 and P157 show that metadata compaction and eager causal stability are existing techniques. A long-disconnected participant may prevent causal stability for some operations; redundancy-based removal can still help for particular data types. Neither inspected evaluation establishes a safe permanent-departure policy for a borrowed compute host retaining unique pending work.

Candidate comparison, not a selected protocol:
- Retain membership: delayed reclamation where stability depends on the missing participant.
- Retire a replica with an epoch/fence and require snapshot-based rejoin: evaluate whether old pending operations remain recoverable, rejected, or reconcilable; a timeout alone does not establish absence of unique work.
- Keep durable pending operations on a carried device before acknowledging recoverability; compact computation replicas separately. Compare with existing partial replication, state/delta CRDTs, and durable outbox/receipt approaches, not just an uncompacted log.

Potential observations: peak persistent bytes on phone, retained pending operations, metadata/control bytes, rejoin transfer and replay cost, recovered semantically valid tasks, rejected/duplicated external effects. Vary offline duration and membership churn separately, including permanently lost and later returning hosts. Counterevidence: a prior method offers equivalent semantics and costs, or a retirement policy loses acknowledged work, or storage/rejoin costs erase the local fallback benefit. No thresholds or baseline changes; no novelty established. Data convergence is not external authorization or external-effect finality. No general impossibility claim.

Evidence: [P156/P157 review](../evidence/2026-12-08-rq3-causal-stability-churn.md).
