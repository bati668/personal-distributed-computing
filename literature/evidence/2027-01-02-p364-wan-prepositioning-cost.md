# P364 — WAN prepositioning and evacuation cost

Date: 2027-01-02 JST. Milestone ID: 1 (open). Start: 7aafd3462195e76d7257dd62304c088b3013a5f1. Additional spending: JPY 0.

## Search and inclusion

Targeted search strings: "WAN virtual machine evacuation migration"; '"A WAN-Optimized Live Storage Migration Mechanism" Hirofuchi pdf 39.7 caching workload'; "Hirofuchi Tsugawa WAN optimized live storage migration 2013 39.7 pre cache performance disk blocks pdf". Follow-up to [P363](2027-01-02-p363-eviction-vs-migration-completion.md). Inclusion: peer-reviewed measured whole-VM WAN migration with prepositioning ablation and identifiable preparation/failure assumptions. Publisher [metadata](https://www.jstage.jst.go.jp/article/transinf/E96.D/12/E96.D_2663/_article) confirms DOI and venue. Retrieved indexed [publisher PDF text](https://www.jstage.jst.go.jp/article/transinf/E96.D/12/E96.D_2663/_pdf#page=7), sections 2–4 and 6–7. Direct PDF and [author copy](https://takahiro-hirofuchi.github.io/assets/article/201312-ieice-hirofuchi.pdf) opens failed; screenshot attempts for PDF pages 7 and 8 failed. No visual verification; exact numerical values below are from textual tables/prose, not digitized plots. Starting index contained neither normalized title nor DOI and no Hirofuchi match in serialized entries; no second version added. This is a targeted follow-up, not exhaustive semantic deduplication or systematic retrieval census.

## Source observations (1)

Sections 3–4: xNBD+ moves changed disk blocks ahead of migration using available bandwidth; epoch metadata is checked at migration to distinguish fresh from stale cached blocks. Remaining disk blocks are retrieved by postcopy. VM configuration: one vCPU, 512 MB memory, 4 GB virtual disk; QEMU 1.2.1, Linux 2.6.32 KVM; configured acceptable downtime 1 s (not measured downtime); 10 s epoch interval. Emulated default WAN 100 ms RTT, 1 Gbps. Real WAN from AIST Tsukuba to University of Florida, about 180 ms RTT, measured TCP throughput varying 2–32 Mbps (section 4.4.2).

| Real WAN workload | xNBD+ pre-cache | xNBD no pre-cache | Native QEMU storage migration |
|---|---:|---:|---:|
| Kernel compile | 39.7 s | 394.0 s | 1590.5 s |
| pgbench | 88.9 s | 654.1 s | did not finish |

Values describe total migration after initiation, not full lifecycle cost or time until useful application output. The pre-cache comparison isolates the configuration change more closely than the QEMU comparison, which also changes storage migration algorithm. Derived reduction for kernel compile against xNBD without pre-cache: 1 - 39.7/394 = 89.9%. Against QEMU: 97.5%. Repetition counts, raw samples, independent repetitions and uncertainty not established. Section 4 discusses periodic traffic and resource contention; no total lifecycle preparation-byte/energy cost extracted. The configured epoch interval is not a maximum recovery lag guarantee.

Section 6.1.2 explicitly discusses storage I/O blocking if WAN connectivity is lost during postcopy; suggested suspension/restart depends on eventual connectivity and remaining state availability. The evacuation assumes source and network survive long enough to transfer all necessary state. Section 6.1.3 distinguishes evacuation from backup. No abrupt irreversible source-loss experiment or application-level external-effect correctness established. No measured deadline-success distribution. Code availability, license, build and raw data not audited.

## Interpretation

A strong VM comparator can exploit prior placement, so H2 must not compare a warm task-state candidate solely against cold whole-VM migration. Quantify preparation traffic and storage retention, pending dirty working set, triggered transfer, useful continuation and source independence separately under matched failure and task semantics. Prepositioning shifts work earlier rather than necessarily eliminating it. See [provisional gap](../research_gaps/2027-01-02-rq2-prepositioning-amortization.md). No threshold, baseline or hypothesis change; no new experiment, proof, independent reproduction or novelty finding.
