# P072: UNIFICO: Thread Migration in Heterogeneous-ISA CPUs without State Transformation

- Authors: Nikolaos Mavrogeorgis, Christos Vasiladiotis, Pei Mu, Amir Khordadi, Björn Franke, Antonio Barbalace
- Year: 2024
- Publication: CC 2024, pp. 86–99
- DOI: 10.1145/3640537.3641565
- Evidence depth: `preprint_full_text_relevant_sections_published_metadata`
- Screened: 2026-12-04
- Independently reproduced: no
- Provenance: [review record, entry 3](../evidence/2026-12-04-heterogeneous-isa-migration.md)

Sections 5.3 and 6: aligned stack/register conventions, HETCRIU transfers images by SSH and rewrites register metadata; separate ThunderX2 and Xeon Silver 4110 servers, LLVM 9.0.1, static musl 1.1.22, CRIU 3.17.1. NPB C benchmarks -O1 classes A–C, three runs, reported SD below 1%. Mean runtime overhead at most 6%, individual ARM SP cases near 19%; binary size within 10% of unmodified static binary, not a transfer-size guarantee. Single-thread evaluation, omitted compilation failures, ASLR disabled; authors could not set up Popcorn migration, no direct end-to-end timing comparison. Shared-memory coherence assumed for prospective multithreading. Accepted manuscript pp. 94–95 screenshots inspected. Artifact DOI 10.5281/zenodo.10567311 identified, not run.

## Sources

- [Source 1](https://doi.org/10.1145/3640537.3641565)
- [Source 2](https://www.research.ed.ac.uk/en/publications/unifico-thread-migration-in-heterogeneous-isa-cpus-without-state-/)
- [Source 3](https://www.pure.ed.ac.uk/ws/portalfiles/portal/416254222/UNIFICO_MAVROGEORGIS_DOA23122023_AFV_CC_BY.pdf)
