# P160 — Wait-Free Replicated Data Types and Fair Reconciliation

- Authors: Petr Kuznetsov, Maxence Perion, Sara Tucci-Piergiovanni.
- Venue: DISC 2026, LIPIcs 397, 32:1–32:22; published 2026-11-02. DOI: [10.4230/LIPIcs.DISC.2026.32](https://doi.org/10.4230/LIPIcs.DISC.2026.32).
- Access: publisher metadata and publication PDF, model §3, introduction, conclusion §6, Appendix A; rendered pages 32:5, 32:19, 32:21 inspected on 2026-12-08.
- Method: DAG-based eventual state-machine replication; breadth-first reconciliation for stability, round-robin leader-based reconciliation for fairness. Fixed set of n replicas; benign crash-stop failures and eventual message delivery between correct processes with unbounded delay.
- Author experiment: Rust, Ubuntu 24.04.3, Intel Core Ultra 7 165H, 32 GB RAM, Docker per process, Linux tc normal-distribution message delays; 4–16 processes. Partition experiments use temporary isolation with restored connectivity; 300 seconds in Appendix A.1. Appendix A.2 uses a ten-element integer universe with randomized locally legal add/remove operations.
- Author results: Appendix A.1 Figure 3 reports 35 ms (stability) and 42 ms (fairness) for 1,000 commands. Figure 7 in A.2 reports successful commands (successful and unchanged through stabilization): no partition 67% and 64%, half-duration partition 56% and 75%, respectively. These are not PDC measurements.
- Limitations: fairness is a progress guarantee for correct participants, not a guarantee for every command or durable survival of a permanently lost host. No mobile energy/custody evaluation. Practical commitment with fairness remains open in §6. No confidence intervals or repetition counts extracted.
- Relevance: RQ3, possible reconciliation comparator family; no baseline adopted.
- Reproduction: publication links software DOI 10.4230/artifacts.27710 and SWH directory 7f5598679623666993670564cc449edd0b4f97c0; artifact availability, executable revision and software license not independently verified. No code run. Publication CC BY 4.0 does not establish software license.

Sources: [publisher](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.DISC.2026.32), [PDF](https://drops.dagstuhl.de/storage/00lipics/lipics-vol397-disc2026/LIPIcs.DISC.2026.32/LIPIcs.DISC.2026.32.pdf), [evidence](../evidence/2026-12-08-rq3-elastic-replication-fairness.md).
