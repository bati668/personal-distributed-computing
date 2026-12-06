# Provenance and publication identity audit — 2026-12-06 JST

Milestone ID: 1. Starting revision: `5103b596dc6001f755e8b95924c198d18167193c`. Bounded documentary continuation, not a new search of the PDC literature or independent reproduction. No change to index, criteria or hypotheses.

## Exact additional audit ledger
Current evidence paths at the starting revision; read search, selection, method and limitations passages (the long offline-state record was inspected in part). IDs reflect the current index rather than all historical entries within each document.

| Evidence file | Current indexed work IDs |
|---|---|
| 2026-12-04-amoeba-sprite-method-review.md | P001,P002,P005,P006 |
| 2026-12-04-cloudlet-and-edge-migration-review.md | P003,P012 |
| 2026-12-04-offload-method-review.md | P004,P011 |
| 2026-12-04-plan9-method-review.md | P007 |
| 2026-12-03-state-and-interactivity.md | P008–P010 |
| 2026-12-03-offline-state-and-phone-resources.md | P013–P021 (partial document inspection) |
| 2026-12-03-multitier-ai.md | P022–P024 |
| 2026-12-03-durable-execution.md | P025–P027 |

Eight paths associated with 27 distinct work IDs. All contain dated literal search queries and selection/deduplication rules. Method/limit descriptions are present; the partial inspection cannot certify every passage for P013–P021. None of these eight paths overlaps the 14 explicitly enumerated in [the preceding ledger](2026-12-06-provenance-audit-continuation.md); together these two exact ledgers cover 22 of the 51 current paths (63 associated IDs), including partial review. At least state-and-interactivity also overlaps the earlier non-exhaustively enumerated search-provenance audit, so total unique coverage across all historical audits remains unknown. No claim of full methods verification for 63 works.

The first twelve indexed works are foundational, but repeated reports about related systems (Amoeba, Sprite, cloudlet synthesis) are not independent implementations. The offline record includes a design essay and datatype formal results; those do not provide equivalent-task productivity measurements. The multi-tier AI record explicitly describes a workshop paper and preprint-vs-final access distinctions. The durable-execution record describes cloud-dependent experiments that cannot be run under the current budget.

## Targeted DOI and publication identity check

Access date 2026-12-06. Query strings issued: "USENIX Beldi Fault-tolerant Transactional Stateful Serverless Workflows DOI Flux Automated Verification Idempotence DOI"; "USENIX LegoOS Chubby lock service DOI ACM 10.5555"; "USENIX Finding Crash Consistency Bugs Bounded Black Box Crash Testing DOI Pillai All File Systems Are Not Created Equal DOI"; "USENIX Memory Centric Data Storage Mobile Systems Ren DOI Can Applications Recover from fsync Failures DOI"; "Life beyond Distributed Transactions Apostate Opinion Helland CIDR 2007 DOI Plan 9 from Bell Labs 1995 DOI"; "Crossref 10.5555 prefix test account DOI not valid ACM digital library"; and exact-title/DOI follow-ups. Inclusion: publication-specific identity for an existing null-DOI row, matching title, authors, year and venue; a repository or preprint identifier is not a substitute for a proceedings DOI. Eight rows rechecked against primary publication metadata; exploratory searches did not establish results for other null rows.

| ID | Primary identity rechecked | DOI outcome |
|---|---|---|
| P007 | [USENIX Computing Systems 8(3), 1995](https://www.usenix.org/publications/compsystems/computing-systems-1995-1) | No DOI shown in inspected issue record |
| P025 | [OSDI 2020, pp.1187–1204](https://www.usenix.org/conference/osdi20/presentation/zhang-haoran) | No DOI in publisher BibTeX |
| P026 | [OSDI 2023, pp.887–910](https://www.usenix.org/conference/osdi23/presentation/ding) | No DOI in publisher BibTeX |
| P033 | [CIDR 2007 position paper](https://www.cidrdb.org/cidr2007/papers/cidr07p15.pdf), first page visually inspected | No DOI established for this version; 10.1145/3012426.3025012 is reported for Queue 2016 by https://www.mendeley.com/catalogue/cd146759-0a22-35db-821d-38e60b3f0ddb/ ; resolver access failed, do not assign to CIDR |
| P125 | [OSDI 2014, pp.433–448](https://www.usenix.org/conference/osdi14/technical-sessions/presentation/pillai) | No DOI in publisher BibTeX; publisher URL in BibTeX malformed, use official landing page |
| P126 | [OSDI 2018, pp.33–50](https://www.usenix.org/conference/osdi18/presentation/mohan) | No DOI in publisher BibTeX; [arXiv:1810.02904](https://arxiv.org/abs/1810.02904) is extended version, not additional paper |
| P127 | [ATC 2015, pp.599–611](https://www.usenix.org/conference/atc15/technical-session/presentation/ren) | No DOI in publisher BibTeX |
| P128 | [ATC 2020, pp.753–767](https://www.usenix.org/conference/atc20/presentation/rebello) | Publisher BibTeX omits DOI; [University of Illinois record](https://experts.illinois.edu/en/publications/can-applications-recover-from-fsync-failures-2/) lists 10.5555/3489146.3489198; resolver access failed, not accepted as a verified DOI |

[Crossref staff guidance](https://community.crossref.org/t/crossref-test-account-prefixes/13263) explains that 10.5555 includes test and unmaintained/inadvertently created records. Do not automatically promote a DOI-shaped identifier with this prefix to confirmed publication DOI. This does not invalidate the underlying USENIX publication. No indexed DOI currently starts with 10.5555 or 10.48550. Keep null fields until reliable publication-specific evidence is available. A null DOI does not mean a paper is unverified or unreviewed; conversely, a DOI does not certify peer review or methodological quality. P033 is explicitly labeled a position paper by the original proceedings, not a controlled experimental study. No exclusion or change to the counting rules is proposed.

## Exit status and next
128 records, 128 distinct IDs and normalized titles, 105 distinct nonempty DOI strings, 23 null DOI fields; 98 published full-text relevant-section and 30 author-manuscript relevant-section plus metadata labels. No new verified DOI, no added paper, no new experiments or validation. 15 of the 23 null rows were outside the primary identity recheck. Historical retrieval/exclusion denominators remain unknown. Next: audit the remaining paths outside the two exact ledgers and remaining DOI-null identities; separate paper identity, evidence type and relevance, and present the existing milestone exit evidence to the human rather than adding new gates. No full corpus methodological revalidation or promotion.
