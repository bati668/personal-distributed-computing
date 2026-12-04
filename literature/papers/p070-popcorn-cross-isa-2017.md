# P070: Breaking the Boundaries in Heterogeneous-ISA Datacenters

- Authors: Antonio Barbalace, Robert Lyerly, Christopher Jelesnianski, Anthony Carno, Ho-Ren Chuang, Vincent Legout, Binoy Ravindran
- Year: 2017
- Publication: ASPLOS 2017, pp. 645–659
- DOI: 10.1145/3037697.3037738
- Evidence depth: `full_text_relevant_sections`
- Screened: 2026-12-04
- Independently reproduced: no
- Provenance: [review record, entry 1](../evidence/2026-12-04-heterogeneous-isa-migration.md)

Sections 5.4, 6–7, Figs. 9–10: compiler-assisted native ARM64/x86-64 migration, modified Linux 3.12, LLVM 3.7.1; Xeon E5-1650 v2 and X-Gene ARMv8 connected by PCIe rated up to 64 Gb/s. Ten sustained mixes of 40 NPB jobs; ten periodic mixes of five waves (up to 14 jobs each, 60–240 s spacing). Sustained mixes: mean makespan increase 49%, unbalanced-policy energy reduction mean 11.61%; periodic mixes mean energy reduction 30%, maximum 66%, mean EDP reduction 11%. Static two-x86 versus dynamic ARM+x86 confounds hardware and policy. Network applications excluded, inline assembly/SIMD/setjmp/longjmp and migration inside libraries unsupported. Stack conversion is not total recovery time. Published-format PDF and Fig. 9/10 screenshot inspected.

## Sources

- [Source 1](https://doi.org/10.1145/3037697.3037738)
- [Source 2](https://popcornlinux.org/publications/asplos2017.pdf)
