# Retrospective screening and study-family ledger, tranche 2 — 2026-12-05

Milestone ID: 1. Starting revision: `f92b122c6a38bf931a6b0be1ccf9ed4404bea479`. This bounded archival audit continues [tranche 1](2026-12-05-screening-family-ledger-tranche1.md). Read the canonical index at the starting revision: 103 distinct registered work IDs, 80 full_text_relevant_sections and 23 preprint_full_text_relevant_sections_published_metadata. The union of current and prior evidence_path fields contains 36 unique paths. Retrieved and inspected the remaining 18 sorted paths (delegation-and-escrow through workspace-cost-and-input); all 18 were accessible. Combined with tranche 1's recorded extraction, all 36 paths have now received a screening-pass inspection. This is not an independent full-text audit of 103 papers. No new external literature search or new DOI resolution was attempted; historical queries, primary-source links and access dates are retained in the cited records. Historical retrieval denominator, unrecorded exclusions, reviewer agreement and raw-data overlap remain unknown.

## Selected historical decisions reconciled with the starting index

| Work / identity | Historical decision and current index status | Record |
|---|---|---|
| P064, 2009 ICPC precursor, 10.1109/ICPC.2009.5090030 | Overlapping version excluded from separate count; retain P064 | [delegation/resumption](2026-12-04-delegation-and-resumption.md) |
| Bahnsen et al., 10.1145/3706598.3713685 | Initially deferred; later indexed P066, exact DOI matched; no new addition | [delegation/resumption](2026-12-04-delegation-and-resumption.md), [cue study](2026-12-04-cue-reliability-and-llm-latency.md) |
| Becker et al., arXiv:2507.09089 | Deferred initially, later inspected as supplemental counterevidence; peer-reviewed status not established in historical search; not indexed by DOI | [delegation/resumption](2026-12-04-delegation-and-resumption.md) |
| H-Container VEE 2020, 10.1145/3381052.3381321 | Predecessor explicitly excluded as separate count from P071 | [cross-ISA](2026-12-04-heterogeneous-isa-migration.md) |
| HEXO HPDC 2019 | Preliminary version not separately counted from P073 | [portable runtime](2026-12-04-portable-runtime-checkpoints.md) |
| Chiwawa arXiv:2611.27225 | Later manuscript of P075, publication DOI 10.1145/3774898.3778040; exact DOI indexed once | [portable runtime](2026-12-04-portable-runtime-checkpoints.md) |
| Extended Supercloud journal version | Not separately counted from P051 | [mobility](2026-12-04-mobility-and-offline-authority.md) |
| Offline SSI, 10.1016/j.comnet.2022.109434 | Deferred in original pass, DOI access failed; no new eligibility judgment | [mobility](2026-12-04-mobility-and-offline-authority.md) |
| Wharf, arXiv:2410.15894 | Supplemental inspected preprint, peer-reviewed status not established in historical search; not indexed by DOI | [Wasm host recovery](2026-12-04-wasm-host-resource-recovery.md) |
| Nomad, 10.1109/IC2E52221.2021.00032 | Repeated deferred lead, one identity; no exact DOI match | [Wasm host recovery](2026-12-04-wasm-host-resource-recovery.md), [VDI economics](2026-12-04-vdi-economics-and-power-measurement.md) |
| Outatime, 10.1145/2742647.2742656 | Repeated deferred lead, 2014 report not a second work; no exact DOI match | [rendering](2026-12-04-mobile-rendering-interaction.md), [speculation](2026-12-04-speculation-and-interaction.md), [interruption](2026-12-04-interruption-and-notification-cost.md) |
| ITNAC RTT study, 10.1109/ITNAC59571.2023.10368539 | Repeated deferred lead; no exact DOI match | [remote interaction](2026-12-04-remote-interaction-measurement.md), [rendering](2026-12-04-mobile-rendering-interaction.md) |
| Server-centric speculative display, 10.1016/j.jnca.2013.12.003 | Deferred method extraction; no exact DOI match | [speculation](2026-12-04-speculation-and-interaction.md) |
| Chang et al., 10.1155/2013/947234 | Deferred initially, later P079; exact DOI matched | [VDI economics](2026-12-04-vdi-economics-and-power-measurement.md), [VDI workload](2026-12-04-vdi-workload-and-consolidation.md) |
| TeCLA, 10.1007/s11042-021-10708-3 | Deferred initially, later P082; exact DOI matched | [VDI workload](2026-12-04-vdi-workload-and-consolidation.md), [remote interaction](2026-12-04-remote-interaction-measurement.md) |
| Capo FAST 2011; IBM desktop workload IPDPS 2010 | Historical leads, method extraction deferred; identity reconciliation not completed | [VDI workload](2026-12-04-vdi-workload-and-consolidation.md) |
| Kazandjieva et al., 2011 technical report | Supplemental counterevidence, not counted in that pass; check publication lineage before any inclusion | [VDI economics](2026-12-04-vdi-economics-and-power-measurement.md) |
| Lee et al., 10.1007/s11151-024-09984-8 | Deferred full text; no exact DOI match | [device substitution](2026-12-05-device-substitution-review.md) |
| Bao et al., 10.1145/2037373.2037440 | Deferred initially, later P103; exact DOI matched | [device substitution](2026-12-05-device-substitution-review.md), [workspace/input](2026-12-05-workspace-cost-and-input.md) |
| Karlson et al., Mobile Taskflow in Context; Heitmann et al., 2000, PMID 11187687 | Historical abstract-only leads; do not count before method and identity review | [device substitution](2026-12-05-device-substitution-review.md) |
| Zai et al., 10.1093/jamiaopen/ooae083; Yoo et al., 10.1186/1472-6947-12-119 | Former remains deferred and unmatched by DOI; latter exact DOI matches P077 | [workspace/input](2026-12-05-workspace-cost-and-input.md) |

