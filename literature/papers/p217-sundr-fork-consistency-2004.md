# P217 — Secure Untrusted Data Repository (SUNDR)

- Authors: Jinyuan Li, Maxwell Krohn, David Mazières, Dennis Shasha.
- Venue: USENIX OSDI 2004, December, pp. 121–136.
- DOI: not listed in the [USENIX metadata](https://www.usenix.org/conference/osdi-04/secure-untrusted-data-repository-sundr); no proceedings DOI verified. A secondary listing associates a DOI with a 2003 report identity; do not conflate the report with the proceedings.
- Screened: 2026-12-16 JST; provisional include for RQ2/RQ3.
- Evidence: [published proceedings](https://www.usenix.org/legacy/publications/library/proceedings/osdi04/tech/full_papers/li_j/li_j.pdf), relevant passages in Sections 1–3, 5.3, 6, 7, 8–9; rendered pp. 122, 124, 132, 135.
- Method: authenticated file-system snapshots, version vectors and retained client history; fork-consistency guarantees depend on client evidence.
- Limits: same-identity client replacement requires retained last-operation information as well as signing authority; offline clients can remain unaware of hidden updates. No device-loss or PDC recovery benchmark established; historical cryptography is not a modern implementation recommendation.
- [Source extraction](../evidence/2026-12-16-p217-sundr-client-replacement.md). No implementation, license, or scientific comparator adopted.
