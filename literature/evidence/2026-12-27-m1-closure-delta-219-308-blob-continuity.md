# M1 closure addendum — documentary continuity from 219 to 308 works

Date: 2026-12-27 JST. Milestone ID: 1 (open). Starting revision: `707dbfd5b00f59a5a040f2f854c7e7d1c400d4fc`. Additional spending: JPY 0. Bounded documentary audit; not independent relevance adjudication, a systematic-search rerun, a scientific experiment, or human closure approval.

## Audit method and findings

Compare parsed index entries at the December 14 closure revision `26a3444cfadbb2651a23e6c26df0f9d39b9b8e88`, the December 16 addendum revision `c1ec450b3795ae457142220619fa3a420106f53c`, and the starting revision. Count distinct IDs, NFKC/lowercase/letter-and-digit-only titles, trimmed lowercased populated DOI strings, evidence paths, and note paths. Compare each of the first 219 serialized parsed entries with the corresponding current entry. Compare actual Git blob SHA strings from pinned GitHub contents listings of literature/papers and literature/evidence at the December 16 and current revisions. Check existence of every current indexed note/evidence path. This checks documentary continuity and identity proxies, not full-text quality or semantic duplicates.

| Indicator | Dec 14 | Dec 16 | Dec 27 |
|---|---:|---:|---:|
| Indexed work IDs / normalized titles | 202 | 219 | 308 |
| Distinct populated DOI strings | 162 | 174 | 242 |
| Publication-format relevant-section labels | 161 | 170 | 244 |
| Manuscript + publication-metadata labels | 41 | 49 | 64 |
| Distinct current evidence paths | 112 | 129 | 218 |
| Independent reproduction flags | 0 | 0 | 0 |
| Uniform verified-relevant count | Unknown | Unknown | Unknown |

The first 219 parsed entries are identical to the December 16 revision. All 348 indexed historical note/evidence paths (219 + 129) retain identical Git blob SHAs. This includes all 136 paths for the first 100 (100 notes + 36 evidence records). No old evidence pointer was removed; all 308 note paths and 218 evidence paths exist in current listings. No missing source-URL array, screening-date field, note path or evidence path found in the index. The 89 appended entries (P220–P308) have 89 new note paths and 89 new evidence paths, 68 populated DOI strings, and 74/15 publication/manuscript depth labels. No fresh substantive inspection of all 89 new paper cards or their evidence is claimed. All 308 populated identity proxies are distinct by ID and normalized title; all 242 populated DOIs are distinct. This cannot rule out alternate-title versions or metadata errors.

The first-100 tranche retains 85 populated DOIs and 81/19 depth labels; the [December 14 consolidation](2026-12-14-m1-closure-evidence-consolidation.md) records 100 provisional inclusion decisions. Blob identity establishes that the linked records used for the earlier package did not change since the December 16 addendum, not that those decisions are independently correct. The [December 16 delta](2026-12-16-m1-closure-delta-p203-p219.md) documents the prior 17-paper tranche.

## Reporting-method cross-check

Search date 2026-12-27 JST. Queries: "systematic mapping software engineering guidelines"; "SEGRESS software engineering guidelines reporting secondary studies author DOI"; "PRISMA 2020 checklist study selection flow diagram official". Methodological references only, not PDC primary studies or additions to the paper index.

- Petersen, Vakkalanka and Kuzniarz (2015), DOI 10.1016/j.infsof.2015.03.007, [author/institutional bibliography](https://ebse.webspace.durham.ac.uk/ebse-bibliography/guidelines-for-conducting-systematic-mapping-studies-in-software-engineering-an-update/): search-result abstract and bibliographic information distinguish mapping a field from synthesizing evidence. Full method not inspected in this iteration.
- Kitchenham, Madeyski and Budgen (2023), DOI 10.1109/TSE.2022.3174092, [EBSE author bibliography and abstract](https://ebse.webspace.durham.ac.uk/ebse-bibliography/segress-software-engineering-guidelines-for-reporting-secondary-studies/), [institutional metadata](https://durham-repository.worktribe.com/output/1208632/segress-software-engineering-guidelines-for-reporting-secondary-studies): SEGRESS extends reporting guidance to different types of software-engineering secondary studies. Abstract/metadata only; direct IEEE and institutional full-text retrieval failed. No full-method extraction, adoption, or compliance claim.
- [Official PRISMA flow diagram page](https://www.prisma-statement.org/prisma-2020-flow-diagram), directly read: reporting distinguishes identified, included and excluded records and reasons. Neither the 308 indexed records nor 526 existing note/evidence files provide the original retrieval denominator. Complete historical exclusion reasons and uniformly assessed relevance remain unknown. No defensible recall estimate or complete selection flow can be calculated. Do not backfill the historical denominator with today's search results.

These references inform transparent reporting, not a new milestone criterion. The existing 100 verified-relevant target and search/inclusion documentation requirement remain unchanged. Recommend human review of the unchanged finite first-100 package as a bounded, non-exhaustive review; request targeted remediation only if specific eligibility or source concerns remain. A prospective supplemental search may record all returned records and reasons for exclusion separately if needed, but cannot repair missing historical counts. No new primary paper, H1–H3 status change, protocol or comparator adoption, experiment, proof, independent reproduction, or promotion.
