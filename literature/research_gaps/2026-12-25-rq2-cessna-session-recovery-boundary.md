# RQ2 — session checkpoint/replay is an existing recovery mechanism

Date 2026-12-25. Provisional gap; no new hypothesis or comparator adoption. Evidence: [P279 CESSNA](../evidence/2026-12-25-p279-cessna-recovery-boundary.md), [P278 RATGS](../evidence/2026-12-25-p278-ratgs-prewarm-boundary.md), [H2](../../hypotheses/proposed/H2.md).

CESSNA provides direct prior art for recovering stateful sessions from active-edge failures, including recovery without a hot standby. Ready-service scheduling and session recovery address different requirements. Novelty cannot rest on those mechanisms alone.

Potential bounded comparison: equivalent knowledge-work continuation with the same task data, dependencies, credentials, and externally observable actions; vary whether standby, checkpoint and runtime are already available. Include normal-operation preservation overhead and failure detection/restore/replay, and distinguish correct continuation, explicit failure and uncertain external outcomes. Existing mechanisms may be sufficient. A disconfirming outcome for H2 would be no meaningful benefit once preparation and correctness costs are included, or inability to preserve observable task semantics. No protocol threshold, new baseline, scope change or independent validation. Need artifact feasibility/licensing and human-approved comparison design.
