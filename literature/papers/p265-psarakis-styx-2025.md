# P265 — Styx: Transactional Stateful Functions on Streaming Dataflows

- Authors: Kyriakos Psarakis, George Christodoulou, George Siachamis, Marios Fragkoulis, Asterios Katsifodimos (PDF spelling).
- Venue: Proceedings of the ACM on Management of Data 3(3), SIGMOD, article 226, June 2025.
- DOI: [10.1145/3725363](https://doi.org/10.1145/3725363).
- Evidence depth: relevant sections of ACM-format author-hosted PDF and peer-reviewed publication metadata.
- Screening decision: provisional include for RQ2 (deterministic replay, output deduplication and early reply boundary); not a PDC reproduction.
- [Method, conditions, limitations and query record](../evidence/2026-12-23-p265-deterministic-replay-egress-boundary.md).

The authors recover committed state using durable replay and snapshots. The external-effect design assumes idempotent external service semantics; a runtime reply does not establish arbitrary downstream effects. The reported worker-reboot experiment is distinct from permanent host departure or cross-device migration. No adopted baseline, executed artifact, formal proof, or independent reproduction.
