# Milestone 1 — incremental documentary exit audit

Date: 2026-12-08 JST. Milestone ID: 1 (open). Starting revision `18007192c69b4aff3701faa0241e764f5c5ed9ca`. This bounded audit extends the December 7 [closure ledger](2026-12-07-provenance-audit-closure-review.md) and [relevance crosswalk](2026-12-07-rq-paper-relevance-crosswalk.md) rather than initiating another paper-count expansion. No new paper, adopted comparator, protocol, experiment, or milestone transition.

## Index and provenance

Recomputed from the immutable start index: 167 rows, 167 unique IDs, 167 titles after NFKC/case/punctuation normalization, 136 distinct nonempty DOI fields, 31 null DOI fields, all 167 with source URLs, 76 unique current evidence paths, 129 published relevant-section depth labels and 38 author-manuscript relevant-section plus publication metadata labels, zero independent-reproduction flags. These are recorded labels, not a fresh certification of all papers or DOI resolutions. Directory listings at the start revision contain every indexed note and evidence path. This is not execution of the repository integrity checker.

The previous 128-work documentary ledger recorded 51 evidence files. The 39 additions P129–P167 map to 25 further files. Retrieved those 25 files and inspected search/inclusion/selection passages; all 25 contain documented targeted searches and selection rules, including version/duplicate handling. The earlier 51-file audit is historical evidence, not repeated here. No reconstructed total search-hit or exclusion denominator. The 104-work count in papers/README.md is stale relative to the canonical index; no README or index change.

| Newly audited evidence record | Associated IDs |
| --- | --- |
| [2026-12-07-rq3-selective-replication.md](2026-12-07-rq3-selective-replication.md) | P129, P130 |
| [2026-12-07-rq3-eyo-practi-custody.md](2026-12-07-rq3-eyo-practi-custody.md) | P131, P132 |
| [2026-12-07-rq3-podbase-cca.md](2026-12-07-rq3-podbase-cca.md) | P133, P134 |
| [2026-12-07-rq3-set-union-knapsack.md](2026-12-07-rq3-set-union-knapsack.md) | P135, P136 |
| [2026-12-07-rq3-fail-stop-workflow-checkpoints.md](2026-12-07-rq3-fail-stop-workflow-checkpoints.md) | P137, P138 |
| [2026-12-07-rq3-intermittent-deadline-scheduling.md](2026-12-07-rq3-intermittent-deadline-scheduling.md) | P139 |
| [2026-12-07-rq3-quality-and-unknown-transfer-capacity.md](2026-12-07-rq3-quality-and-unknown-transfer-capacity.md) | P140, P141 |
| [2026-12-07-rq3-opportunistic-fragmentation.md](2026-12-07-rq3-opportunistic-fragmentation.md) | P142 |
| [2026-12-07-rq3-alf-rapid.md](2026-12-07-rq3-alf-rapid.md) | P143, P144 |
| [2026-12-07-rq3-incremental-maximization.md](2026-12-07-rq3-incremental-maximization.md) | P145, P146 |
| [2026-12-07-rq3-randomized-incremental-knapsack.md](2026-12-07-rq3-randomized-incremental-knapsack.md) | P147, P148 |
| [2026-12-08-rq3-incremental-decremental.md](2026-12-08-rq3-incremental-decremental.md) | P149 |
| [2026-12-08-rq2-rq3-migration-output-commit.md](2026-12-08-rq2-rq3-migration-output-commit.md) | P150, P151 |
| [2026-12-08-rq2-rq3-output-commit-rpc.md](2026-12-08-rq2-rq3-output-commit-rpc.md) | P152, P153 |
| [2026-12-08-rq3-ecac-local-first.md](2026-12-08-rq3-ecac-local-first.md) | P154 |
| [2026-12-08-rq3-conloc-guardts.md](2026-12-08-rq3-conloc-guardts.md) | P155 |
| [2026-12-08-rq3-causal-stability-churn.md](2026-12-08-rq3-causal-stability-churn.md) | P156, P157 |
| [2026-12-08-rq3-delta-state-rejoin.md](2026-12-08-rq3-delta-state-rejoin.md) | P158, P159 |
| [2026-12-08-rq3-elastic-replication-fairness.md](2026-12-08-rq3-elastic-replication-fairness.md) | P160 |
| [2026-12-08-rq3-bayou-dynamic-membership.md](2026-12-08-rq3-bayou-dynamic-membership.md) | P161 |
| [2026-12-08-rq3-replication-acknowledgment.md](2026-12-08-rq3-replication-acknowledgment.md) | P162 |
| [2026-12-08-rq3-diskless-recovery.md](2026-12-08-rq3-diskless-recovery.md) | P163, P164 |
| [2026-12-08-rq3-dynastore-reconfiguration.md](2026-12-08-rq3-dynastore-reconfiguration.md) | P165 |
| [2026-12-08-rq3-reconfiguration-performance.md](2026-12-08-rq3-reconfiguration-performance.md) | P166 |
| [2026-12-08-rq3-personal-server-synthesis.md](2026-12-08-rq3-personal-server-synthesis.md) | P167 |

