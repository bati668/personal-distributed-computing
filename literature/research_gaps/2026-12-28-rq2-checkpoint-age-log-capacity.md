# RQ2/RQ3 — checkpoint age and log capacity under host departure

Date: 2026-12-28. Status: provisional gap; not a new hypothesis or acceptance criterion.

[P313 SWIFT](../evidence/2026-12-28-p313-swift-log-capacity-cascading-failure.md) explicitly accounts for log capacity versus checkpoint interval and recovery scope. [P265 extension](../evidence/2026-12-28-p265-styx-extension-migration-replay-window.md) illustrates checkpoint suppression during online migration. [P268](../evidence/2026-12-23-p268-lineage-stash-rate-boundary.md) provides an existing asynchronous logging and capacity counterexplanation.

A periodic checkpoint trigger does not establish a fixed storage requirement if completed checkpoint progress stalls while additional work continues. A PDC candidate should disclose where replay inputs reside, whether they survive borrowed-host departure, and whether a bounded storage cap requires throttling or reduces recoverable work. A pause that produces no new work does not itself grow logs. Existing checkpointing, replicated logging, backpressure, and full rollback are competing approaches; the existence of a PDC-specific advantage remains unverified.

Later protocol candidate observations (not thresholds): logical and physical retained log bytes, completed checkpoint age in work units, time to acquire replacement, recoverable useful work, correctness and replay cost under disclosed repeated departure. Challenge any benefit if an equivalent established method meets the same outcomes with comparable costs. No baseline selected, experiment executed or novelty claim.
