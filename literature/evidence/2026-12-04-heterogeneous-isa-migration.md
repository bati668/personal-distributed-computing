# Cross-ISA execution migration — 2026-12-04

Milestone ID: 1. Starting revision: 17fe856340a5c841e195515e787487cb37166a2c. Search date: 2026-12-04. Queries: "Popcorn Linux heterogeneous ISA migration operating system 2016 2017 paper compiler state transformation evaluation"; "heterogeneous ISA process migration Popcorn Linux USENIX OSDI ASPLOS 2016 2019 execution migration"; "Breaking the Boundaries in Heterogeneous-ISA Datacenters DOI Barbalace 2017 experiments migration"; "H-Container Enabling Heterogeneous-ISA Container Migration in Edge Computing Xing 2022 DOI experiments migration"; "UNIFICO Thread Migration Heterogeneous ISA CPUs without State Transformation 2024 DOI evaluation". Targeted search and bibliography snowballing, not exhaustive database search. Include distinct peer-reviewed primary works with relevant method sections; exclude project pages, thesis restatements and earlier H-Container version. Overlapping research groups, not independent replications.

## 1. P070 — Breaking the Boundaries in Heterogeneous-ISA Datacenters

Sections 5.4, 6–7, Figs. 9–10: compiler-assisted native ARM64/x86-64 migration, modified Linux 3.12, LLVM 3.7.1; Xeon E5-1650 v2 and X-Gene ARMv8 connected by PCIe rated up to 64 Gb/s. Ten sustained mixes of 40 NPB jobs; ten periodic mixes of five waves (up to 14 jobs each, 60–240 s spacing). Sustained mixes: mean makespan increase 49%, unbalanced-policy energy reduction mean 11.61%; periodic mixes mean energy reduction 30%, maximum 66%, mean EDP reduction 11%. Static two-x86 versus dynamic ARM+x86 confounds hardware and policy. Network applications excluded, inline assembly/SIMD/setjmp/longjmp and migration inside libraries unsupported. Stack conversion is not total recovery time. Published-format PDF and Fig. 9/10 screenshot inspected.

Sources: https://doi.org/10.1145/3037697.3037738 ; https://popcornlinux.org/publications/asplos2017.pdf.

## 2. P071 — H-Container: Enabling Heterogeneous-ISA Container Migration in Edge Computing

Sections 7.3–8: CRIU-based cross-ISA migration in user space; Redis 185, 350, 638 MB, AMD EPYC to Cavium ThunderX1, pre-copy vs stop-and-transfer without shared filesystem. Stop-and-transfer service downtime is 3–5 times longer; for 638 MB approximately 15 vs 3 seconds (Fig. 26 visual estimate). Earlier pre-copy time excluded, restore costs more with pre-copy. Added 10–100 ms relative to stock CRIU is not total downtime. Emulated mobility through changed network delays; AWS authors' experiment within one datacenter. Section 8 discloses FPU/lifting, variadic function, dynamic linkage, Docker restrictions and source patches despite broad compatibility claim. Author manuscript has placeholder 2020 publication details; institutional metadata establishes 2022 identity. First institutional PDF link failed, alternative worked; Fig. 26/27 screenshot inspected. VEE 2020 predecessor DOI 10.1145/3381052.3381321 excluded from separate count.

Sources: https://doi.org/10.1145/3524452 ; https://www.research.ed.ac.uk/en/publications/h-container-enabling-heterogeneous-isa-container-migration-in-edg/ ; https://www.pure.ed.ac.uk/ws/portalfiles/portal/265137588/H_Container_XING_DOA_07032022_AFV.pdf.

## 3. P072 — UNIFICO: Thread Migration in Heterogeneous-ISA CPUs without State Transformation

Sections 5.3 and 6: aligned stack/register conventions, HETCRIU transfers images by SSH and rewrites register metadata; separate ThunderX2 and Xeon Silver 4110 servers, LLVM 9.0.1, static musl 1.1.22, CRIU 3.17.1. NPB C benchmarks -O1 classes A–C, three runs, reported SD below 1%. Mean runtime overhead at most 6%, individual ARM SP cases near 19%; binary size within 10% of unmodified static binary, not a transfer-size guarantee. Single-thread evaluation, omitted compilation failures, ASLR disabled; authors could not set up Popcorn migration, no direct end-to-end timing comparison. Shared-memory coherence assumed for prospective multithreading. Accepted manuscript pp. 94–95 screenshots inspected. Artifact DOI 10.5281/zenodo.10567311 identified, not run.

Sources: https://doi.org/10.1145/3640537.3641565 ; https://www.research.ed.ac.uk/en/publications/unifico-thread-migration-in-heterogeneous-isa-cpus-without-state-/ ; https://www.pure.ed.ac.uk/ws/portalfiles/portal/416254222/UNIFICO_MAVROGEORGIS_DOA23122023_AFV_CC_BY.pdf.

## Interpretation

ISA heterogeneity alone does not establish novelty. Compare native continuation and semantic task reconstruction under compatible destination preparation, transfer, security and abrupt source loss. See [gap record](../research_gaps/2026-12-04-heterogeneous-isa-gaps.md). Three new screened works; total 72. No PDC experiment or independent reproduction.
