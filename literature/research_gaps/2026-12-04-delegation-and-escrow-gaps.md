# Candidate gap: distinguish authorization freshness from reserved rights

Milestone ID: 1. Provisional. [Source review](../evidence/2026-12-04-delegation-and-escrow.md).

P054 and P055 show that scope-limited transitive delegation predates PDC, including carrying evidence for verification. P056 and especially P057 show that bounded rights and disconnected redistribution also predate PDC. Therefore a broad claim that a phone can carry permissions and locally consume reserved resources during a partition is not sufficient novelty.

For RQ2/RQ3 compare four outcomes: locally recoverable work, locally invariant-preserving use of allocated rights, currently authorized operation, and authoritative external acceptance. Candidate comparison families (not adopted baselines): cached scoped credentials, escrow/lease reservation, and defer-until-reconnected with durable intent. A possible bounded study uses a synthetic inventory or resource quota and a borrowed-host departure, with trusted carried state explicitly assumed; distinguish state loss, stale revocation, exhausted quotas, and duplicated or rolled-back state. Include preallocation, validation, migration, failed/rejected work and final reconciliation costs. A counterexample is a workload where equivalent escrow already achieves the same semantics/cost, or where rollback/revocation/expiry invalidates locally held state. An offline verifier cannot infer a remote change it has received no information about; this is a conceptual limitation, not a formal proof. No thresholds selected and no hypothesis promoted.

Next: examine Mobisnap and reservations for conflict avoidance, and transaction invariant-confluence literature before narrowing the workload; return to spatial UI and AI-workflow evidence in later passes.
