# Retrospective screening and study-family ledger, tranche 1 — 2026-12-05

Milestone ID: 1. Starting revision: `3cd590fe9cb2d80e8a74b7fd18a0175315975439`. This is an internal provenance audit of already collected public literature, not a fresh systematic search or an independent source review. The canonical index contains 103 distinct registered work identities; its current and prior evidence_path fields reference 36 unique evidence files. Extracted search/selection passages from the first 18 sorted evidence paths (2026-12-03-durable-execution through 2026-12-04-cue-reliability-and-llm-latency); a connector orchestration call limit interrupted the remaining batch. Read the full relevant offline, Amoeba/Sprite, Mobisnap, cloudlet, retry/EdgeVDI, spatial and latest workspace records separately, along with the previous corpus audit. No raw search-result exports exist in the inspected records. No historical retrieval denominator, PRISMA flow count, reviewer agreement or dataset independence inferred. No new web query in this archival iteration: historical search strings and source access dates remain in the linked records.

## Explicit screening decisions reconstructed (selected, not exhaustive)

| Work or lead | Decision at the recorded search | Evidence / historical query provenance |
|---|---|---|
| Coda 1991 conference version | Same work as P013; not a second counted identity | [offline record, 2026-12-03](2026-12-03-offline-state-and-phone-resources.md) |
| Bayou alternate SIGOPS publication DOI 10.1145/224057.224070 | Alias of P015, not another work | [offline record](2026-12-03-offline-state-and-phone-resources.md) |
| Beldi arXiv:2010.06706 | Extended version of P025, not separately counted | [durable record, 2026-12-03](2026-12-03-durable-execution.md) |
| Netherite 2021 preprint and 2025 extended journal version | Not separately counted from P027 per existing decision | [durable record](2026-12-03-durable-execution.md) |
| Carry/Find, 10.1109/MPRV.2026.3676231 | Deferred: original paper unavailable; repeated leads are one work | [multitier record](2026-12-03-multitier-ai.md), [durable record](2026-12-03-durable-execution.md) |
| SEC 2025 edge offload, 10.1145/3769102.3770616 | Deferred: abstract and failed PDF access | [durable record](2026-12-03-durable-execution.md) |
| Pavanatto 2021 monitor comparison | Initially deferred, later included as P036; not a second new record | [endpoints](2026-12-03-endpoints-and-xr.md), [spatial record](2026-12-03-spatial-performance-and-energy.md) |
| AWS transactional outbox guidance | Supplementary nonpaper source; excluded from paper count | [endpoints record](2026-12-03-endpoints-and-xr.md) |
| Medeiros 2022 10.1109/TVCG.2022.3203002; Liu 2025 10.1109/TVCG.2025.3590002 | Deferred at spatial search; abstract only; not indexed by these DOI strings at start | [spatial record](2026-12-03-spatial-performance-and-energy.md) |
| NREL report 72677 | Deferred; full text unavailable in that search | [spatial record](2026-12-03-spatial-performance-and-energy.md) |
| AI study arXiv:2507.09089 | Deferred; method and publication review pending in source record | [AI workflow record, 2026-12-04](2026-12-04-ai-workflow-quality.md) |
| CHI 2024 AR resumption 10.1145/3613904.3642666 | Deferred: direct DOI retrieval failed in that search | [cue record, 2026-12-04](2026-12-04-cue-reliability-and-llm-latency.md) |
| Arya and LensCap | Deferred in agent/AR pass, later included P099/P098 | [agent record](2026-12-04-agent-work-and-ar-permissions.md), [AR boundaries record](2026-12-04-ar-input-output-boundaries.md) |
| Zai et al. 2024, 10.1093/jamiaopen/ooae083 | Deferred: cost denominator and raw supplement not obtained | [workspace record, 2026-12-05](2026-12-05-workspace-cost-and-input.md) |
| Yoo et al. 2012, 10.1186/1472-6947-12-119 | Already P077; no new identity | [workspace record](2026-12-05-workspace-cost-and-input.md) |

Historical status is not a new eligibility judgment. The prior reports record exact targeted queries, DOI/source URLs, access depths and reasons. The unenumerated results remain unknown. This table deliberately preserves the chronology of deferred-to-included transitions rather than treating deferrals as permanent exclusions. For the next tranche, inspect the remaining evidence paths and reconcile lead status against the entire index; retain provenance and unknown denominators.

## Study-family and dependence flags

| Indexed works | What the source review establishes | Treatment before any quantitative synthesis |
|---|---|---|
| P001/P002 Amoeba | Shared system lineage; different descriptive/performance publications; overlap in raw runs not established | Same system family; dataset overlap unknown |
| P005/P006 Sprite | Shared distributed OS; process-migration mechanism and distinct reported benchmarks; raw overlap unknown | Same system family; do not call independent reproduction |
| P012/P031 VM Handoff/EdgeVDI | Later article explicitly extends earlier handoff mechanisms; later distributed-data workload also reported | Do not count reused handoff results twice; exact experiment-level overlap remains unknown |
| P013/P014 Coda | Same system; 1992 mechanism/performance and later deployment experience; trace-level overlap unknown | Separate bibliographic records, dependent lineage; do not assume distinct trace samples |
| P058/P059 Mobisnap | Earlier design account and later simulated reservations evaluation of same system | Design account is not another empirical estimate; do not count as separate system replication |
| P036/P037 virtual monitors | Follow-up, reported samples 18 and 27, different hardware/conditions; participant identity overlap not verified | Different study designs; no pooling as identical comparisons or independent replication |
| P025/P030 Beldi/Boki | BokiFlow adapts Beldi and evaluates a port of Beldi as comparator | Method/comparator lineage, not evidence of shared raw data; classify separately from confirmed duplication |

Sources: [Amoeba/Sprite](2026-12-04-amoeba-sprite-method-review.md), [cloudlet/migration](2026-12-04-cloudlet-and-edge-migration-review.md), [retry/EdgeVDI](2026-12-03-retry-and-edgevdi.md), [offline](2026-12-03-offline-state-and-phone-resources.md), [Mobisnap](2026-12-04-invariant-confluence-and-mobisnap.md), [spatial](2026-12-03-spatial-performance-and-energy.md). These are inherited source inspections, not new primary-source retrieval. Neither shared authorship nor shared platform proves reuse of raw observations. No exact overlap count can be established. Study-family flags are screening metadata only; they do not remove bibliographic identities, change evaluation criteria, or select a scientific comparator.

## Interpretation and exit state

A count of 103 works does not represent 103 independent experiments. For RQ2/RQ3, the lineage flags matter because multiple descriptions of one migration or offline system cannot by themselves increase confidence that it generalizes across systems. For RQ1, distinct task, device and review obligations still prevent pooling heterogeneous outcomes. No evidence synthesis, new effect estimate, causal claim, or hypothesis promotion. Milestone 1 remains open. Next: finish the remaining evidence-path audit and check further families (e.g., portable runtimes, AI and cloud workload traces) at experiment level with primary sources if required. No numerical thresholds changed.

Local git ls-remote failed with exit 128 (github.com DNS resolution). No local checkout, so check_repository.py not executed. No candidate execution, code edits, cloud provisioning, paid API or holdout access. JPY 0 additional spend.
