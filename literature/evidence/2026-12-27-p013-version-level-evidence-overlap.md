# P013 — Publication-version overlap and the unit of evidence

Date: 2026-12-27 JST. Milestone ID: 1 (open). Starting revision: `d3e481952647a36ffc27f9bd5bf995b66314f4f8`. Additional spending JPY 0. Targeted source-quality verification, not new work registration or reproduction.

## Source selection and provenance
Queries: "edge computing disconnected operation Coda"; exact title plus journal DOI 10.1145/146941.146942; "Kistler Satyanarayanan Coda SOSP 1991 121132 121166 DBLP journal 1992". Access 2026-12-27. Compare only the already registered P013 publication versions, to determine whether they provide distinct empirical evidence. Prior [P013 card](../papers/p013-coda-disconnected-1992.md) already deduplicates the conference version; [working-set controls](2026-12-07-rq3-coda-working-set-controls.md), [writer identity audit](2026-12-15-p013-writer-identity-conflict-proxy.md), and [invalidation review](2026-12-19-p013-invalidation-refetch-window.md) cover different mechanism questions. No complete retrieval denominator or corpus-wide semantic duplicate audit.

- [1991 conference-format PDF](https://courses.cs.vt.edu/~cs5204/fall07-kafura/Papers/FileSystems/CODA-DisconnectedOperation.pdf), Kistler and Satyanarayanan, copyright 1991, pp. 213–225 (SOSP / SIGOPS), introduction and Table 1, page images 0 and 9.
- [1992 ACM TOCS journal-format PDF](https://www.cs.cmu.edu/~satya/docdir/kistler-tocs-coda-1992.pdf), same authors, vol. 10 no. 1, pp. 3–25, introduction and Table I, page images 1 and 15.
- [DBLP author bibliography](https://dblp.uni-trier.de/pid/12/56.html) distinguishes the journal and conference records. Conference DOI 10.1145/121132.121166 is already recorded in prior evidence. Journal DOI 10.1145/146941.146942 remains reported, not publisher-direct verified: DOI resolver and direct Crossref request failed in this run. No publisher-byte identity or raw-data verification.

## Specific new check
The conference introduction (p. 213) describes successful offline sessions of four to five hours; the journal introduction (p. 4) describes one to two days. Both report approximately one minute for typical reintegration in the respective experience narrative and adequacy of 100 MB local disk. These are historical experience descriptions, not a controlled change in maximum supported offline duration or a survival estimate.

The following values were visually cross-checked in conference Table 1 (p. 222) and journal Table I (p. 18). All displayed numeric cells match in both versions:

| Task | Elapsed s (SD) | Reintegration s (SD) | AllocFid s (SD) | Replay s (SD) | COP2 s (SD) | Log records | Log bytes | Back-fetched bytes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Andrew benchmark | 288 (3) | 43 (2) | 4 (2) | 29 (1) | 10 (1) | 223 | 65,010 | 1,141,315 |
| Venus build | 3271 (28) | 52 (4) | 1 (0) | 40 (1) | 10 (3) | 193 | 65,919 | 2,990,120 |

Both notes specify three trials per timing, Toshiba T5200/100 client (12 MB memory, 100 MB disk), IBM RT-APC server (12 MB memory, 400 MB disk), Ethernet. Treat the matching table as one reported evidence family, not six independent trials per task across editions. Equality of displayed aggregates does not prove raw sample identity; no raw data or explicit experiment identifiers available. No pooled effect estimate, independence claim or experiment. The two tasks are not matched treatment arms.

## Relevance to PDC
An updated narrative and an unchanged performance table can coexist. Separate work ID, publication version, measurement family, and deployment experience when interpreting evidence for RQ3. Deduplication by title/DOI alone does not establish statistical independence even among distinct papers (P014 is a later experience study of the same system). The Coda evidence supports relevance of disconnected file access and reconciliation, not a general modern smartphone capability or a guaranteed offline duration. For later comparisons, distinguish genuine new workloads from repeated or republished measurements; preserve original per-version provenance. This is an evidence interpretation, not a new acceptance rule or fixture condition. No baseline, license, protocol or hypothesis status changed. P013 index and counts stay unchanged.
