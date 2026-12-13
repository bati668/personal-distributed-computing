# P071/P072 source-version and artifact audit

Date: 2026-12-13 JST. Milestone ID: 1. Starting main: 117659457a20e20326fa845ad93dc8a279f6d171. Additional spending: JPY 0.

## Search and inclusion

Targeted remediation of two existing H2 comparators, not a new systematic search. Queries: `"UNIFICO" "10.1145/3640537.3641565" full text ACM`; `"H-Container" "10.1145/3524452" pdf ACM published`; `UNIFICO artifact zenodo 10567311 license`. Include primary institutional, publisher and author artifact records matching existing work identity. Exclude the VEE predecessor (already excluded in the original review), duplicate manuscripts and artifact DOI from paper counts. Prior extraction: [cross-ISA review](2026-12-04-heterogeneous-isa-migration.md) and [provisional adjudication](2026-12-13-m1-relevance-adjudication-p071-p080.md).

## P071 — H-Container (2022)

DOI: https://doi.org/10.1145/3524452. Both publisher landing and PDF requests failed. A newly inspected Manchester institutional copy explicitly identifies itself as an accepted author manuscript; its PDF cover and p.29 (zero-based PDF pages 0, 29) were visually inspected. The manuscript retains placeholder publication information internally. The separate Edinburgh institutional record identifies the same published work. No equivalence to the version of record established; retain current index evidence label.

Section 7.4/Table 5/Figure 28: original authors used t2.micro x86 and a1.medium ARM VMs plus a client in the same data center; measured inter-node latency approximately 0.488–0.519 ms and throughput 125 MB/s, with client latency varied using tc every 100 ms. Reported average Redis GET throughputs: fixed x86 17.72, fixed ARM 16.80, migration 21.09 thousand requests/s. Derived relative changes are 19.0% and 25.5%, respectively (rounded, descriptive). These are emulated mobility results on that setup, not a real mobile WAN or source-disappearance experiment, not evidence of independent reproduction. Section 7.3 pre-copy trades earlier state transfer for shorter service interruption; the reported added transformation time is not total migration cost. H2 comparisons must distinguish preparation, downtime and useful recovery. No new numerical criterion is proposed.

Sources:
- https://research.manchester.ac.uk/en/publications/h-container-enabling-heterogeneous-isa-container-migration-in-edg/
- https://pure.manchester.ac.uk/ws/files/223597078/main.pdf
- https://www.research.ed.ac.uk/en/publications/h-container-enabling-heterogeneous-isa-container-migration-in-edg/
- https://dl.acm.org/doi/10.1145/3524452 (inaccessible)
- https://dl.acm.org/doi/pdf/10.1145/3524452 (inaccessible)

## P072 — UNIFICO (2024)

DOI: https://doi.org/10.1145/3640537.3641565. Both publisher landing and PDF requests failed. Edinburgh's record identifies a CC-BY accepted author manuscript; PDF cover (zero-based page 0) visually confirmed peer-reviewed version, not established publisher version. Sections 5.3 and 6 distinguish aligning execution-state layout from rewriting architecture-specific checkpoint metadata and transmitting images over SSH. The reported mean runtime overhead up to 6% concerns the benchmark execution, not end-to-end migration speed. Prior review documents single-thread scope, separate x86/ARM hosts, -O1, three runs, disabled ASLR and no direct Popcorn migration timing comparison. No source-depth upgrade.

Newly inspected author artifact landing page: https://zenodo.org/records/10567311 (v1, 2024-01-25; DOI 10.5281/zenodo.10567311). Record declares CC BY 4.0. Archive inventory and published MD5 identifiers (not independently verified):
- figures.tar.gz: 542.8 kB; c6ea612b634bac1904f0e45586d75449
- llvm-unifico.tar.gz: 117.5 MB; 0393d75286c3ed0a90c136ac50f1a0ee
- unifico.tar.gz: 113.9 MB; 8071d5e96ef3451d2bc596708c521b68
- unificocc24-unifico.tar.gz: 17.0 GB; c81edab5b43dda86420435c231f5b2ad

Total listed 17.3 GB. The author describes the 113.9 MB archive as including experiment scripts, NPB, logs, plots and Dockerfile. A later zero-cost, data-only audit may be feasible without the 17 GB image; contents, file-level licenses and dependencies remain unverified. Record-level CC BY does not establish rights to every bundled component. No download, extraction, hash validation, code execution or adoption occurred. A later replot of supplied logs would be an artifact reanalysis, not independent reproduction. Actual cross-ISA runs require compatible systems and approved isolated execution; current isolation is not established.

Sources:
- https://www.research.ed.ac.uk/en/publications/unifico-thread-migration-in-heterogeneous-isa-cpus-without-state-/
- https://www.pure.ed.ac.uk/ws/portalfiles/portal/416254222/UNIFICO_MAVROGEORGIS_DOA23122023_AFV_CC_BY.pdf
- https://dl.acm.org/doi/10.1145/3640537.3641565 (inaccessible)
- https://dl.acm.org/doi/pdf/10.1145/3640537.3641565 (inaccessible)
- https://zenodo.org/records/10567311

## Interpretation and limits

The two papers address planned native execution migration, not arbitrary task semantics after loss of an untrusted borrowed host. Neither establishes H2. No new distinct papers, no index changes, no new scientific experiment, proof, or independent reproduction. This is a source provenance and artifact feasibility check, not a novelty assessment or adopted comparator. Human approval still required for milestone closure, comparator/protocol, licensing and isolated evaluation.
