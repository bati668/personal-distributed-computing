# P265 — Deterministic replay, early commit and the external-effect boundary

Date: 2026-12-23 JST. Milestone ID: 1 (open). Starting revision: 3bbccafff9ea7b657222bd7308ab68876c928131. Additional spending JPY 0.

## Search and inclusion

Queries: "distributed workflow recovery external side effects idempotency retention retry timeout durable execution research exactly once 2025 2026 system paper"; "distributed system workflow checkpoint recovery external effects retry deduplication garbage collection RIFL exactly once RPC lease failure"; "Styx Transactional Stateful Functions on Streaming Dataflows SIGMOD 2025 DOI egress external side effects github"; "github delftdata styx license SIGMOD artifact benchmark". Target RQ2: whether deterministic replay permits early replies before a complete snapshot, and where the guarantee ends. P028 and P184 already indexed; no recounting. P265 absent from the pinned 264-work index by title, DOI, and alternate arXiv identity 2312.06893. [University publication record](https://research.tudelft.nl/en/publications/styx-transactional-stateful-functions-on-streaming-dataflows/) identifies peer review and DOI 10.1145/3725363; [SIGMOD proceedings](https://2025.sigmod.org/toc-3-3.html) and [ACM-format author-hosted PDF](https://giorgoschristodoulou.github.io/styx_sigmod25.pdf) confirm publication in June 2025, PACMMOD 3(3), article 226. Targeted search, not exhaustive systematic retrieval.

## Source inspection

Relevant PDF sections 4, 7.1–7.5, 8.1 and 8.3–8.4; page images at zero-based 14–16 and 20–21 (printed 226:15–17, 21–22) inspected. Styx reconstructs committed state using an ordered durable ingress log, snapshots, and epoch-size/sequencer metadata. Transaction IDs are regenerated deterministically. It can issue early replies before a new snapshot; recovery suppresses repeated replies using the durable egress topic and its snapshotted offset (section 7.4). This is not a guarantee of one physical execution or exactly one downstream consumer action. Lemma 7.1 assumes deterministic requests and sequencing, atomic state updates and reliable communication; not independently checked here.

Section 7.5 describes logging nondeterministic values and external responses. Before calling an external system, persist the transaction identity and idempotency key; the external service must preserve both effect and response semantics for that key. This is a design discussion, not an established implementation or fault-injection result for arbitrary external APIs. The local log may be reclaimed after snapshot completion in the proposed scheme. An external retention window shorter than the recovery/retry interval could invalidate its assumption; the earlier [custody crosswalk](2026-12-19-rq2-rq3-pending-effect-custody-crosswalk.md) already discusses this general ambiguity. The distinct increment here is early egress reply based on durable replay evidence rather than synchronous full snapshot persistence.

## Source-reported evaluation and limits

Python 3.12, Kafka ingress/egress, Minio/S3 snapshots. Section 8.1 describes YCSB-T, Deathstar movie/travel and adapted TPC-C. Main comparisons allocate 112 CPUs and 2 GB RAM per CPU; data fit memory, external stores configured with three replicas, default 10-second snapshots. T-Statefun excluded from Deathstar due to range queries; comparison systems absent from TPC-C. Do not infer universal equivalent-workload superiority.

Section 8.4 figures 13–14 use four one-CPU workers, one million keys, one-second snapshots and offered load 3,000 YCSB-T transactions/s. A single worker reboot in the plotted run yields roughly one second detection and approximately 2.5 seconds latency during recovery including detection; throughput rises to drain backlog and latency returns toward normal later. This is not a distribution of recovery times, nor a measured permanent loss of all replicas. Repetitions, raw traces and exact artifact revision not established. No external API fault campaign, portable VM comparison, or non-deterministic AI task demonstrated in the inspected evaluation. No PDC experiment.

## RQ2 interpretation (unvalidated)

A portable representation need not contain the latest full memory state if replay evidence survives elsewhere and reconstructs equivalent observable results. Compare total bytes, preparation, retained durable ingress/egress/ordering metadata, replay work and time to useful continuation, not snapshot bytes alone. An early acknowledgment with inaccessible durable logs after departure is not equivalent to the source's replicated setting. The [H2 proposal](../../hypotheses/proposed/H2.md) already requires equivalent semantics and costs; this is a measurement-boundary clarification, not an added criterion or baseline. A possible disconfirmation remains loss of required reconstruction inputs or removal of the apparent benefit after replay and storage costs. Do not extend the H3 fixed-version fixture.

## Artifact boundary

[Public code](https://github.com/delftdata/styx) and root LICENSE (Apache-2.0 text) checked; current README describes Python 3.14, unlike paper's Python 3.12, and provides Docker-based benchmark commands. Exact paper-era revision, full dependency licenses, executable feasibility and raw-data provenance remain unresolved. No acquisition, builds, execution, cloud provisioning, formal verification, or adoption.
