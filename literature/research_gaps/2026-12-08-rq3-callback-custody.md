# Provisional comparison — result custody before completion reclamation

2026-12-08 JST. Extends [RIFL custody comparison](2026-12-08-rq3-rifl-client-custody.md) and [Beldi/Olive revisit](../evidence/2026-12-08-rq2-rq3-beldi-olive-custody.md). No architecture selected, theorem claimed, experiment executed or criteria modified.

Beldi section 4.5 directly anticipates an acknowledgment-boundary mechanism: a callee can mark completion only after the callback stores its result in the caller's durable log. Olive provides shared durable intent execution and result lookup. These are substantive counterexamples to novelty claims based on such mechanisms alone.

Provisional comparison for an ordinary knowledge-work action (e.g. saving a document revision to a cooperating mock authority; not an approved workload): A borrowed host computes a revision and submits it with a stable operation ID. Compare (A) shared durable workflow state, (B) device-local transactional outbox plus authority-side deduplication and result query, (C) phone-held durable intent and result receipt before acknowledging custody. Each comparator must implement equivalent task semantics and disclose authority availability and retention assumptions; combinations are possible.

Illustrative, not executed cases:
- Host departs after authority commit but before phone receipt: if reachable, shared caller log or authority status may recover the result. Phone-only intent does not resolve the outcome.
- WAN lost but phone persists: local intent may remain pending; no assertion of external acceptance.
- Caller-side durable callback succeeds before producer cleanup: result survives worker replacement if caller storage is retained. If only a borrowed-host disk holds the log, departure can make it inaccessible.
- Delayed stale execution outlives retention: Beldi's bounded-runtime GC argument does not directly cover arbitrary disconnected clients. Consider fencing or expiry that is enforced at the authority, not just client-side timestamps.
- Neither phone nor shared authority reachable: progress may be impossible under the required semantics. Do not count unknown outcomes as successful.

Candidate observations (not thresholds): recoverable local revisions, authoritative results, unresolved and duplicate operations, time to resolve, metadata retention, bytes and preparation/reconciliation cost, trusted component availability. Counterevidence: a shared durable workflow or outbox/inbox could match or dominate the proposed phone custody under equivalent assumptions; compare before attributing benefits to PDC. Next investigate already indexed mobile transaction work and protocol enforcement of stale writers; avoid duplicate paper counts.
