# P211 — Starlight: Fast Container Provisioning on the Edge and over the WAN

- Authors: Jun Lin Chen, Daniyal Liaqat, Moshe Gabel, Eyal de Lara.
- Venue: USENIX NSDI 2022, pp. 35–50, April 4–6, 2022.
- DOI: not listed in the official USENIX BibTeX; not asserted absent elsewhere.
- Sources: [proceedings](https://www.usenix.org/conference/nsdi22/presentation/chen-jun-lin) and [published paper](https://www.usenix.org/system/files/nsdi22-paper-chen_jun_lin.pdf).
- Screened: 2026-12-15; provisional include, RQ2/RQ3.
- Evidence depth: relevant publication sections 4.6 and 5.1–5.2 (PDF page indices 8–9 visually inspected), appendix A.1 text.
- Method: early container start with ordered background file delivery and dependency-aware reuse.
- Limits: application readiness does not establish offline continuation, migration of mutable process state, or task correctness under host disappearance; selected container workload and connected network conditions.
- [Detailed evidence](../evidence/2026-12-15-p211-early-start-vs-offline-dependency-closure.md). Not reproduced or adopted.
