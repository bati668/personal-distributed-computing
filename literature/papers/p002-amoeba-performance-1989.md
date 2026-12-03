# P002: Performance of the Amoeba Distributed Operating System

- Year: 1989
- Authors: van Renesse et al.
- DOI: [10.1002/spe.4380190303](https://doi.org/10.1002/spe.4380190303)
- Screening status: screened distinct work; not independently reproduced.
- Evidence depth: `preliminary_screening_depth_unspecified`.
- Source screening date: 2026-12-03.
- Provenance: [original research record, entry 2](../evidence/2026-12-03-foundations.md).

## Source links

- [Source 1](https://doi.org/10.1002/spe.4380190303)

## Review scope and limitations

Historical RPC performance. The original screening record does not specify full-text review depth; its hardware and network results are not directly comparable with contemporary WAN workloads.

This card reorganizes the existing evidence; it does not report a new source review, experiment, or proof check. Detailed observations, search queries, and qualifiers remain in the linked evidence record. DOI status `as_recorded` means the value was transcribed from that record, not freshly revalidated during this migration.

## Follow-up method review — 2026-12-04

DOI: [10.1002/spe.4380190303](https://doi.org/10.1002/spe.4380190303). Updated evidence depth: `full_text_relevant_sections` (prior screening retained above).

The institutional publisher PDF, Performance and Comparison section, tests 4-byte, 8192-byte and 30000-byte RPC payloads over 10 Mbit Ethernet, including local and remote configurations; Amoeba boards use 16 MHz 68020 and Sun 3/50 uses 15 MHz 68020 with SunOS 3.5. A lightly loaded 8 KiB remote read is reported at 13.1 ms versus 40.6 ms using Sun RPC. The 30000-byte case is not comparable to Sun RPC's 8 KiB message limit. Hardware and stack differences and LAN conditions limit inference.

See [follow-up evidence](../evidence/2026-12-04-amoeba-sprite-method-review.md), entry 2. No PDC experiment or independent reproduction.
