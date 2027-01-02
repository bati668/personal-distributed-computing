# Demand-driven restoration: contention and reachability — P237 and P176

Date: 2027-01-02 JST (16:36 start). Milestone ID: 1 (open). Starting revision: 557437421d3971d1dca66d5cfac400a542dab781. Additional spending JPY 0. Bounded reinspection of two indexed works following the partial-replay record; no new paper or index edit.

## Search and source provenance

Queries: "bati668 personal-distributed-computing" (public search returned unrelated generic sources; authenticated connector access succeeded); "lazy restoration FaaSnap snapshot on demand paging first invocation prefetch serverless"; "post copy live migration application slowdown network page faults Hines Deshpande Gopalan 2009". Targeted known-item selection, not exhaustive coverage. Existing index contains 370 screened works and 290 unique populated normalized DOI strings; uniformly verified relevant count unknown. Prior [P237 evidence](2026-12-19-p237-reap-restore-locality.md), [P176 evidence](2026-12-10-rq2-migration-continuation-endpoints.md) and [P354](2027-01-01-p354-spice-snapshot-boundary.md) retained. Do not count alternative preprints or VEE version separately.

## P237 — REAP under shared restoration load

[Conference-format PDF](https://ustiugov.github.io/assets/files/REAP_ASPLOS21.pdf), DOI 10.1145/3445814.3446714. Inspected §§6.3–7.2 and figures 7–9, visually checked PDF indices 9–10. Earlier record covers single-invocation latency and amortization. New extraction focuses on Figure 9: mean per-instance time from snapshot loading through one helloworld invocation, with simultaneous independent arrivals on one server, in ms.

| Concurrent arrivals | Baseline snapshots | REAP |
|---:|---:|---:|
| 1 | 232 | 60 |
| 2 | 405 | 96 |
| 4 | 442 | 149 |
| 8 | 745 | 185 |
| 16 | 1256 | 522 |
| 32 | 2787 | 730 |
| 64 | 6435 | 1063 |

Ratios from printed figure: 1063/60 = 17.72 (REAP 64 vs 1 arrival); 6435/1063 = 6.05 (baseline vs REAP at 64). Relative improvement can coexist with much longer absolute latency. Section 6.5 prose states 70 ms for one arrival, unlike figure's 60 ms; using 70 yields 15.19, not 17.72. Preserve disagreement; no raw-data reconciliation. Authors report SSD saturation from concurrency 16, not a universal threshold. 48 logical cores, measured 850 MB/s peak SSD bandwidth per §6.5; earlier §4/6 methods identify Xeon E5-2680 v3, 256 GB RAM, SATA SSD, Ubuntu 18.04, one vCPU/256 MB guest. Repetition count and confidence intervals for Figure 9 not established. A mean across simultaneous instances is not a tail quantile or independent workload replication. No WAN or remote storage measurements here. §7.1 discusses remotely stored snapshots as a possible extension and estimates misprediction fraction near the Figure 5 unique-page metric (3–39%); not a measured remote traffic fraction. §6.3 notes different video aspect ratios can alter the allocation pattern and diminish benefits. Do not equate initialized stateless function execution with arbitrary task-state restoration.

## P176 — network faults versus readiness

[Author-hosted journal-format PDF](https://kartikgopalan.github.io/publications/hines09postcopy_osr.pdf), DOI 10.1145/1618525.1618528 (existing bibliographic record, publisher access not reverified). Relevant §§1, 3, 5.1–5.2; visually checked PDF index 8. Xen over gigabit LAN with network-accessible storage. Table 2: for synthetic sequential working sets of 8/16/32/64/128 MB, network faults as percent of faults with prepaging are 2/4/4/3/3 versus active pushing 15/13/13/10/9. At 8 MB this is 13 percentage points fewer; not 87% less transfer or wall time. At 256 MB table reports 3% network and 98% minor, sum 101% (rounding or source inconsistency unresolved). Nearby text misreferences Table 14 and gives ambiguous wording; rely on printed table, not inferred correction. Sequential stress access favors prefetch; this cannot establish actual network fault rates for arbitrary work. Raw runs, source license, sample independence and uncertainty not audited. Post-copy may resume while pages still depend on source; source failure and destination failure during transfer are distinct from temporary delay. No new migration timing result for PDC.

## RQ2/RQ3 interpretation

Separate (a) destination process ready, (b) first correct useful operation, (c) all state necessary for the chosen continuation horizon available without the departing source. Shared backing store and local cached pages may reduce (a)/(b), but prefetch accuracy does not guarantee (c). In a stylized serial critical path with k uncached blocking reads of independent equal round-trip latency L, the added waiting term is k*L before service/transfer overhead. This conditional arithmetic assumes no overlap and is not an estimate for parallel IO or a PDC measurement. If required missing state has no reachable alternative, the corresponding continuation may fail rather than merely become slow. A fast initial operation is insufficient to establish safe source retirement. An optimized prefetch comparator remains a competing explanation for H2; absolute per-task delay and failed continuation under shared load matter separately from relative speedup. No change to fixed H3 M0–M2 fixture, evaluation criteria, baseline, hypothesis or protocol. No candidate, experiment, independent reproduction, new formal proof or novelty claim.
