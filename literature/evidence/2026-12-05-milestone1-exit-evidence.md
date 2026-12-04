# Milestone 1 exit evidence and remaining uncertainty — 2026-12-05 JST

Starting revision: `0ffc5e48c5c1535cfbcdc4fb6b522e97f9954824`. Researcher-side audit, not independent evaluation. The exact exit criterion in [milestones](../../ssots/milestones.md) is "Target 100 verified relevant papers; documented search and inclusion criteria." Do not substitute either a citation count alone or a new requirement of comprehensive systematic-review certification for that criterion.

| Evidence | Result at starting revision |
|---|---|
| Indexed distinct work identities | 104; 104 distinct IDs and normalized titles |
| Recorded evidence depth | 81 published full-text relevant sections; 23 author manuscripts with publication metadata |
| Recorded DOI | 89 nonempty, all distinct after trim/lowercase; 15 absent |
| Index note/evidence path checks | 0 missing; 0 orphan numbered notes; 0 entries without source URLs |
| Evidence-path coverage | 36 current paths; 37 including historical paths |
| Independent reproduction flags | 0 true |
| Search/inclusion documentation | Literature README documents domains, primary-source eligibility, evidence depth and version deduplication; retrospective ledger covers 36 paths from the previous 103-work corpus; latest Outatime pilot records the new search |
| Historical retrieval denominator, exhaustive exclusion log, reviewer agreement, exact shared-data overlap | Unknown; cannot reconstruct retrospectively |

Method: fetched pinned index, literature README and paper/evidence directory listings. Normalized titles with NFKC, lowercase and removal of non-letter/digit characters; compared exact IDs, normalized titles and nonempty normalized DOI strings. Compared indexed note and current/prior evidence paths with directory listings. These are metadata/path checks, not verification of all DOI destinations or paper methods. The literature root README still states 103; the canonical index is 104. Report this navigation discrepancy rather than treating README as authoritative. The 15 absent DOI IDs are P007, P014, P025, P026, P029, P033, P046, P047, P048, P055, P069, P085, P087, P089, P097; absence is not alone an exclusion.

Previous evidence: [100-work audit](2026-12-04-corpus-audit-100.md), [ledger 1](2026-12-05-screening-family-ledger-tranche1.md), [ledger 2](2026-12-05-screening-family-ledger-tranche2.md), [Outatime pilot](2026-12-05-outatime-screening-pilot.md), [initial matrix](../research_gaps/2026-12-05-h1-h3-evidence-matrix-draft.md), [extension](../research_gaps/2026-12-05-existing-stack-os-necessity.md). The two matrix subsets cover 26 of 104 works as reported, not a comprehensive synthesis. A design or mechanism paper may meet relevance without an independent empirical effect; the milestone does not demand independent reproduction at this stage.

## Assessment

Numerical target met at the recorded evidence level and search/inclusion policy documented. The evidence supports a bounded mapping corpus, not an exhaustive systematic review. Remaining distinction: relevant-section access labels and source links do not independently establish relevance and method adequacy of all 104 records. Recommend completing a card-level relevance/source audit (using existing notes and resolving only disputed identities/access) and presenting a closure recommendation based on the existing criterion. Do not add an invented numerical coverage threshold or require irrecoverable historical denominators as a new formal gate. Do not mark the milestone closed in this iteration; no SSOT edit. Separate adoption/economics gaps from bibliographic completeness. Further searches should target actual gaps, not arbitrary count growth.

## Prospective bounded search for the ownership question

2026-12-05, web search, single query: `smartphone as desktop computer replacement field study mobile knowledge work desktop mode productivity longitudinal study personal computer`. No explicit date filter. 15 visible result rows in this retrieval, not total search hits. Grouped by canonical work; single researcher, no independent selection. Purpose: seek evidence directly comparing dedicated-PC replacement and task-quality/cost over time; contextual studies are retained as leads without claiming direct evidence. This is a focused supplementary search, not a revision of corpus inclusion criteria.

| Visible rows grouped by identity (URLs) | Screening decision |
|---|---|
| https://journals.sagepub.com/doi/10.1177/14614448231209475 | Already P102 |
| https://research.google/pubs/smart-phone-use-by-non-mobile-business-users/ ; https://collablab.northwestern.edu/patti/pubs/MobileHCI2011-BaoEtAl_SmartPhoneUse.pdf | Already P103, same work |
| https://www.frontiersin.org/journals/computer-science/articles/10.3389/fcomp.2025.1422244/full | Contextual original inspected below; not a PC-removal experiment, registration deferred |
| https://www.microsoft.com/en-us/research/publication/mobile-taskflow-in-context-a-screen-shot-study-of-smartphone-usage/ | Previously deferred; abstract lead, no new method extraction |
| https://ieeexplore.ieee.org/abstract/document/7777808 ; https://experts.illinois.edu/en/publications/a-comparison-of-performance-and-preference-on-mobile-devices-vs-d/ | DOI 10.1109/UEMCON.2016.7777808, word-game comparison; abstract only, deferred |
| https://doi.org/10.1080/08838151.2020.1718986 ; https://www.tandfonline.com/doi/abs/10.1080/08838151.2020.1718986?journalCode=hbem20 | Same longitudinal media-use study, abstract only; deferred |
| https://userpages.umbc.edu/~skane/pubs/pervasive09.pdf ; https://aiweb.cs.washington.edu/research/projects/aiweb/media/papers/pervasive09.pdf | Same 2009 Working Overtime study; discovery excerpts only; deferred |
| https://ideas.repec.org/a/kap/revind/v66y2025i1d10.1007_s11151-024-09984-8.html ; https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3359415 | Same Click versus Tap publication/manuscript; previously deferred; no new full method extraction |
| https://www.microsoft.com/en-us/research/wp-content/uploads/2022/11/dasswain_chiwork2022.pdf ; https://www.microsoft.com/en-us/research/publication/two-birds-with-one-phone-the-role-of-mobile-use-in-the-daily-practices-of-remote-information-work/?lang=ja | Same CHIWORK 2022 study; discovery excerpts only; deferred |

15 rows = 3 already indexed rows, 1 newly inspected contextual row, 11 deferred rows (6 work identities). No new registration. No direct long-term PC-nonownership comparison verified by this search; absence in these results is not evidence of global absence.

### Contextual primary evidence: Heitmayer, 2025, Frontiers in Computer Science

[Publisher HTML](https://www.frontiersin.org/journals/computer-science/articles/10.3389/fcomp.2025.1422244/full), DOI 10.3389/fcomp.2025.1422244; sections 3, 4.2 and 7 consulted. Counterbalanced within-person laboratory comparison, data collected June–July 2022. 28 recruited, 22 analyzed after protocol exclusions. Two approximately five-hour work sessions, phone on desk versus on a table about 1.5 m away, personal laptops retained. Video coding and replay interviews; exact signed-rank tests. Reported phone-use duration 15 versus 29 minutes (distant versus accessible, p=.002); total work time difference not detected (p=.566). The intervention shifts device use, not necessarily productive output. No objective productivity measure, small young-adult sample, order effects, no PC removal or AI/AR intervention; data available on request, not retrieved. Do not equate nonsignificance with equivalence. This is contextual counterevidence to interpreting per-device usage as work quality. No PDC experiment, independent reproduction or hypothesis promotion.

Local git ls-remote failed DNS; no checkout, repository checker not executed. No candidate execution, paid API, cloud provisioning or holdout access; JPY 0 additional spending.
