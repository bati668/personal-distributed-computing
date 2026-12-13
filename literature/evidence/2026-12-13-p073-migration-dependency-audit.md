# P073 — migration timing, dependency and energy audit

Date: 2026-12-13 JST. Milestone ID: 1 (open). Starting revision: `04be1a7280cd68d64f3b7f7b3bc3295942754f7e`. Additional spending: JPY 0.

## Retrieval and identity

Olivier et al., HEXO, IEEE Transactions on Cloud Computing 12(4), 1415–1432 (2024), DOI 10.1109/TCC.2024.3482178. Targeted remediation of the existing [P073 card](../papers/p073-hexo-2024.md), not another systematic database sweep. Queries: "HEXO Offloading Long-Running Compute Memory Intensive Workloads Olivier 2024 Netswap postcopy 10.1109/TCC.2024.3482178 pdf"; '"10.1109/TCC.2024.3482178" IEEE 1415 1432 pdf'; '"HEXO" "3482178" ieeexplore IEEE Xplore document'; "HEXO Olivier Netswap github artifact unikernel". Accessed Edinburgh's accepted manuscript (19 PDF pages including cover; article pages 1–18), with visual inspection of PDF indices 10, 11, 13, 14, 15. Institutional publication metadata confirms pagination and date, but the DOI resolver and Manchester PDF direct retrieval failed. Manchester search excerpts independently identify that copy as accepted manuscript. Publisher final body and byte identity remain unverified; no evidence-depth upgrade. Edinburgh labels the manuscript CC-BY; no software or data license established. No artifact retrieved or executed. Preliminary HPDC 2019 version remains excluded from additional counts.

- https://doi.org/10.1109/TCC.2024.3482178
- https://www.research.ed.ac.uk/en/publications/hexo-offloading-long-running-compute-and-memory-intensive-workloa/
- https://www.pure.ed.ac.uk/ws/portalfiles/portal/482122876/OlivierEtalIEEETCC2024HEXOOffloadingLong-running.pdf
- https://research.manchester.ac.uk/files/347804852/hexo-tcc.pdf

## Fresh method extraction

Accepted manuscript pp. 10–11, 13–15, Table II and Figs. 9, 14, 20–21 (source results, not PDC measurements):

- Planned full checkpoint: Blackscholes 612 MB, checkpoint creation 6.3 s on Xeon versus 70 s on the board (100 Mb/s Ethernet; SD storage). Transfer alone takes nearly a minute.
- Post-copy, triggered halfway through jobs: Blackscholes overhead falls 40% server-to-board and over 70% in reverse. FT and IS need the full working data; server-to-board advantage largely disappears and IS can worsen. Figure 14 includes post-resume overhead, not downtime alone.
- Destination execution resumes before memory transfer finishes. Proactive pulling competes with application work; source RAM remains occupied while needed pages remain. Netswap may keep pages remotely even after migration. Guest socket migration is unsupported.
- Netswap (separate 1 Gb/s Raspberry Pi 4 setup, 2 GB RAM, 1.5 GB free): one Xeon plus three boards versus one Xeon improves NPB-MG-40itr throughput by 4% but decreases energy efficiency (Fig. 21). Macrobenchmark memory limits were artificially constrained. Synthetic working sets ranged 2–11 GB.

## Interpretation and unresolved boundary

The earlier [P073–P075 evidence](2026-12-04-portable-runtime-checkpoints.md) and [gap note](../research_gaps/2026-12-04-portable-runtime-checkpoint-gaps.md) already identify dependency and hardware confounds. This audit adds explicit directional migration costs and a negative energy-efficiency example, and refines the timing distinction. For future H2/H3 protocol discussion, distinguish a destination becoming runnable, useful correct work resuming, and the source becoming safely dispensable. The last event may never occur while remote memory is needed. This is a design implication, not observed recovery failure: no forced source loss or WAN disconnection experiment was reproduced. Planned migration with source availability must not be equated with unplanned host departure. Also report energy per completed equivalent job alongside throughput; a positive throughput delta need not mean better resource efficiency. No new metric threshold, baseline, algorithm or formal protocol adopted.

No new distinct papers, no independent reproduction, no scientific experiment, no validation or promotion.