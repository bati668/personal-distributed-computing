# P279 — CESSNA recovery and readiness boundary

Date 2026-12-25 JST. Milestone 1 open. Starting revision `93a1715f43c1360531a3ffb347a86e6b03dfd10b`. Additional spending JPY 0.

## Search and selection

Queries: `edge computing checkpoint recovery cold start`; `Making Edge-Computing Resilient Cessna SOCC 2020 DOI`; `"10.1145/3419111.3421278" ACM CESSNA`. Selected because [P278](2026-12-25-p278-ratgs-prewarm-boundary.md) explicitly assumes ready services, whereas CESSNA reports injected active-edge failures. Checked the entire starting index (278 entries) for title, DOI, acronym and canonical identity; no match. Earlier [Berkeley report](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2019/EECS-2019-9.html) excluded from additional counting. No exhaustive retrieval/exclusion denominator or full historical document deduplication.

## Evidence (entry 1)

[Conference-format PDF](https://cs.nyu.edu/~apanda/assets/papers/cessna-socc2020.pdf), printed DOI [10.1145/3419111.3421278](https://doi.org/10.1145/3419111.3421278); checked title page and relevant sections 4.3, 7.2–7.3, including page images at zero-based PDF pages 6, 10, 11, 12. Publisher-byte identity not established. No third-party PDF or code copied.

The authors use checkpoints and log replay to retain session output consistency across loss of the active edge. Recovery gathers a checkpoint and log from surviving client/server participants, restores the checkpoint, replays ordered nondeterministic operations, and suppresses duplicate protocol messages. The checkpoint must be accessible independently of the failed edge. This is not a general transaction guarantee for uninstrumented external effects.

Section 7.2: geographically distributed AWS m5.xlarge machines (authors' environment only; none provisioned here). A modified blind-forwarder workload controls state size; the active edge is crashed and additional recovery latency measured. Local hot-backup medians: CI 21 ms, SI 0.71 ms. Local recovery without a hot backup, 10 MB checkpoint: CI 585 ms, SI 46 ms. SI remote recovery in same region: 183 ms, replaying 50 messages. Figure 4 and section 7.2.2. Different API/language restrictions and checkpoint mechanisms make these implementations non-equivalent as general-purpose systems. The Docker-based variant's checkpoint pause at 10 MB is about 360 ms (section 7.2.1); this is a separate normal-operation overhead, not another component to simply add to measured recovery.

A separate video analytics experiment uses two same-rack Xeon E5-2660 v3 machines with 128 GB RAM each, a 1 Gbps link (minimum observed RTT 116 microseconds), 43 MB state, 795 frames at 768x576. Authors report median restore overhead 83 ms locally and 450 ms remotely; camera messages are not replayed, so exact state recovery is not achieved for this workload (sections 7.1–7.2). The reported figures are conditional on these settings. Raw traces, repetition counts, failure-detection inclusion, cold deployment of missing software, and reusable artifact license not verified. No PDC execution.

## Provisional comparison accounting

A readiness comparison should distinguish hot standby (capacity already reserved), cold restore (checkpoint reachable, runtime availability disclosed), and unavailable checkpoint (restart/reconstruction or explicit failure). For nonoverlapping serial stages, a recovery budget can be expressed as detection + discovery/authentication + runtime preparation + checkpoint retrieval + restore + replay + correctness verification. Measured stage boundaries must prevent double counting and overlapping stages require critical-path accounting, not naive addition. Normal-operation checkpointing overhead and reserved resources belong in a separate lifecycle accounting. Recovery may be impossible if the only state/log copy departs with the failed edge. No numeric acceptance threshold or new baseline is adopted.

For H2, CESSNA narrows the plausible contribution: checkpoint/replay alone is existing work. A portable knowledge-work representation must be compared under matched application semantics and resource readiness, including missing dependencies and external effects, not just against a naive full-image copy. H3 remains distinct: CESSNA's surviving connected participants are not proof of work preservation under WAN partition. See [gap candidate](../research_gaps/2026-12-25-rq2-cessna-session-recovery-boundary.md). No novelty, validation or promotion.
