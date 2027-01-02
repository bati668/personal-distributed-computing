# Remote backing-store availability versus source loss — P372 and P371

Date: 2027-01-02 JST. Milestone ID: 1 (open). Starting revision: 03a28512246a7d0e22b76eeda9d8f8d43e4d3198. Additional spending JPY 0. Evidence class: bounded literature screening and source reinspection, not a PDC experiment or adoption decision.

## Search and identity
Queries: `remote memory snapshot recovery disaggregated`; `Memtrade disaggregated memory clouds failure backup disk DOI evaluation eviction`; `FaaSnap remote storage snapshot section 6.7 network`; `Hydra resilient highly available remote memory erasure coding NSDI`; `"Hydra" "Resilient and Highly Available Remote Memory" DOI Lee FAST 2022`. Access date 2027-01-02. Selected Hydra because its explicit failure model provides a contrasting case to P371's reachable backing store. Memtrade and Redy were search leads only, not counted. P372 identity checked against 371 indexed works; the 2019 arXiv version is the same work. No DOI found in conference citation; retain null, not an arXiv identifier as a publication DOI. USENIX FAST 2022, pp. 181–198, ISBN 978-1-939133-26-7. Publisher errata search excerpt concerns acknowledgments; no full errata audit.

## 1. P372 — Hydra
[Proceedings PDF](https://www.usenix.org/system/files/fast22-lee.pdf), [publication metadata](https://www.usenix.org/conference/fast22/presentation/lee). Inspected §§3.3, 4.1, 5–7.1 and Figures 9–12; PDF pages (zero-based) 5, 8, 9 visually checked.

Method: Linux kernel remote-memory layer using Reed–Solomon coding and RDMA. Failure-recovery mode completes writes only after all k+r fragments are written; k intact reachable fragments suffice for decoding. Default k=8, r=2, additional read delta=1. 50 machines, 56 Gbps InfiniBand CloudLab, 64 GB DRAM per host, dual Xeon E5-2650v2, 32 virtual cores. Evaluated microbenchmarks plus VoltDB/TPC-C, Memcached and graph processing; independent repetition count not established. Comparators include local SSD backup and two-copy remote replication.

Figure 12b (remote failures, author-reported, microseconds):
| Method | Read median | Read p99 | Write median | Write p99 |
|---|---:|---:|---:|---:|
| SSD backup | 80.5 | 82.4 | 40.4 | 42.0 |
| Hydra | 5.9 | 9.8 | 5.5 | 8.8 |
| Replication | 4.5 | 8.3 | 4.6 | 8.3 |

Read p99 ratio 82.4/9.8 = 8.41. Default remote-memory footprint 10/8 = 1.25x payload versus 2x for two replicas (37.5% lower remote memory relative to replication, excluding other costs). This is not equal failure tolerance in all topologies. CodingSets lowers loss-event frequency without lowering expected lost volume in its model (§5). The authors explicitly exclude client-side network failure in §3.3. Neither data durability after total cluster loss nor resumption after disappearance of the executing client is established. Availability and persistence are distinct. [Artifact](https://github.com/SymbioticLab/Hydra) documents RDMA NICs, kernel/container prerequisites and an unused partition; license, dependencies, runnable environment and raw data not audited; no adoption or execution.

## 2. P371 — FaaSnap reinspection
[EuroSys 2022 PDF](https://www.sysnet.ucsd.edu/~voelker/pubs/faasnap-eurosys22.pdf), DOI 10.1145/3492321.3524270. §6.7 Figure 11, visually inspected PDF page 12. Twelve functions, EBS io2 (64K maximum IOPS, 1 GB/s maximum throughput), Firecracker/REAP/FaaSnap, three repetitions, execution-time means and SDs. Authors report FaaSnap using EBS 28% slower than its local NVMe result, but 2.06x faster than Firecracker and 1.20x faster than REAP on remote storage; exceptions to the REAP comparison are recognition, read-list and hello-world. No source-deletion or client disconnection test in this experiment. This is invocation time with reachable snapshots, not a user-session recovery or durability metric. The authors' cloud resources were not provisioned by this project.

## PDC interpretation (provisional)
Separate (a) retrieval from slower but reachable backing, (b) loss of a subset of redundant sources within a stated failure model, and (c) loss of every route to required state. In case (c), if a required state item is neither locally present nor reconstructible from surviving information, an otherwise fast prefetcher cannot guarantee recovery. For H2 include dependencies, permissions and pending external effects, not just bytes. For H3 local edit, durable custody and external acceptance remain distinct. A possible future comparison should report source reachability, prepositioned state, reconstruction route and actual resource cost under matched semantics; no new threshold, baseline or protocol modification here. Falsifier of a claimed residual gap: an existing local-first or checkpoint/replication method preserves equivalent useful work under the same stated cuts and costs. Novelty unknown. No experiment, independent replication or proof.
