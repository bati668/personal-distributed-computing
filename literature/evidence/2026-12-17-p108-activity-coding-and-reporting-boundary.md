# P108 — Activity coding and reported-statistic boundary

Date: 2026-12-17 JST. Milestone ID: 1 (open). Starting revision: `0bb379fa5fa1d5b34cb59d1303689b765ae4f920`. Additional spending: JPY 0. Targeted source follow-up, not a PDC experiment, independent reproduction, or major scientific claim.

## Search and identity

Known-item query: "Cocoa Co-Planning and Co-Execution with AI Agents Feng CHI 2026 lab study task completion inspection time authors arxiv". Feng et al., CHI 2026 (April 13–17), DOI https://doi.org/10.1145/3772318.3791673. Retrieved [author-hosted proceedings-format PDF](https://kevinpjk.github.io/assets/pdf/cocoa_chi_2026.pdf) (23 pages; first page, pp. 10–12 one-based images inspected; sections 5.4, 6, 6.1, Appendix G text inspected) and [arXiv v4](https://arxiv.org/html/2412.10999v4) (landing/contents). DOI and proceedings imprint verified on author-hosted PDF, not publisher-byte identity. Article CC BY 4.0 notice is not a software license. [Previous v3 review](2026-12-05-human-attention-coordination.md), [P108 card](../papers/p108-cocoa-2026.md), [P101–110 adjudication](2026-12-14-m1-relevance-adjudication-p101-p110.md) retained. No extra identity or index-depth relabeling in this follow-up. No exhaustive discovery denominator.

## New specific source question: can passive inspection reduction identify human waiting or total effort?

Within-person lab study n=16, approximately 25 minutes each condition, two comparable but distinct participant-defined literature-related tasks assigned randomly to interfaces; participants aimed for progress within a fixed time, not a common quality-gated completion endpoint. Field deployment n=7 for a week, formative n=9. The lab baseline is a chat interface with document editor, not a remote desktop under manipulated network conditions. Section 5.4 acknowledges imperfect correspondence between the coded interaction categories: Cocoa co-execution includes human-assigned steps in addition to modifying agent output, whereas baseline editing uses prompts. Figure 8 explicitly mixes facilitator interaction and system waiting in the residual category. Thus neither inspection nor residual time identifies human-blocked time.

| Reported normalized session share | Cocoa (%) | Chat baseline (%) |
|---|---:|---:|
| Planning / prompting for planning | 21.5 | 17.4 |
| Co-execution / editing prompts | 15.2 | 3.1 |
| Passive output inspection | 33.6 | 54.1 |
| Residual (arithmetic complement, rounded) | 29.7 | 25.4 |

Computed complements: 100 minus the three reported shares. Total coded activity is 70.3 vs 74.6%; residual is 4.3 percentage points higher in Cocoa, but its unknown decomposition precludes interpreting this as extra waiting. At a hypothetical common 25-minute duration, passive inspection changes by -5.125 minutes, co-execution/editing by +3.025 minutes, planning by +1.025 minutes, residual by +1.075 minutes. These are arithmetic illustrations of rounded shares, not measured individual durations or equal-function effort effects. No inference from an aggregate share to completion productivity.

## Reporting checks on the proceedings-format source

Table 2 gives 86 completed steps and 28 edits, with a printed percentage of 36.5%; the body reports 32.6%. With 86 as denominator, 100*28/86 = 32.5581%, consistent with body rounding. An alternative denominator is not documented in the inspected table. This is an unresolved reporting discrepancy; it does not establish a problem with underlying observations.

For the reported inspection paired t statistic t(15)=3.95 and p<.001, recompute 2*StudentT.sf(3.95, 15) = 0.0012835177, while one-sided sf = 0.0006417588. For co-execution t=4.29 the two-sided p=0.0006446446. Planning t=1.01 yields two-sided p=0.3285110. Local calculation using scipy.stats.t, no source code executed. The first reported threshold is compatible with a one-sided test, but not the ordinary two-sided p at the printed statistic; test direction and unrounded results not resolved. No claim of data error. At the conventional .05 level the first comparison would still be significant. No participant data, code, software license, or original analysis scripts retrieved. These are arithmetic consistency checks, not reanalysis of raw data or an independent replication.

## Implication for RQ1

For a later matched comparison, separately log system waiting, facilitator/research overhead, useful concurrent work, review, correction and direct human task execution, with the same semantics across interfaces. Keep the quality-gated task outcome distinct from fixed-duration activity proportions. A conventional remote desktop with the same agent and editable plan is a competing explanation; no comparator adopted, no numerical criterion added. The existing H1 is challenged if apparent latency benefit disappears under equal quality and actual blocked-time accounting. This extends the existing [critical-path note](../research_gaps/2026-12-12-rq1-critical-path-and-resumption.md) without duplicating it as a new gap or claiming novelty. No WAN/device experiment or formal proof.