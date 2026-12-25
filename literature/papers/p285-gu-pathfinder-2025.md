# P285 — Scalable and Accurate Application-Level Crash-Consistency Testing via Representative Testing

Gu et al., Proceedings of the ACM on Programming Languages 9 (OOPSLA1), Article 97, April 2025. DOI [10.1145/3720431](https://doi.org/10.1145/3720431). Accessed 2026-12-25. [Author manuscript](https://arxiv.org/pdf/2503.01390), [SIGPLAN table of contents](https://www.sigplan.org/OpenTOC/oopsla25-1.html). DOI corroborated by manuscript and the SIGPLAN publisher-link target; publisher and DOI resolver unavailable during this run. The 2026 PLDI presentation is not another paper.

Relevance: RQ2/RQ3; testing application recovery rather than merely mounting intact storage. Pathfinder groups traced updates to reduce crash-state exploration; the recovery oracle still determines whether a tested state passes. The authors explicitly report two missed known faults because the recovery checker did not signal memory leaks. Neither permanent host loss nor an isolated carried device is evaluated. Evidence depth: relevant manuscript sections inspected, publication metadata cross-checked; not independently reproduced.

See [method and oracle audit](../evidence/2026-12-25-p285-pathfinder-oracle-false-negatives.md). No implementation or baseline adopted.
