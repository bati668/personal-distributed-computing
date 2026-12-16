# P039 — Workshop scan and journal-manuscript provenance

Date: 2026-12-16 JST. Milestone ID: 1 (open). Starting revision: `35f42bd3d16cce234554003ed900004a12c5dd71`. Additional spending JPY 0. Targeted source comparison, not a new work, experiment, or independent reproduction.

## Selection and access

Queries on 2026-12-16: '"Power efficiency of thin clients" "10.1002/ett.1431" Vereecken published PDF'; '"Power efficiency of thin clients" server network idle power Vereecken 2010'. P039 is one of the 19 first-100 entries still labelled manuscript plus published metadata. Earlier [capacity audit](2026-12-11-p039-capacity-and-power-comparator.md) and [power-boundary audit](2026-12-13-p039-power-boundary-audit.md) already exclude the workshop identity; the new question is whether the workshop scan actually reproduces the selected source passages and resolves the reported measurement-label ambiguity.

Ghent University [journal metadata](https://biblio.ugent.be/publication/1140934) identifies Vereecken et al., European Transactions on Telecommunications 21(6), 479–490 (2010), DOI [10.1002/ett.1431](https://doi.org/10.1002/ett.1431). Both DOI and Wiley full-text retrieval failed in this session. [Journal-record PDF bundle](https://backoffice.biblio.ugent.be/download/1140934/1140947) contains a different article on PDF pages 1–3; the P039 manuscript begins on PDF page 4 with placeholder publication fields. Visually inspected PDF pages 4, 6, 10 and 11 (one-based).

The [workshop metadata](https://biblio.ugent.be/publication/1265766) identifies a same-title, same-author contribution to the Ghent University–KEIO workshop, 2010-10-04, pp. 1–11. Retrieved its [scanned PDF](https://backoffice.biblio.ugent.be/download/1265766/1265767); visually inspected PDF pages 1, 7, 8, 9 (one-based). PDF page 4 rendering failed. The scan is not the paginated journal version. The repository lists the workshop separately, but does not establish a new experiment.

## Comparison of inspected passages

| Item | Manuscript bundle | Workshop scan | Disposition |
|---|---|---|---|
| Title and author list | PDF p.4 | PDF p.1 | Match |
| Table 1 (equipment) and section 5 | PDF p.10 | PDF p.7 | Same inspected hardware parameters and workload assumptions |
| Table 2 and Figure 2 | PDF p.11 | PDF p.8 | Same inspected access-network inputs, modeled office-power comparison, 20% CPU load and 20 users/server |
| Measurement variability labels in section 5 | PDF p.10 | PDF p.7 | Both attribute 0.2% and 2.7% to the server and 10% to laptop; ambiguous attribution persists |
| Figure 3 and section 5.2 | Previously extracted in Dec 13 review | PDF p.9 | Workshop scan corroborates the reported scenario-dependent idle-user break-even ranges; no new data |

The inspected material supports the prior conservative deduplication, beyond merely matching bibliographic titles. Do not count the scan as a second experiment, paper in this corpus, independent sample or final journal text. Complete page-by-page identity, raw device measurements and final publisher revision remain unverified. Neither copy resolves the duplicated server label, and the source's use of sigma with percentage values does not by itself establish the statistical estimator or sample size. No uncertainty interval or corrected attribution is inferred.

## Implication for PDC

Treat the historical analytical power comparison as conditional on the device and network assumptions, not a current energy forecast. When a paper has multiple publication manifestations, compare the underlying observations before treating them as independent evidence. The P039 uncertainty information is insufficient for a defensible quantitative uncertainty propagation; preserve the ambiguity rather than imputing a measurement variance. No change to the existing [energy gap](../research_gaps/2026-12-03-spatial-performance-and-energy-gaps.md), paper card, evidence-depth label, or evaluation criteria. No new paper, code execution, empirical result, formal proof, or independent replication.
