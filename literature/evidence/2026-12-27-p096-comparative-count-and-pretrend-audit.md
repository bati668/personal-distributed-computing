# P096 — Comparative result accounting and pretrend coverage

Date: 2026-12-27 JST. Milestone ID: 1 (open). Starting revision: `c69645092c3c39e93789769baad342a24fa456f0`. Additional spending JPY 0.

## Scope and sources

Queries on 2026-12-27: "AI coding productivity review experiment"; "Does Working with AI Agents Change How Developers Code, Test, and Review" Hamza; "peer reviewed AI coding agent pull request review time productivity 2026 study". Targeted known-item follow-up, not exhaustive. Existing P096, Hamza, Siemon and Awan, ESEM 2026 Emerging Results, Vision & Reflection track, DOI 10.4230/LIPIcs.ESEM.2026.67. Publisher PDF sections 3–5 and Tables 4–5 inspected; visual checks of printed pages 67:5, 67:8–10. Prior screening and [turnaround audit](2026-12-15-p096-review-turnaround-identifiability.md), [artifact license](2026-12-15-p096-artifact-license-readiness.md) and [upstream provenance](2026-12-15-p096-upstream-version-and-truncation.md) already cover time proxies, selection, archive and snapshot issues; do not recount them as new results. This follow-up specifically checks internal numerical consistency and pretrend evidence.

- https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.67
- https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.67/LIPIcs.ESEM.2026.67.pdf
- https://zenodo.org/records/20442228 (metadata rechecked, not downloaded).

## Documentary arithmetic audit (not raw-data reproduction)

Study context: 669 developer–repository pairs in 103 treated repositories, 228 pairs in 148 controls; observational adoption proxy is first observable agent PR, with median PR date as control pseudo-event. The authors apply within-subject and comparative tests, with BH adjustment across 11 measures.

Printed page 67:5 states that seven of ten significant within-subject findings do not survive the comparative analysis (70%). However, Table 5 on page 67:10 shows ten within-subject adjusted p-values below 0.05 and four comparative adjusted p-values below 0.05 (description length and three testing measures). All four belong to the ten. On that table and the stated alpha alone, six of ten lose significance (60%), not seven of ten. The remaining seventh non-significant comparative result is PR size, which was already non-significant within subjects. Section 4.4 separately reports four supported measures of eleven total. This appears to be an internal counting discrepancy; an alternative counting definition or author correction has not been established. Do not propagate the 70% number as a verified causal misattribution rate. Even 60% describes only a change of statistical significance in this table, not a measured false-positive rate or proof of confounding. No inferential tests recomputed.

Figure 1 (67:5) visibly presents only PR size, description length and files changed. It does not display pre-event review-turnaround trends. This does not prove that the authors did not examine them elsewhere, but the figure alone is insufficient to verify parallel trends for review outcomes. Nonrandom timing, different control event dates, merged-PR and active-reviewer selection, and behavior proxies remain limitations; see prior audit. No claim of an established violation of parallel trends. The archive is listed as CC BY 4.0, 437.6 MB, DOI 10.5281/zenodo.20442228; contents, scripts, data versions and checksums not checked. No additional artifact download or execution; licensing and readiness conclusions unchanged.

## Relevance to RQ1

The new documentary check reinforces the need to separate a time trend, an agent-associated contrast, and the causal effect of RTT under comparable tasks. For H1, a prospective latency-controlled comparison with equivalent review obligations is more direct than comparing before/after adoption; faster PR turnaround alone neither identifies reduced active effort nor establishes equal output quality. This is an interpretation of the existing question, not a protocol, new threshold, or baseline decision. P096 remains one indexed work; no new paper, formal proof, experiment, independent replication, or promotion. No novelty claim.
