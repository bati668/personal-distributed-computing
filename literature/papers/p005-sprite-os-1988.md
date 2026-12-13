# P005: The Sprite Network Operating System

- Year: 1988
- Authors: Ousterhout et al.
- DOI: [10.1109/2.16](https://doi.org/10.1109/2.16)
- Screening status: screened distinct work; not independently reproduced.
- Evidence depth: `abstract_metadata`.
- Source screening date: 2026-12-03.
- Provenance: [original research record, entry 1](../evidence/2026-12-03-state-and-interactivity.md).

## Source links

- [Source 1](https://doi.org/10.1109/2.16)
- [Source 2](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1987/6229.html)

## Review scope and limitations

Abstract and metadata only; quantitative evaluation was not extracted. The technical-report version and journal paper are one work for counting purposes.

This card reorganizes the existing evidence; it does not report a new source review, experiment, or proof check. Detailed observations, search queries, and qualifiers remain in the linked evidence record. DOI status `as_recorded` means the value was transcribed from that record, not freshly revalidated during this migration.

## Follow-up method review — 2026-12-04

DOI: [10.1109/2.16](https://doi.org/10.1109/2.16). Updated evidence depth: `preprint_full_text_relevant_sections_published_metadata` (prior screening retained above).

The November 19, 1987 author-format version (sections 2.3 and 5, Fig. 8) describes migration to idle workstations and a shared file namespace. The Andrew composite workload uses concurrent diskless Sun-3/75 clients and compares against a single disk-equipped cached client; client caches may grow to 4 MB. The reported server-load comparison with NFS is workload-specific. Location-dependent kernel calls still go to a home machine. Not a test of disconnected work or source-host loss.

See [follow-up evidence](../evidence/2026-12-04-amoeba-sprite-method-review.md), entry 3. No PDC experiment or independent reproduction.

## Follow-up journal-source review — 2026-12-14

Evidence depth: `full_text_relevant_sections` (university-hosted journal-format scan, pp.23–36; publisher byte identity not established). [Evidence](../evidence/2026-12-14-p005-journal-migration-durability-audit.md), entry 1. The 190 ms minimal-process migration excludes dirty-page and demand-load costs of larger processes; four concurrent compilation jobs compare one host against distributed hosts. Backing files remove the previous execution host from demand paging, but machine-dependent calls retain home-node dependency. Delayed file-write acknowledgment does not establish crash durability. Automatic target selection and eviction were still under development in the 1988 description. No new work, experiment, baseline selection or independent reproduction.
