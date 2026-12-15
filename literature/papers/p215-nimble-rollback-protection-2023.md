# P215 — Nimble: Rollback Protection for Confidential Cloud Services

- Authors: Sebastian Angel, Aditya Basu, Weidong Cui, Trent Jaeger, Stella Lau, Srinath Setty, Sudheesh Singanamalla.
- Venue: USENIX OSDI 2023, July 10–12, pp. 193–208.
- DOI: not listed in the [official publication metadata](https://www.usenix.org/conference/osdi23/presentation/angel); no DOI claimed.
- Screened: 2026-12-16; provisional include for RQ2/RQ3.
- Evidence: [published proceedings PDF](https://www.usenix.org/system/files/osdi23-angel.pdf), Sections 1, 5, 6, 7, 9.1 in relevant passages; Figures 3–5 inspected.
- Method: volatile TEE endorsers with majority receipts, external crash-tolerant storage, and safe membership reconfiguration.
- Limits: loss of majority of volatile endorsers prevents progress; liveness assumes honest service and network synchrony; benchmark's in-memory store is not fault tolerant; no PDC workload or independent reproduction.
- [Source extraction](../evidence/2026-12-16-p215-nimble-quorum-recovery.md). No comparator or license adopted.
