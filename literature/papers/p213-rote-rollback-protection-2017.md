# P213 — ROTE: Rollback Protection for Trusted Execution

- Authors: Sinisa Matetic, Mansoor Ahmed, Kari Kostiainen, Aritra Dhar, David Sommer, Arthur Gervais, Ari Juels, Srdjan Capkun.
- Venue: 26th USENIX Security Symposium, August 16–18, 2017, pp. 1289–1306.
- DOI: not listed in the publisher's BibTeX; ePrint 2017/048 is an alternate version, not an additional work.
- Screened: 2026-12-16; provisional include for RQ2/RQ3.
- Evidence: [publisher proceedings](https://www.usenix.org/conference/usenixsecurity17/technical-sessions/presentation/matetic), [published PDF](https://www.usenix.org/system/files/conference/usenixsecurity17/sec17-matetic.pdf), sections 4.1–4.6, 5, 6, 7.
- Method: distributed trusted monotonic counter maintenance with SGX; distinct availability requirements for ordinary operations and rollback-service restart.
- Limitations: established protection group, strong trust/fault assumptions, no restart latency evaluation or PDC application workload; no independent reproduction.
- [Source extraction](../evidence/2026-12-16-p213-rote-restart-availability.md). No comparator or license adopted.
