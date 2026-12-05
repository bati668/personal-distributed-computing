# Receipt lifetime and storage-boundary comparison — provisional gap

2026-12-05 JST. Milestone ID: 1. Starting revision: `00257671230d0049a46e05ba029fc99eec44a992`. Extends [existing stack](2026-12-05-existing-stack-artifact-feasibility.md) and [A–F dependency controls](2026-12-05-recovery-dependency-controls.md) using [source inspection](../evidence/2026-12-05-outbox-receipt-contracts.md). No adoption or change to H2/H3, baseline, evaluation, or threshold.

Illustrative synthetic document approval/submission task. Three local persistence variants for a future discussion: (S) immutable approved revision and intent in one SQLite transaction, (A) two attached SQLite files committed together under documented rollback-journal conditions, (D) independent document and intent stores with explicit durable handoff/repair. A deliberately non-atomic dual write can be a negative control only, not the sole scientific comparator. WAL across attached files is another distinct configuration, not equivalent to A. If all variants have identical semantics and recovery costs are comparable, the need for a novel OS mechanism is weakened. No variant implemented or measured here.

A prospective intent envelope contains stable application operation ID (not worker or workflow run ID), approved immutable content or a durable retrievable reference, payload identity, logical destination/principal scope and receipt/unknown status. A content hash alone cannot restore missing content; equal payloads can represent separate intentional submissions. Authorization must be independently checked, not inferred from operation identity. These are design notes, not new evaluation criteria.

| Illustrative failure/condition | Expected behavior under a conventional composition (conditional, not measured) |
|---|---|
| Local crash before transaction commit | No acknowledged approval/intent; retry from known state |
| Local crash after commit, before dispatch | Recover durable revision and intent; eventual relay if available |
| Remote effect commits, receipt lost; dedup record retained | Same identity and payload may recover equivalent outcome under endpoint contract |
| Remote effect commits, receipt lost; dedup record expired, no durable outcome lookup | Keep unknown; blindly retrying the old identity can repeat the effect |
| Same identity, changed approved payload | Reject conflicting reuse; distinct newly authorized intent needs distinct identity |
| Independent local stores crash between commits | A repair mechanism must reconstruct both exact approved revision and intent or report missing data; never silently substitute latest edit |

A useful reasoning boundary: if a response was lost and there is no other authoritative outcome evidence, the client cannot distinguish a history in which an effect occurred from one in which it did not. A retry after the endpoint's dedup record has expired may duplicate the former; refusing may leave the latter incomplete. This is a conditional thought experiment, not a mechanized impossibility proof. A durable separate lookup, permanent idempotency, or inherently idempotent operation can change the assumptions. A local clock or a nominal TTL alone does not establish the receiver's actual retention/lookup state. A cached failure response is not necessarily an authoritative non-effect.

Candidate descriptive observations for a later approved protocol: bytes persisted/transferred including immutable content and duplicate logs; commit and repair work; elapsed time to useful continuation; unknown outcomes, omissions, duplicate effects, and mismatch rejections. Distinguish recoverable locally approved intent, broker delivery and actual authoritative acceptance. Compare variants with same endpoint retention, fault model, task semantics and prepositioned data; do not credit the candidate for a stronger endpoint. Vary outage duration relative to documented receipt retention only as a public conceptual contrast, not a numerical acceptance setting or hidden test. No evidence of novelty or general PC nonownership feasibility.

Next: inspect real workflow identity/reuse and dedup/receipt lifecycle contracts and whether documented storage repair/retention designs already address this bounded gap. No actual service, candidate execution or proof in this iteration.
