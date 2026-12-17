# P107 — analysis unit and domain aggregation

Date: 2026-12-17 JST. Milestone ID: 1 (open). Starting revision: `be89fa21c9d5f782c8c25a950b09ce61d32c56d6`. Additional spending JPY 0. Known-item follow-up: `"When Should Users Check" Zhou confirmation frequency agentic AI tasks error location counterbalancing CHI 2026`. Existing work, not a new identity or a systematic discovery pass. DOI [10.1145/3772318.3790655](https://doi.org/10.1145/3772318.3790655), CHI 2026 (April 13–17). [Author lab metadata](https://tail.cc.gatech.edu/publications/zhou-chi-2026/); [author manuscript v4 HTML](https://arxiv.org/html/2510.05307v4) and [v4 PDF](https://arxiv.org/pdf/2510.05307v4) (latest PDF endpoint returned v4 dated September 15, 2026; pages 9–11 visually checked, one-based). v4 is now accessible, unlike the prior reviews. Publisher byte equivalence not established. See [original review](2026-12-05-confirmation-scheduling-h1.md), [recurrence audit](2026-12-06-p107-recurrence-audit.md), [Figure 5 audit](2026-12-06-p107-figure5-repair-semantics.md), and [critical-path gap](../research_gaps/2026-12-05-confirmation-critical-path.md). This follow-up concerns the empirical analysis denominator, not the recurrence or an allegation of an erroneous result.

## Study design and unresolved analysis population

Sections 6.1–6.6 describe scripted simulation of shopping, image editing and a game, with fixed step timing and injected error location, 48 university-community participants, two paired conditions in each domain and one additional counterbalanced no-error trial per person. The planned paired dataset has 144 person-domain differences, nested within 48 people; the extra trial is not another complete pair. There is no manipulated WAN RTT or real distributed-work deployment.

Section 7.1 reports the following rounded values (seconds):

| Domain | Intermediate mean | End minus intermediate | Reported t degrees of freedom |
|---|---:|---:|---:|
| Shopping | 225.33 | 47.60 | 47 |
| Image editing | 215.85 | 17.41 | 47 |
| Overcooked | 264.51 | 49.03 | 40 |
| Pooled | 228.86 | 35.84 | 143 |

Under ordinary paired t-test degrees of freedom n-1, the domain rows would correspond to 48,48,41 pairs (137 total), whereas the pooled row would correspond to 144. The paper's reported summary alone does not identify whether a different analysis population, test, exclusion, or aggregation convention was used. Do not infer that seven observations were lost or fabricate their values.

## Conditional arithmetic check

For hypothetical common-population weighting, define M = sum(w_d M_d)/sum(w_d) and S = sum(w_d S_d)/sum(w_d), where M_d is the reported intermediate mean and S_d the reported saving. The implied end mean is M+S. Rounded arithmetic:

| Assumed weights | Intermediate | Saving | End |
|---|---:|---:|---:|
| 48,48,48 | 235.23 | 38.01 | 273.24 |
| 48,48,41 | 233.73 | 37.45 | 271.18 |
| Published pooled values | 228.86 | 35.84 | 264.70 |

Neither assumed weighting reconstructs the published pooled values. These are arithmetic checks of stated summaries, not a reanalysis, correction of the authors' estimate, proof of bias or new scientific experiment. Individual observations, inclusion/exclusion records, exact test implementation and treatment of the no-error trials were not acquired. Do not recompute p-values from assumed weights or treat the domain means as independent participants. Earlier evidence already notes participant nesting; this record adds the explicit cross-table denominator/aggregation check and confirms v4 access.

## RQ1 relevance

A confirmation scheduler can lower redo time independently of network conditions. The published pooled 13.54% improvement cannot be interpreted as a latency-sensitivity estimate or directly imported as an expected PDC effect. For a future matched comparison, retain per-person/domain paired records (including failures), planned and analyzed denominators, reasons for exclusions, and explicit workload weights. Report person-level uncertainty accounting for repeated trials, and separate errors/no-error conditions without treating unpaired trials as paired observations. A fixed error mix does not identify a deployment-average effect. If standard intermediate confirmation plus durable messaging matches PDC under equal quality, no residual PDC benefit is established. No new protocol, metric threshold, comparator adoption or licensing decision.

No executable artifact, software license or participant data verified; the manuscript license is not a code license. No execution, independent reproduction, proof, index change or promotion.
