# P234 — Scalable Atomic Visibility with RAMP Transactions

Bailis, Fekete, Ghodsi, Hellerstein and Stoica. SIGMOD 2014, pp. 27–38. DOI [10.1145/2588555.2588562](https://doi.org/10.1145/2588555.2588562).

Screened: 2026-12-19 JST. [Author conference PDF](https://www.bailis.org/papers/ramp-sigmod2014.pdf), relevant sections and four page images inspected; DOI on first page corroborated by DBLP and CiNii. Publisher landing page inaccessible. [Evidence](../evidence/2026-12-19-p234-ramp-read-repair-retention.md).

Relevance: RQ2/RQ3. Version-aware read repair already supplies a conventional mechanism for atomic multi-item observation. Expiration of older versions may require a read restart; this is not necessarily equivalent to preserving the exact inputs of ongoing work. The original YCSB study uses a Java in-memory database on EC2, not a disconnected phone or permanent resource departure experiment. No code, raw data, reproduction, or adoption.

Identity: absent from starting 233-entry index by title and both conference and journal DOI; the 2016 journal version is not counted separately. Provisional inclusion, not independent validation.
