# P006: Transparent Process Migration: Design Alternatives and the Sprite Implementation

- Year: 1991
- Authors: Douglis and Ousterhout
- DOI: [10.1002/spe.4380210802](https://doi.org/10.1002/spe.4380210802)
- Screening status: screened distinct work; not independently reproduced.
- Evidence depth: `publisher_abstract`.
- Source screening date: 2026-12-03.
- Provenance: [original research record, entry 2](../evidence/2026-12-03-state-and-interactivity.md).

## Source links

- [Source 1](https://doi.org/10.1002/spe.4380210802)

## Review scope and limitations

Publisher abstract inspected; detailed evaluation remained unavailable. Resource availability depends on workstation owners reclaiming their machines. Distinct from the 1988 architecture paper.

This card reorganizes the existing evidence; it does not report a new source review, experiment, or proof check. Detailed observations, search queries, and qualifiers remain in the linked evidence record. DOI status `as_recorded` means the value was transcribed from that record, not freshly revalidated during this migration.

## Follow-up method review — 2026-12-04

DOI: [10.1002/spe.4380210802](https://doi.org/10.1002/spe.4380210802). Updated evidence depth: `full_text_relevant_sections` (prior screening retained above).

The author-hosted journal PDF (pp. 770–771, 775–776; Table I) reports same-architecture migration and automatic eviction when a workstation is reclaimed. On SPARCstation 1, selecting/releasing an idle host takes 36 ms, migrating a null process 76 ms; fork/exec/wait with migration takes 81 ms versus 46 ms locally (no open files). The application benchmark compiles 276 kernel source files and links them. Exec-time migration avoids copying address-space contents, whereas later migration must flush modified pages and blocks. Residual home-machine dependencies prevent migration from protecting against home-machine failure. Orderly eviction is not sudden failure recovery.

See [follow-up evidence](../evidence/2026-12-04-amoeba-sprite-method-review.md), entry 4. No PDC experiment or independent reproduction.
