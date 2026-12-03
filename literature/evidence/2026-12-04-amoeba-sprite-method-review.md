# Amoeba and Sprite method review — 2026-12-04

Milestone ID: 1. Starting revision: `599cb14e9ea18a1d2cfa2535fdba50efab5708f8`. Existing records P001, P002, P005 and P006 only; no new work counted. Search queries used: "Amoeba experiences distributed operating system Tanenbaum 1990 performance RPC processor pool paper DOI"; "Performance of the Amoeba distributed operating system van Renesse 1989 10.1002/spe.4380190303 pdf"; "Sprite network operating system Ousterhout 1988 paper pdf 10.1109/2.16"; "Transparent process migration design alternatives Sprite implementation Douglis Ousterhout 1991 pdf"; "Experiences with the Amoeba distributed operating system 1990 DOI ACM"; "Ousterhout sprite network operating system 1988 pdf Stanford sprite.pdf Ousterhout". Access date 2026-12-04. University/publisher metadata and relevant author/published PDF sections inspected, including screenshot checks for Fig. 1, RPC methods, migration and Table I. Berkeley archival PDF failed retrieval; UCSD-hosted author-format copy used. P001 and P005 final publisher versions not verified against manuscripts. The four records represent two related research systems, not independent replications. Inclusion: existing relevant distinct peer-reviewed publications; alternative manuscripts not new records.

## 1. P001 — Experiences with the Amoeba Distributed Operating System

DOI: https://doi.org/10.1145/96267.96281. Access depth: `preprint_full_text_relevant_sections_published_metadata`. Sources inspected: https://www.scs.stanford.edu/nyu/03sp/sched/amoeba.pdf; https://research.vu.nl/en/publications/experiences-with-the-amoeba-distributed-operating-system-3/; https://doi.org/10.1145/96267.96281.

The university-hosted author-format manuscript describes diskless interactive workstations, shared processors, service hosts and gateways (Fig. 1). The authors report a 48-board 68020/68030 pool and a separate ten-VAX pool. The performance section uses Sun 3/60 machines with 20 MHz 68020 CPUs and 10 Mbps Ethernet. The evaluation discusses poor performance across complex internetworks and incomplete Unix emulation. This is a prototype and retrospective, not an adoption or current WAN experiment.

## 2. P002 — Performance of the Amoeba Distributed Operating System

DOI: https://doi.org/10.1002/spe.4380190303. Access depth: `full_text_relevant_sections`. Sources inspected: https://doi.org/10.1002/spe.4380190303; https://research.vu.nl/en/publications/performance-of-the-amoeba-distributed-operating-system-2/; https://research.vu.nl/ws/files/74115316/11008.

The institutional publisher PDF, Performance and Comparison section, tests 4-byte, 8192-byte and 30000-byte RPC payloads over 10 Mbit Ethernet, including local and remote configurations; Amoeba boards use 16 MHz 68020 and Sun 3/50 uses 15 MHz 68020 with SunOS 3.5. A lightly loaded 8 KiB remote read is reported at 13.1 ms versus 40.6 ms using Sun RPC. The 30000-byte case is not comparable to Sun RPC's 8 KiB message limit. Hardware and stack differences and LAN conditions limit inference.

## 3. P005 — The Sprite Network Operating System

DOI: https://doi.org/10.1109/2.16. Access depth: `preprint_full_text_relevant_sections_published_metadata`. Sources inspected: https://doi.org/10.1109/2.16; https://www2.eecs.berkeley.edu/Pubs/TechRpts/1987/6229.html; https://dblp.org/rec/journals/computer/OusterhoutCDNW88.html; https://cseweb.ucsd.edu/~voelker/cse221/papers/sprite-ieee-computer88.pdf.

The November 19, 1987 author-format version (sections 2.3 and 5, Fig. 8) describes migration to idle workstations and a shared file namespace. The Andrew composite workload uses concurrent diskless Sun-3/75 clients and compares against a single disk-equipped cached client; client caches may grow to 4 MB. The reported server-load comparison with NFS is workload-specific. Location-dependent kernel calls still go to a home machine. Not a test of disconnected work or source-host loss.

## 4. P006 — Transparent Process Migration: Design Alternatives and the Sprite Implementation

DOI: https://doi.org/10.1002/spe.4380210802. Access depth: `full_text_relevant_sections`. Sources inspected: https://doi.org/10.1002/spe.4380210802; https://web.stanford.edu/~ouster/cgi-bin/papers/migration-spe.pdf.

The author-hosted journal PDF (pp. 770–771, 775–776; Table I) reports same-architecture migration and automatic eviction when a workstation is reclaimed. On SPARCstation 1, selecting/releasing an idle host takes 36 ms, migrating a null process 76 ms; fork/exec/wait with migration takes 81 ms versus 46 ms locally (no open files). The application benchmark compiles 276 kernel source files and links them. Exec-time migration avoids copying address-space contents, whereas later migration must flush modified pages and blocks. Residual home-machine dependencies prevent migration from protecting against home-machine failure. Orderly eviction is not sudden failure recovery.

## Interpretation

Location transparency does not imply independence from the original host. A low transfer time or faster RPC under stable LAN conditions cannot establish usable recovery after abrupt host departure. These are source results, not PDC experiments. See [provisional gap](../research_gaps/2026-12-04-residual-dependency-gaps.md).
