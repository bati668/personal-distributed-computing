# P073 — HEXO phase prediction and shared-memory capacity boundary

Date: 2026-12-16 JST. Milestone ID: 1 (open). Starting revision: `43b6007d1d3035d2ee4efbd54b0c4e15116327b5`. Additional spending: JPY 0.

## Scope and retrieval

Targeted supplement to [P073](../papers/p073-hexo-2024.md), the [original review](2026-12-04-portable-runtime-checkpoints.md), and the [December 13 dependency audit](2026-12-13-p073-migration-dependency-audit.md). This pass asks whether placement decisions remain informative when workload behavior changes, and whether independent board capacity can be inferred from connected execution. It does not repeat the earlier migration timing extraction or add a new work.

Search queries on 2026-12-16: '"HEXO: Offloading Long-Running Compute- and Memory-Intensive Workloads" 10.1109/TCC.2024.3482178 pdf published'; '"HEXO" offloading embedded systems source code artifact energy evaluation KTH'. Inclusion limited to matching primary institutional/author/publisher sources; the HPDC 2019 predecessor and thesis are not additional work identities. IEEE TCC 12(4), 1415–1432, published 2024-10-16 according to Edinburgh, DOI 10.1109/TCC.2024.3482178. Edinburgh PDF (19 pages including cover), visually inspected zero-based pages 1, 9, 10, 12, 13, 16. Author-version footer explicitly distinguishes this from the final edited version. Manchester search result likewise labels its copy an accepted manuscript. DOI resolution failed, and IEEE Computer Society landing returned no article body. Keep the existing manuscript/metadata depth label.

- https://doi.org/10.1109/TCC.2024.3482178
- https://www.research.ed.ac.uk/en/publications/hexo-offloading-long-running-compute-and-memory-intensive-workloa/
- https://www.pure.ed.ac.uk/ws/portalfiles/portal/482122876/OlivierEtalIEEETCC2024HEXOOffloadingLong-running.pdf
- https://pure.manchester.ac.uk/ws/portalfiles/portal/347804852/hexo-tcc.pdf (search excerpt)
- https://www.computer.org/csdl/journal/cc/2024/04/10720200/215PAl5fP68 (body unavailable)
- https://popcornlinux.org/thrusts/hexo/index.html (author project page)
- https://github.com/ssrg-vt/popcorn-compiler/tree/hermit-master (linked by project; web retrieval failed, not a verified complete HEXO artifact)

## Source observations

Accepted manuscript p.9 (scheduling design), p.12 (V-D), p.16 (VI-C, Figs. 24–25):
- On the Xeon/LePotato NPB setup, regression of instruction rate and last-level cache reference/miss rates against slowdown yielded reported r=0.95, R²=0.90. The inspected passages do not establish held-out prediction error or performance on changing phases of a task. The scheduler samples host counters at one-second intervals and initially runs jobs on the server.
- Returning a job uses the inverse of the original estimated slowdown rather than monitoring it on the board; the authors explicitly qualify this assumption for dynamically changing workloads, which their macrobenchmarks did not exhibit. Migration also needs a guest migration point (p.10), distinct from the time of a scheduler decision. No bound on that delay is extracted here.
- In the separate Netswap Raspberry Pi 4 setup, a synthetic workload with fixed 4x slowdown and varied working set reaches the point of diminishing throughput return near 9 GB for one board; the three-board configuration fails from 10 GB because server free RAM cannot satisfy swaps. Energy gains disappear around 5 GB, before throughput gains. These are source-specific workload and cluster limits, not capacities of arbitrary phones or portable-device recommendations.

## Interpretation for PDC (unvalidated)

Complement the existing [adaptation gap](../research_gaps/2026-12-06-adaptation-switching-cost.md) and [checkpoint gap](../research_gaps/2026-12-04-portable-runtime-checkpoint-gaps.md). A placement estimate made before a task changes phase need not characterize its remaining work. Future comparator discussion should distinguish static versus phase-changing public workloads with matched outputs, report prediction errors and migration-point wait separately from transfer/recovery, and account for shared remote memory that is unavailable upon departure. A board's connected working-set capacity is not its independent offline capacity; adding boards can consume the same upstream resource rather than increasing available memory independently. These are bounded implications, not proof that HEXO fails on a PDC workload or a claim of novelty. Existing adaptive placement with ordinary checkpointing may suffice. No new gap criterion, comparator adoption, threshold, or protocol modification.

No code downloaded or executed; no license or full artifact feasibility verified. No raw regression observations, held-out error estimate, or source loss experiment independently checked. No new paper, index update, experiment, formal proof, or independent reproduction.
