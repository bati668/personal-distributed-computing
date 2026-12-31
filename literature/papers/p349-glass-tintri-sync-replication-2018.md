# P349: Logical Synchronous Replication in the Tintri VMstore File System

- Authors: Gideon Glass, Arjun Gopalan, Dattatraya Koujalagi, Abhinand Palicherla, Sumedh Sakdeo
- Publication: FAST 2018, pp. 295–308
- Year: 2018
- DOI: not found in proceedings metadata or targeted search
- Evidence depth: `full_text_relevant_sections`
- Screened: 2026-12-31
- Independently reproduced: no
- Provenance: [review record, entry 1](../evidence/2026-12-31-p349-tintri-replication-ack-boundary.md)

Synchronized writes are acknowledged after persistence at both sites; the degraded mode permits primary-only progress subject to quorum coordination. Resynchronization is required before secondary failover is available again. Relevant to RQ2/RQ3, with enterprise storage rather than carried-device recovery assumptions.

- [Proceedings](https://www.usenix.org/conference/fast18/presentation/glass)
- [Paper](https://www.usenix.org/system/files/conference/fast18/fast18-glass.pdf)