These are 21 selected ledger rows, not 21 unique excluded works, and some repeat tranche 1 leads intentionally to reconcile their later status. Exact DOI index matching is not external DOI verification; absence of a match does not rule out another identifier. P004/P011 and P007 were evidence-depth upgrades rather than new registrations. No count changes.

## Additional dependence and non-poolability flags

| Works | Evidence from existing records | Interpretation for synthesis |
|---|---|---|
| P070/P071/P072 | Overlapping cross-ISA research lineage; P070 and P072 use NPB-related workloads but different hardware and protocols; P071 reports Redis and pre-copy. P072 did not execute Popcorn migration for a direct comparison. | Shared benchmark family is not identical raw data. Do not pool slowdown, energy, service downtime or migration overhead as one outcome. |
| P074/P075/P076 | Related Wasm checkpoint approaches but different evaluations: P074 same-host CPU migration emulation, P075 nested interpreter and SQLite, P076 checkpoint/restore benchmarks. | No demonstrated shared raw data; do not interpret these as independent reproductions of the same migration protocol. Preserve excluded restore crash in P076 and external-resource limitations. |
| P080/P081 | P080 provider SME aggregate observations in 2014; P081 production storage/broker observations in 2016. Different observation units and environments. | The source descriptions distinguish cohorts, not participant/organization identity; overlap not proven. Aggregate session duration and storage-traffic share are incompatible cost proxies. |
| P061/P062/P063 | Writing experiment, support-agent rollout and consultant experiment; different units, interventions and quality checks. | No pooled general AI productivity effect from these records. None manipulates network RTT or PC ownership. |
| P094/P095/P096 and supplemental Becker | P094 combines three company trials, P095 passes outputs from Phase 1 to randomized Phase 2, P096 analyzes AIDev developer-repository pairs; Becker's randomization is per issue within contributors. | Do not treat pooled estimates and constituents, linked phases, or multiple issues/pairs as independent effects. Cross-publication participant/data overlap unknown. |
| P090/P091/P092/P093 | Interruption experiments versus field notification logs; multiple events per participant and selective observation/delivery. | Participant/event units and attrition differ; notification counts are not independent participant samples. |
| P064/P065/P066/P067 | IDE sessions, dyads, repeated interruption episodes and human-LLM participants respectively. | Separate human-task constructs and repeated-measure units; do not infer equivalent tasks or a common RTT effect. |

Sources: [cross-ISA](2026-12-04-heterogeneous-isa-migration.md), [portable runtime](2026-12-04-portable-runtime-checkpoints.md), [Wasm](2026-12-04-wasm-host-resource-recovery.md), [VDI workload](2026-12-04-vdi-workload-and-consolidation.md), [AI work](2026-12-04-ai-workflow-quality.md), [agent work](2026-12-04-agent-work-and-ar-permissions.md), [delegation/resumption](2026-12-04-delegation-and-resumption.md), [interruption](2026-12-04-interruption-and-notification-cost.md), [mobile notifications](2026-12-04-mobile-notification-field-studies.md), [cue reliability](2026-12-04-cue-reliability-and-llm-latency.md).

## Remaining audit limitations and next task

This is a retrospective map, not a completed systematic review or quantitative synthesis. The corpus is a purposive, targeted-search sample; unknown historical denominators cannot be reconstructed from 36 files. The prior corpus audit and both tranches retain selection provenance, but not an exhaustive list of search hits. Next, prepare a prospective, bounded search log with explicit inclusion/exclusion criteria and a recorded result denominator for the selected source/query/window (not global literature coverage), and audit a small set of high-value evidence records against primary text to improve the link between H1–H3 and possible disconfirmation. Record any missing publisher methods and actual DOI corrections separately. No changes to SSOTs, comparator definitions or acceptance thresholds; no milestone promotion. No exact raw-data overlap count established.

Local git ls-remote returned exit 128 (github.com DNS resolution); no checkout and check_repository.py not executed. No candidate code, experiment, independent reproduction, paid API, cloud provisioning or holdout access. JPY 0 additional spending.
