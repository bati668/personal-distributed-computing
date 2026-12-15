# P218 — Offline Untrusted Storage with Immediate Detection of Forking and Replay Attacks

- Authors: Marten van Dijk, Jonathan Rhodes, Luis F. G. Sarmenta, Srinivas Devadas.
- Venue: ACM STC, 2 November 2007, pp. 41–48; peer-reviewed conference contribution according to [VU publication metadata](https://research.vu.nl/en/publications/offline-untrusted-storage-with-immediate-detection-of-forking-and/).
- DOI: [10.1145/1314354.1314364](https://doi.org/10.1145/1314354.1314364), institutional metadata confirmed (publisher copy not independently retrieved).
- Screened: 2026-12-16 JST; provisional include for RQ2/RQ3.
- Evidence: [author-hosted paper](https://people.csail.mit.edu/devadas/pubs/ccs-stc07.pdf), extracted text of Sections 1–2, 3 (partial), 4–5; screenshot attempts for PDF pages 6–7 failed. Conservative manuscript-depth classification; no publisher-byte identity claim.
- Method: hardware-backed monotonic counter, signed increment log, virtual counters and validation proofs for intermittently connected clients.
- Limits: current-state verification requires access to the timestamp authority; denial of service is outside the basic guarantee. A power failure between hardware increment and log persistence can leave an unprovable interval. Proposed replica/recovery approaches were not evaluated as PDC disaster recovery. No modern hardware performance inference.
- [Source extraction](../evidence/2026-12-16-p218-timestamp-log-gap-recovery.md). No implementation, license or scientific comparator adopted.
