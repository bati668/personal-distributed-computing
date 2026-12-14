# M1 relevance adjudication — P151–P160

Date: 2026-12-14 JST. Milestone ID: 1 (open). Starting revision: 2d3682923666262269fddab263073cbfb24b5289. Additional spending: JPY 0.

## Scope and selection
Continue the sequence after P141–P150. Read ten indexed cards and their seven historical evidence records at the starting revision. Fresh source inspection is limited to P151 and P159; the remaining eight dispositions rely on earlier recorded method inspection, not fresh independent verification. Provisional inclusion means an identifiable published work with a documented mechanism, evidence or comparison boundary relevant to a research question; it is not an eligibility-rule change, uniform systematic verification or H1–H3 confirmation. No additional work or version counted. Targeted queries: "Remus high availability asynchronous virtual machine replication network latency checkpoint buffering 2008 Cully"; "Efficient synchronization of state-based CRDTs Enes back propagation redundant state CPU bandwidth evaluation ICDE 2019". Opened publisher HTML for P151 and author-hosted published PDF for P159; rendered PDF page 8 (zero-based; printed p. 156) inspected. Search not exhaustive.

| ID | Disposition / relation | Evidence and boundary |
|---|---|---|
| P151 | Provisional include, RQ2/RQ3 | Remus, NSDI 2008, DOI unconfirmed. Fresh published HTML §§2.2, 3.1–3.4. Output commitment and VM replication are established; fail-stop pair and no general partition fencing. |
| P152 | Provisional include, RQ2/RQ3 | Rollback-recovery survey, DOI 10.1145/568522.568525 (secondary metadata). Historical survey §§2.3, 4. Output commitment, logging and stable-storage assumptions; not a new experiment. |
| P153 | Provisional include, RQ2/RQ3 | RPC, DOI 10.1145/2080.357392 (secondary metadata). Historical §§3–4, Cedar/Ethernet timing; ambiguous failed-call outcome is prior art, not a persistent cross-device guarantee. |
| P154 | Provisional include, RQ3 | ECAC, DOI 10.1145/3714393.3726520. Historical published §§4.2, 5.2; abstract model of causal authorization and subsequent revocation, not a device trial or irreversible external-effect guarantee. |
| P155 | Provisional include, RQ3/RQ2 | ConLoc, DOI 10.1109/TSE.2024.3477723. Historical manuscript and institutional metadata; four cloud processes, mixed versus all-strong consistency; no mobile custody or departure test. |
| P156 | Provisional include, RQ3 | Dynamic CRDT memory, DOI 10.1145/3358504.3361231. Historical accepted manuscript; temporary disconnection delays reclamation, permanent unexpected departure left open. |
| P157 | Provisional include, RQ3 | CRDT stability, DOI 10.1145/3426182.3426183. Historical accepted manuscript; notification/log-size tradeoff, not a hard byte bound; image access previously failed. |
| P158 | Provisional include, RQ2/RQ3 | Delta-state CRDT, DOI 10.1016/j.jpdc.2017.08.003. Historical publication PDF; durable state and eventual healing assumptions, full-state fallback requires surviving state. |
| P159 | Provisional include, RQ3 | Efficient synchronization, DOI 10.1109/ICDE.2019.00022. Fresh publication-form PDF §V-C, Figs. 11–12. Optimized delta sync is a serious comparator; application benchmark is not device/host-loss evidence. |
| P160 | Provisional include, RQ3 | Fair reconciliation, DOI 10.4230/LIPIcs.DISC.2026.32. Historical published paper, fixed replicas and temporary partition; no guarantee of preserving a unique state on a lost host. |

Historical records: [P151](2026-12-08-rq2-rq3-migration-output-commit.md), [P152–153](2026-12-08-rq2-rq3-output-commit-rpc.md), [P154](2026-12-08-rq3-ecac-local-first.md), [P155](2026-12-08-rq3-conloc-guardts.md), [P156–157](2026-12-08-rq3-causal-stability-churn.md), [P158–159](2026-12-08-rq3-delta-state-rejoin.md), [P160](2026-12-08-rq3-elastic-replication-fairness.md).

