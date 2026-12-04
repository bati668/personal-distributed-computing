# Bounded composition comparison — provisional gap work

2026-12-05 JST; starting revision `0ffc5e48c5c1535cfbcdc4fb6b522e97f9954824`; Milestone 1 preparatory analysis. Extends [existing-stack sufficiency](2026-12-05-existing-stack-os-necessity.md) and [exit evidence](../evidence/2026-12-05-milestone1-exit-evidence.md). No formal baseline, workload, threshold or architecture is selected.

The smallest useful comparison may be a document/task workflow with a pending remote operation, a phone retaining an explicitly enumerated working set, and a transition away from a borrowed compute host. This is a candidate example, not an experimental protocol. Compare the capabilities of a conventional remote desktop, an existing application-level composition (remote jobs, local durable state, identity/authorization, idempotent service request where supported), and any future candidate. Account for dependencies, installation, prepositioning, host trust, network failures, and human review equally. Keep the following observable questions separate:

| Property | Existing mechanism family | What remains to demonstrate |
|---|---|---|
| Useful continuation | Application checkpoints or remote session reconnect | Equivalent task semantics after host departure, including reconstruction and prerequisites |
| Durable pending work | Local-first store / durable queue | Recoverability on a carried device; missing-input and device-loss boundaries |
| Authoritative external effect | Idempotent operations / durable workflow | Accepted versus pending result; duplicate/omitted effects and authority availability |
| Human attention | Asynchronous job and notification UI | Quality-checked task completion and blocked/review time, not merely usage minutes |
| Ownership | Phone, shared host, cloud service | Required owned equipment, carried resources, availability, operational cost |

A successful composition would challenge the need for new OS mechanisms for that bounded workload. A failed composition only motivates investigating a specific missing property; it does not establish that the property requires an OS change. H1–H3 remain proposed. No formal or empirical claims, no changes to the protected baseline/evaluation/SSOT files.
