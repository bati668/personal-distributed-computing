# Provisional gap — binding external actions across task handoff

Date: 2026-12-12. RQ2/RQ3; untested design consideration, not an adopted protocol.

[P202](../papers/p202-jacomme-kremer-mfa-2021.md) provides counterevidence to the assumption that strong user authentication alone protects intended actions on an untrusted device. [P054/P055](../evidence/2026-12-04-delegation-and-escrow.md) and [RFC evidence](../evidence/2026-12-12-cross-device-authorization-rfcs.md) already address delegation and revocation constraints.

Candidate distinction: a durable draft or pending operation is not a reusable authorization. On migration or reconnection, consider whether authoritative acceptance corresponds to a specific permitted intent, artifact revision, destination and operation. An integrity-protected record can bind these values, but cannot establish that a human understood them or that an isolated device knows recent revocation. Do not assume a compromised approval device is trusted, or that hashing alone authenticates a request.

Potential counterexamples for later approved protocols: stale artifact version, changed target, expired or withdrawn authorization, repeated submission after lost acknowledgment, and interruption between persistence and acceptance. Observe mismatched accepted actions, lost recoverable work, and confirmation/recovery cost separately. Existing action-aware authentication, scoped tokens and idempotent APIs might already achieve equivalent guarantees; compare them before claiming novelty. No new acceptance threshold, baseline, formal proof, experiment or hypothesis promotion. No claim that all external APIs support atomic deduplication.