## Fresh extraction: configured versus achieved protection frequency (P151)
[Published HTML](https://static.usenix.org/event/nsdi08/tech/full_papers/cully/cully_html/), §3.3 SPECweb2005. Three benchmark VMs on distinct physical machines; 1 GB protected web VM, 640 MB application and client VMs, 2 GB web/backup hosts. Highest qualifying e-commerce scores reported by authors, not random repeated samples. Memory dirtied by the guest may take longer than the target epoch to replicate, and outgoing packets wait for replica acknowledgment.

| Configured checkpoints/s | Achieved mean checkpoints/s | Target interval ms (derived) | Mean interval ms (reported) |
|---:|---:|---:|---:|
| 10 | 9.98 | 100 | 100 |
| 20 | 16.38 | 50 | 61 |
| 30 | 20.25 | 33.33 | 49 |
| 40 | 23.34 | 25 | 43 |

At the last configuration the achieved rate is 23.34/40 = 58.35% of target. Reciprocal mean frequency gives about 42.84 ms, consistent with the rounded 43 ms; this is an inter-checkpoint time scale, not a measured end-to-end response time or a tail guarantee. The 512 MB kernel-compile experiment is distinct from the 1 GB SPECweb configuration; do not merge its overheads with these values as paired observations. No PDC replication, application execution, or fault-rate inference. Implication: configured recovery/replication settings cannot substitute for observed acknowledgement, transfer and useful continuation time. §3.4 discusses potential throttling and compression; this is not evidence that an optimized modern implementation has the same bottleneck.

## Fresh extraction: contention dependence (P159)
[Published-form PDF](https://vitorenes.org/publication/enes-efficient-synchronization/enes-efficient-synchronization.pdf), §V-C, Figs. 11–12 (printed p. 156, image checked). Retwis benchmark: 10,000 users, 30,000 CRDT objects, 50 replicas in partial mesh with four neighbors each, skew parameter 0.5–1.5. The authors compare classic delta with BP (avoid back-propagation) plus RR (remove redundant state). At low skew the classic method approaches the optimized one. At skew 1.25 in the latter half of the run, source reports per-node transmission 1.46 to 0.06 GB/s and memory 1.58 to 0.62 GB. Arithmetic reductions from rounded source values are 95.89% and 60.76%, respectively. These are the paper's reported transmission metric and memory footprint, not independently verified physical link throughput or persistent storage. Figure 12 uses percentage CPU overhead, not an absolute CPU-time measure; no raw traces, repetition count or confidence intervals extracted for this benchmark. Do not generalize the high-skew point to low-contention workloads or mobile energy. The published PDF is author-hosted; publisher byte identity not checked. No code/license/build adoption. 

## Interpretation
P151 shows a protection cost tied to mutation rate and replication throughput; P159 shows that semantic delta optimization already avoids substantial redundant propagation in some workloads, but its benefit is workload-dependent. They are different studies, not a head-to-head comparison. A PDC comparison should account for the rate of state production, network conditions, update overlap, and the difference between local progress, acknowledged recoverability and externally accepted effects. A smaller delta alone is not novel; no evidence here that semantic task state outperforms optimized alternatives at equivalent task correctness. These are provisional literature interpretations, not a new evaluation criterion, protocol, baseline adoption or scientific result.

Index unchanged: 202 distinct screened entries; 162 distinct populated DOI strings; 161 published-relevant-section labels and 41 manuscript-plus-metadata labels; first 100 split 81/19. Ten provisional relevance judgments added to the prior recorded 150 (160 cumulative); uniformly verified relevant count remains unknown. No new indexed works, no independent reproduction, no new proof, no milestone closure.
