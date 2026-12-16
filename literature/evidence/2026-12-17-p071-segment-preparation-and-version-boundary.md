# P071 — segment preparation, migration scope and version lineage

Date: 2026-12-17 JST. Milestone ID: 1 (open). Starting revision: `d3661b6fa49498d053638a07ffc37bcd742400ee`. Additional spending: JPY 0.

## Selection and provenance

Targeted known-item remediation, not exhaustive search. Queries: "H-Container Xing 3524452 migration pre-copy dirty pages convergence Redis section 7.3 2022 manuscript"; "H-Container enabling heterogeneous ISA container migration edge computing github license checkpoint pre-copy". Include P071 primary institutional manuscript and project documentation; exclude alternate copies and project pages as new paper identities. Prior [paper card](../papers/p071-h-container-2022.md), [method review](2026-12-04-heterogeneous-isa-migration.md), [version audit](2026-12-13-p071-p072-version-and-artifact-audit.md), [relevance adjudication](2026-12-13-m1-relevance-adjudication-p071-p080.md) checked. New focus: scope of a single prepared edge segment and version lineage, not another Redis downtime extraction.

- DOI: https://doi.org/10.1145/3524452 ; published 2022-07-05 per https://www.research.ed.ac.uk/en/publications/h-container-enabling-heterogeneous-isa-container-migration-in-edg/ (early online 2022-03-28 per Edinburgh).
- Accepted manuscript: https://pure.manchester.ac.uk/ws/files/223597078/main.pdf ; inspected PDF zero-based pages 1, 8, 9 visually, including Fig. 7, sections 4–5 and first-page note. Publication placeholders remain in the manuscript. Publisher landing and PDF requests failed: https://dl.acm.org/doi/10.1145/3524452 and https://dl.acm.org/doi/pdf/10.1145/3524452. No source-depth upgrade.
- Author project summary: https://popcornlinux.org/thrusts/h-container/index.html . Direct tutorial wiki request failed; no implementation or license verification.
- Conference predecessor: https://doi.org/10.1145/3381052.3381321 ; https://conf.researchr.org/details/vee-2020/vee-2020-papers/7/Edge-Computing-the-Case-for-Heterogeneous-ISA-Container-Migration .

## Newly extracted scope boundaries

Sections 4–5 and Fig. 7 assume a client installed on the user's device, a cloud application repository, a single studied edge segment, an edge-local repository and an orchestrator. Deployment retrieves LLVM IR and creates migratable native binaries for the segment's supported ISAs. The orchestrator selects the destination and initiates state migration within that segment. Migration across the cloud/edge/end-user-device tiers is explicitly deferred; the authors suggest applicability but do not demonstrate it in the stated system model. The project's broad summary is not stronger evidence than this boundary.

The first-page note explicitly identifies VEE 2020 as the predecessor and names additions in the journal extension: Docker/live migration and evaluation on OCR, RANSAC and AWS. Counting the family once is justified for the existing conservative distinct-work index, but identical experimental content must not be inferred: the journal adds evaluation. The conference and journal results are neither two independent replications nor necessarily duplicate observations. No count change.

Prior review covers Redis on AMD EPYC/Cavium ThunderX1, 185/350/638 MB and emulated mobility on same-datacenter AWS VMs. These reported conditions are not a phone-to-edge or cross-administrative-domain test. No new measured result is extracted here.

## PDC interpretation (proposal only)

A comparator description should separate the following states rather than report one universal migration latency:
- prepared same-segment destination, with per-ISA executable and reachable control plane;
- previously unprepared compatible destination, with IR retrieval/compilation/deployment on the critical path;
- destination in another administrative domain, where authorization and repository/orchestrator availability may differ;
- carried endpoint during disconnection, where local runtime/data capacity may differ and remote preparation may be impossible.

These are candidate diagnostic distinctions, not approved workloads or thresholds. A possible H2 counterexample is that existing H-Container-style migration with adequate prepositioning already meets equivalent continuation semantics at lower total cost than a PDC-specific state representation. A possible H3 limitation is that the carried device cannot execute the necessary workload without the assumed preparation/control plane. Neither is tested. No assertion that H-Container cannot be extended to these scenarios or that PDC has a novel mechanism.

No new papers, experiment, independent reproduction, formal proof, baseline selection or major finding. No protected-path or holdout access/change. No paid API or cloud provisioning.
