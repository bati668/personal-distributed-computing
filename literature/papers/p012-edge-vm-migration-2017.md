# P012: Fast Transparent Virtual Machine Migration in Distributed Edge Clouds

- Year: 2017
- Authors: Chaufournier et al.
- DOI: [10.1145/3132211.3134445](https://doi.org/10.1145/3132211.3134445)
- Screening status: screened distinct work; not independently reproduced.
- Evidence depth: `abstract_only`.
- Source screening date: 2026-12-03.
- Provenance: [original research record, entry 8](../evidence/2026-12-03-state-and-interactivity.md).

## Source links

- [Source 1](https://doi.org/10.1145/3132211.3134445)
- [Source 2](https://research.ibm.com/publications/fast-transparent-virtual-machine-migration-in-distributed-edge-clouds)

## Review scope and limitations

Abstract-level screening of MPTCP-assisted VM migration. No independent reproduction or guarantee under disconnection or incompatible execution hosts.

This card reorganizes the existing evidence; it does not report a new source review, experiment, or proof check. Detailed observations, search queries, and qualifiers remain in the linked evidence record. DOI status `as_recorded` means the value was transcribed from that record, not freshly revalidated during this migration.

## Follow-up method review — 2026-12-04

DOI: [10.1145/3132211.3134445](https://doi.org/10.1145/3132211.3134445). Updated evidence depth: `full_text_relevant_sections` (prior screening retained above).

Proceedings PDF section 4 and Fig. 8–9 inspected on 2026-12-04. Public cloud 195 migrations; lab comparison uses two paths for MPTCP versus one for TCP. Memory-transfer gains must not be confused with full-state transfer or downtime; early tests assume shared disk, full-disk transfer evaluated separately, and hot-skip gains are simulated.

See [follow-up evidence](../evidence/2026-12-04-cloudlet-and-edge-migration-review.md), entry 2. No PDC experiment or independent reproduction.
