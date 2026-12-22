# P267 — Causal logging, failure depth and recovery cost

Date: 2026-12-23 JST. Milestone ID: 1 (open). Starting revision: 405a5d67529209917fb1c06e6ba91213199590b1. Additional spending JPY 0.

## Search and identity

Public web queries: `distributed recovery checkpoint resource overhead`; `Clonos consistent causal recovery streaming dataflows Flink paper DOI resource overhead`; `Clonos fault tolerance streaming dataflows local recovery passive standby SIGMOD artifact`. Selected Clonos because P266 explicitly derives its in-flight logging from this work, but the canonical index contained no Clonos/DOI match. No exhaustive historical full-text deduplication. [University peer-review/publication metadata](https://research.tudelft.nl/en/publications/clonos-consistent-causal-recovery-for-highly-available-streaming-/) and [ACM-format author PDF](https://asterios.katsifodimos.com/assets/publications/clonos-sigmod2021.pdf) agree on DOI 10.1145/3448016.3457320, venue and authors; relevant Sections 2, 4, 5 and 7 and Figures 5–6 page images inspected. Metadata gives pages 1637–1650; author copy has 13 PDF pages, so do not claim byte identity. Thesis and alternate versions not counted.

## Method and recovery assumptions

Clonos extends Flink 1.7 with passive standbys, checkpoint state, buffered upstream records and replicated causal determinants. Replay uses stored nondeterministic outcomes; downstream tasks can provide the determinant history and duplicates are suppressed within the stream. Reliable FIFO channels and coordinated checkpoints are assumed. Section 5.3–5.4: a smaller determinant sharing depth saves overhead but a correlated loss of the log holders may force global rollback if surviving dependent operators lack the determinant. Section 5.5 describes additional downstream-system cooperation for external output; this is not a general guarantee for arbitrary side-effecting APIs. No proof checked by PDC.

## Original measurements and limitations

Section 7: cloud Kubernetes cluster, 150 Flink TaskManagers with two CPU cores and 2 GB memory each, three-node Kafka, HDFS; Nexmark plus synthetic workloads. Flink heartbeat interval/timeout tuned to 4/6 seconds, not production defaults. Figure 5 / Section 7.3 reports mean throughput penalties of 6% at sharing depth one and 7% at full depth; for Q7 full depth the penalty is 26%. Figure 6 / Section 7.4 reports the following illustrated recovery times (seconds): Q3 Clonos 10 vs Flink 87; Q8 3 vs 72; staggered synthetic failures 25 vs 103; concurrent synthetic failures 35 vs 135. These are figure annotations, not independent means or confidence intervals. Recovery endpoint includes backlog catch-up to latency within 10% of pre-failure value, not merely starting the standby. Synthetic failure comparison uses parallelism 5, graph depth 5, 5-second checkpoints, 100 MB per operator and three failures. The plots do not establish resource-matched deployment cost or cross-device user-task equivalence. Q4/Q5/Q7 recovery traces omitted because output is sparse. Repetition counts and per-trial raw data not verified; do not pool times with P266 or treat the four conditions as independent samples.

## Implications and counterevidence

Clonos is a relevant comparator family for H2, not an adopted baseline. The existing H2 concern about preparation and replay should include the custody of nondeterministic logs and standby capacity. A small migration payload can rely on expensive prepositioning or on log holders lost in the same failure domain as the old host. A faster standby switch does not establish useful continuation until backlog and correctness are addressed. Existing causal logging weakens novelty claims based on selective replay alone; whether an implementation can improve cost under equivalent task semantics remains untested. This is a source-specific extension of P266, not a new gate, H3 prerequisite or validated gap.

## Artifact boundary

[Public Clonos fork](https://github.com/delftdata/clonos) README and repository page identify Flink 1.7 prototype and Apache-2.0 root license. Exact experiment revision, artifact dependency licenses, cost parity and local execution feasibility not verified. No code obtained, built, executed or adopted. No paid API/cloud use.
