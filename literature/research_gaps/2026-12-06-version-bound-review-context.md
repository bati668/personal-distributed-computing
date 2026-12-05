# Version-bound review context — provisional comparison control

2026-12-06 JST. Milestone ID: 1. Start `6784dba0f5e83c0d29a5515e212fb57856c11ee5`. [Evidence](../evidence/2026-12-06-review-context-and-interruptions.md). [Previous review-capacity control](2026-12-06-policy-dependent-review-capacity.md). P113 already proposes saving task context and playback. RFC 9110 supplies existing version preconditions. A portable context packet alone is not established novelty.

## Thought experiment (not executed)
A review request Q1 refers to artifact revision v1 and a particular proposed operation. While the phone is offline, a remote agent creates v2 with a changed review-relevant value. User approves Q1 from cached v1. After reconnection, a naive queue applies approval to v2: not the reviewed operation. A conventional durable queue with version-bound review and a receiver-side conditional transaction rejects stale approval; it can request fresh review. Duplicate Q1 messages must also be deduplicated. If v2 differs only in irrelevant metadata, a whole-artifact check may cause unnecessary re-review; a dependency-scoped check is a candidate only if all decision-relevant inputs are captured. Use a stable logical operation identity plus revision, scope, and current authorization; a digest alone neither authenticates a person nor establishes correct judgment.

| Public illustrative scenario | Expected behavior of conventional control |
|---|---|
| Same reviewed revision, valid authority, first delivery | Apply once |
| Changed review-relevant value | Reject or request renewed review |
| Lost response and duplicate delivery | Return durable previous outcome where supported |
| Changed unrelated metadata | Whole-revision guard may reject; measure avoidable work |
| External action not transactionally guarded | Report uncertain outcome; reconcile rather than assert exactly-once |

Assume atomic receiver-side check and local effect, trusted version identity and authenticated responses; external effects need a separate protocol. Measure human time, stale rejection/re-review, bytes, time to correct task completion, and errors; preserve equal review obligations and distinguish no-review from correct review. If existing conditional updates plus a durable queue/context summary perform equivalently, a specialized representation's added value is challenged. No threshold, comparator adoption, formal proof or implementation. H1 still requires equal-quality remote-desktop comparison. H2 requires total preparation and recovery costs.
