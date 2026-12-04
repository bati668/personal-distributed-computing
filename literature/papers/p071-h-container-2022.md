# P071: H-Container: Enabling Heterogeneous-ISA Container Migration in Edge Computing

- Authors: Tong Xing, Antonio Barbalace, Pierre Olivier, Mohamed L. Karaoui, Wei Wang, Binoy Ravindran
- Year: 2022
- Publication: ACM TOCS 39(1–4), article 5
- DOI: 10.1145/3524452
- Evidence depth: `preprint_full_text_relevant_sections_published_metadata`
- Screened: 2026-12-04
- Independently reproduced: no
- Provenance: [review record, entry 2](../evidence/2026-12-04-heterogeneous-isa-migration.md)

Sections 7.3–8: CRIU-based cross-ISA migration in user space; Redis 185, 350, 638 MB, AMD EPYC to Cavium ThunderX1, pre-copy vs stop-and-transfer without shared filesystem. Stop-and-transfer service downtime is 3–5 times longer; for 638 MB approximately 15 vs 3 seconds (Fig. 26 visual estimate). Earlier pre-copy time excluded, restore costs more with pre-copy. Added 10–100 ms relative to stock CRIU is not total downtime. Emulated mobility through changed network delays; AWS authors' experiment within one datacenter. Section 8 discloses FPU/lifting, variadic function, dynamic linkage, Docker restrictions and source patches despite broad compatibility claim. Author manuscript has placeholder 2020 publication details; institutional metadata establishes 2022 identity. First institutional PDF link failed, alternative worked; Fig. 26/27 screenshot inspected. VEE 2020 predecessor DOI 10.1145/3381052.3381321 excluded from separate count.

## Sources

- [Source 1](https://doi.org/10.1145/3524452)
- [Source 2](https://www.research.ed.ac.uk/en/publications/h-container-enabling-heterogeneous-isa-container-migration-in-edg/)
- [Source 3](https://www.pure.ed.ac.uk/ws/portalfiles/portal/265137588/H_Container_XING_DOA_07032022_AFV.pdf)