## Relevance sensitivity and source identity spot checks

For the 39 added IDs, an intentionally conservative navigation split is: 23 system/semantic papers (P129–P133, P150–P167) and 16 supporting method/context papers (P134–P149: caching, optimization, workflow checkpoints, intermittent power and transfer scheduling). This classification is analyst judgment, not a new exclusion criterion; supporting papers can be relevant to the broad mission but do not directly test PC replacement. The previous crosswalk allocated 94 of 128 to primary RQs and 34 to cross-cutting topics; those primary categories already contain some adjacent evidence. Retaining those 94 allocations and only the 23 system/semantic additions yields 117 navigation entries; this is a sensitivity illustration, not 117 independently certified relevant works, nor a uniform reclassification of the first 128. Neither count constitutes independent scientific validation.

Known-item web searches on 2026-12-08: "USENIX Eyo Device-Transparent Personal Storage ATC 2011 PodBase Autonomous Storage Management Personal Devices 2011"; "USENIX Cimbiosys Perspective Semantic Data Management for the Home partial replication 2009 paper"; "set union knapsack problem Goldschmidt Nehme Yu 1994 kernel based tabu search Wei Hao 2021 DOI". Include only exact already indexed identities; no new works or alternate versions. Targeted results, not a comprehensive search. Fresh publication metadata/abstract or HTML section access only for the following four works; full methods and raw data not re-audited.

- P130 [FAST 2009 publisher metadata](https://www.usenix.org/conference/fast-09/perspective-semantic-data-management-home), [published HTML §§4.2–4.3](https://www.usenix.org/legacy/events/fast09/tech/full_papers/salmon/salmon_html/index.html): partial file replication and reliability; no claim of arbitrary executable task recovery. The later login summary is not a new work.
- P131 [ATC 2011 publisher metadata](https://www.usenix.org/conference/usenixatc11/eyo-device-transparent-personal-storage) and P133 [ATC 2011 publisher metadata](https://www.usenix.org/conference/usenixatc11/autonomous-storage-management-personal-devices-podbase) with [conference abstracts](https://www.usenix.org/legacy/event/atc11/tech/techAbstracts.html): distinct author lists and contributions (transparent object management vs automated replication goals); same session does not imply duplicate work. Neither abstract establishes recovery of arbitrary task execution after sudden loss. PodBase's abstract describes a ten-household study; no fresh experimental-condition extraction beyond abstract/previous records. Publisher BibTeX shows no DOI for P130, P131 or P133; absence elsewhere is not proved.
- P135 [Wiley article metadata/abstract](https://doi.org/10.1002/1520-6750%28199410%2941%3A6%3C833%3A%3AAID-NAV3220410611%3E3.0.CO%3B2-Q) confirms the 1994 Goldschmidt/Nehme/Yu work and shared-element weight model. It is directly useful as an optimization counterexample/comparator family for shared dependencies, not an experiment on phones, networks or PDC. Prior method evidence is linked above; no algorithm adopted or executed.

## Decision material

The unchanged milestone requires a target of 100 verified relevant papers with documented search and inclusion criteria. The indexed screening target and documentary ledger coverage are established as described above. The literature map is targeted and non-exhaustive; selection recall, independent identity/relevance verification across all works, full methodological checks and possible study-family overlap remain uncertain. There is no basis for a pooled effect estimate or a general PC-replacement claim. Recommend human review of milestone closure using the existing criterion and the [December 7 decision brief](../research_gaps/2026-12-07-m1-exit-and-h3-public-protocol-decision.md), with these limitations accepted or a bounded specific recheck requested. Do not add a new gate or treat 167 as 167 independent experiments.

For further work under the existing governance, focus on checking real application comparison readiness against ordinary local-first systems, and define the smallest falsifiable RQ3 workload before candidate design. The [composition counterevidence](../research_gaps/2026-12-08-rq3-composition-counterevidence.md) remains provisional: test whether ordinary durable local-first plus equivalent dependencies suffices before proposing a new algorithm. No formal direction or threshold change. H1–H3 remain unvalidated. No holdout access, new scientific execution, independent reproduction, or promotion. Additional spending JPY 0.
