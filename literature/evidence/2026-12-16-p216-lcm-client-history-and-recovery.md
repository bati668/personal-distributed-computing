# P216 — Client-held history versus recoverability after host loss

Date: 2026-12-16 JST. Milestone ID: 1 (open). Starting revision: `6067d9dcace06d3c6c74492d1d654a6e8d775d98`. Additional spending JPY 0.

## Search and inclusion

Queries: "client held state continuity rollback protection lightweight collective memory LCM trusted execution client receipts Brandenburger 2017"; "secure cloud storage client held freshness receipts fork consistency disaster recovery SUNDR client state rollback". Targeted counterexample search following P215, not a systematic retrieval denominator. [IEEE metadata](https://ieeexplore.ieee.org/document/8023119/) supplies DOI 10.1109/DSN.2017.45; [IBM metadata](https://research.ibm.com/publications/rollback-and-forking-detection-for-trusted-execution-environments-using-lightweight-collective-memory) corroborates authorship; [author manuscript](https://www.ibr.cs.tu-bs.de/users/brandenb/papers/brandenburger_17_dsn.pdf) inspected, relevant Sections II–VII. Rendered manuscript pages 7, 9, 10, 11 (one-based) inspected. No same DOI, normalized title or LCM title in pinned 215-entry index. Related memory/evidence/gap filenames inspected, not complete history content. SUNDR and Memoir are leads only, not counted.

## Source extraction (1)

Sections II, IV: the model assumes honest mutually trusting clients with stable storage, a trustworthy execution context, and a potentially Byzantine host. Denial of service is excluded. A client holds its last operation sequence and chain digest plus majority-stable sequence. Fork-linearizability is weaker than immediate global linearizability; majority stability gives additional evidence. IV-F describes cooperative migration using shared storage and transfer of the state encryption key after attestation. Permanent source hardware loss instead requires a trusted administrator; this is not automatic disaster recovery.

Sections V–VI: Java client, C++ server, SGX SDK 1.6; Dell i7-6700 server, 8 GB RAM, SSD, 1 Gbps link; client VM 24 vCPU/8 GB, Ubuntu 14.04.4, YCSB A (50% reads/50% writes), 30 s per point, 1,000 objects for throughput scaling, up to 32 clients, batches up to 16 operations. The prototype omits remote attestation; benchmarks use preset keys. Author-reported relative throughput versus matched SGX KVS:

| Disk writes | LCM unbatched / SGX unbatched | LCM batched / SGX batched |
|---|---:|---:|
| Async (VI-D, Fig. 5) | 0.67–0.95 | 0.72–0.98 |
| Sync (VI-F, Fig. 6) | 0.69 | 0.71–0.75 |

The asynchronous result is not crash-durable throughput. The TMC comparator in VI-E emulates counter delay on Linux. No raw observations, independent repeat count, confidence intervals, or migration/failure-recovery latency established in inspected material. No mobile/AR or PDC execution.

## PDC inference (conditional, not executed)

A client that retains an authenticated history digest can challenge an incompatible history under the relevant protocol assumptions, but a digest is not a backup of application bytes or the decryption key. Consider two abstract histories with identical surviving local evidence at operation k; in one, no other operation was accepted; in the other, a remote client accepted k+1 and all evidence of it is now unreachable. Without additional surviving evidence or an assumption excluding that event, a recovery decision based solely on the local view cannot distinguish them. This illustrative information boundary is not an attack demonstration, an implementation proof, or a claim that LCM violates its guarantees. Client-local verification, majority-stable history, recoverable payload/key, and authorization to resume are distinct. User-approved rollback is a separate outcome. LCM and conventional replicated authorities are competing prior approaches; no novelty or new acceptance gate asserted. Related: [P215](2026-12-16-p215-nimble-quorum-recovery.md), [existing gap](../research_gaps/2026-12-16-rq2-rq3-freshness-authority-loss.md).
