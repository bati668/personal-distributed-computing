# P011 — Clone-only speedup versus returned application results

Date: 2026-12-30 JST. Milestone ID: 1 (open). Starting revision: `e0e494af27c903fb4039a6d2aa2f3a81565f5480`. Additional spending JPY 0.

## Search and source identity

Queries: "CloneCloud elastic execution mobile cloud 2011 migration reintegration execution time Figure 9 Chun"; "CloneCloud execution time migration reintegration transfer results EuroSys 2011". Accessed 2026-12-30. Chun et al., CloneCloud: Elastic Execution between Mobile Device and Cloud, EuroSys 2011, pp. 301–314. [DOI](https://doi.org/10.1145/1966445.1966473), [institutional publication metadata](https://snu.elsevierpure.com/en/publications/clonecloud-elastic-execution-between-mobile-device-and-cloud/), [author-hosted proceedings PDF](https://www.cis.upenn.edu/~mhnaik/papers/eurosys11.pdf). Relevant sections 3.2, 4, 6, Table 1 and Figs. 8–9; visually inspected PDF pages 10–11 (one-based). No raw data or executable artifact obtained. Inclusion: already indexed peer-reviewed work, inspect the actual outcome boundary. No alternate version added. Earlier [method review](2026-12-04-offload-method-review.md) and [merge/concurrency audit](2026-12-26-p011-clonecloud-merge-cost-and-concurrency.md) cover placement, merging and blocking; this follow-up specifically quantifies the distinction between clone-only runtime and distributed runtime, and the separately reported preparation. Scoped filename and related-record check, not exhaustive semantic deduplication.

## Source results and transparent derived ratios

Section 6, Table 1, Fig. 8: three Android applications with three input sizes; HTC G1 and Xeon clone, Wi-Fi 69 ms / 6.6 Mbps, 3G 680 ms / 0.4 Mbps; five runs per reported measurement. For the largest inputs:

| Workload | Phone-only mean (s) | Clone-only mean (s) | Phone/clone ratio (derived) | Distributed Wi-Fi speedup (Fig. 8) | Distributed 3G speedup (Fig. 8) |
|---|---:|---:|---:|---:|---:|
| Virus scan 10 MB | 579.5 | 22.5 | 25.76 | 12 | 7.0 |
| Image search 100 images | 2122.1 | 79.2 | 26.79 | 20 | 16 |
| Behavior profiling depth 5 | 302.7 | 10.9 | 27.77 | 10 | 5.5 |

Ratios are calculated from published means, not new samples or speedup confidence intervals. Figure labels are rounded. The authors distinguish clone-only runtime as a lower-bound comparison in their setting from distributed execution. Section 4 describes state return and reintegration into the phone process; Fig. 8 reports application execution rather than clone-only compute. Section 6 includes reference repair and state transport in reported migration costs. The scope is therefore stronger than a server-compute-only benchmark; it still does not establish durable user artifact retrieval after the borrowed host is lost, independent output verification, notification delivery or external acceptance.

Section 6 separately reports JChord static analysis averaging 23 s per application on a desktop and ILP construction/solution under 1 s. Section 4 assumes synchronized clone state and precomputed partitions, with a node manager responsible for synchronization and provisioning. A full cold-start provisioning/synchronization/profile cost and the frequency with which such preparation can be reused are not quantified in the inspected sections. Do not add the 23 s to every task or equate it with total preparation; it is an application-level reusable cost in the source setup.

## PDC interpretation (provisional, not a source result)

For a bounded future H1/H2 comparison distinguish (1) isolated remote computation, (2) actual application result delivered and usable, (3) quality-checked recoverable task output under the approved failure model. For shared preparation P and N completed equivalent uses, P/N is an illustrative amortized resource-time allocation, not necessarily additional user-visible elapsed time; overlapping work must not be double-counted and unsuccessful uses/costs must remain visible. Disclose warm/cold state, cache assumptions and what survives departure. A faster remote processor does not establish lower task-level overhead or a novelty claim. CloneCloud itself is positive prior art for end-to-end state return under its assumptions. The historical device/network values cannot establish modern PDC performance. No new evaluation metric or threshold adopted; no comparator/license adoption, experiment, proof, promotion, or code changes.
