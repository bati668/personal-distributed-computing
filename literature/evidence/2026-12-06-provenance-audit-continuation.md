# Search provenance continuation and evidence-type audit — 2026-12-06 JST

Milestone ID: 1. Starting revision: `fba93bfed7471a5f07a217f161a939c0cba9ee91`. Continuation of [previous bounded audit](2026-12-06-search-provenance-audit.md). Reviewed the full stored text of 14 distinct current index-linked evidence files, covering 36 distinct work IDs. This is a documentary audit of prior extraction records, not a fresh full-text review of all 36 primary sources. The previous audit did not enumerate all 15 inspected paths, so overlap cannot be resolved; do not add 14 to 15 as unique cumulative coverage.

## Exact audit ledger
All rows contain dated literal search queries and inclusion criteria, and discuss source methods/limitations. Historical complete search-return denominators and complete exclusion ledgers were not established.

| Evidence file (same directory) | Work IDs |
|---|---|
| 2026-12-04-ai-workflow-quality.md | P061–P063 |
| 2026-12-04-checkpoint-and-disaggregated-os.md | P068–P069 |
| 2026-12-04-heterogeneous-isa-migration.md | P070–P072 |
| 2026-12-04-portable-runtime-checkpoints.md | P073–P075 |
| 2026-12-04-wasm-host-resource-recovery.md | P076 |
| 2026-12-04-remote-interaction-measurement.md | P082–P084 |
| 2026-12-04-speculation-and-interaction.md | P087–P089 |
| 2026-12-04-interruption-and-notification-cost.md | P090–P091 |
| 2026-12-04-mobile-notification-field-studies.md | P092–P093 |
| 2026-12-04-agent-work-and-ar-permissions.md | P094–P097 |
| 2026-12-04-ar-input-output-boundaries.md | P098–P100 |
| 2026-12-05-device-substitution-review.md | P101–P102 |
| 2026-12-06-shared-operator-attention.md | P111–P112 |
| 2026-12-06-aura-abc-tasktracer.md | P116–P118 |

## Provisional evidence-role classification
Assign one primary role per work for this bounded audit (not a publication-quality ranking, and hybrid methods are possible):
- AI/work empirical studies (6): P061–P063, P094–P096. Randomized and nonrandomized studies must be distinguished; P096 is an observational emerging-results conference paper, not mature causal evidence.
- Human/device/attention empirical studies (10): P088, P090–P093, P101–P102, P111–P112, P116. Includes qualitative role-play, small lab studies, and observational device-use panels; not a homogeneous set.
- Systems/security implementation and measurement (18): P068–P076, P082–P084, P087, P089, P097–P100. Includes emulation, microbenchmarks, controlled deployment, and hybrid user studies; source-specific conditions are retained in the linked records. P075 has a mock comparator; P074 uses same-host emulation rather than cross-host transfer.
- Architectural/prototype descriptions without measured equivalent-task outcomes in inspected sections (2): P117, P118. Relevant as prior art; do not count as controlled performance evidence.

All 36 have identifiable published-work claims in the existing records; this pass does not independently certify every venue's peer-review process or verify each DOI. The index lacks a publication_type field for all 128 rows. No change to the index or counting rule is proposed. No official manuals or uncounted leads should be treated as papers.

## Selective primary publication checks (2026-12-06)
Search strings: "Aura architectural framework user mobility ubiquitous computing environments Sousa Garlan 2002 Springer WICSA TaskTracer desktop environment multitasking knowledge workers ACM 2005 publication"; "Does Working with AI Agents Change How Developers Code Test and Review ESEM 2026 emerging results LIPIcs"; "Mobile Device Type Substitution Finley Soikkeli 2018 ACM IMWUT Aalto". Targeted metadata/abstract cross-check, not a systematic search or new indexed-paper screening.
- P096: https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.67 and https://drops.dagstuhl.de/entities/volume/LIPIcs-volume-394 identify the work and its Emerging Results, Vision & Reflection track, publication 2026-10-05. Author-reported 669 developer units and 228 controls; association-based design. The conference paper is CC BY 4.0 per publisher (paper license only, no software license inference).
- P101: https://research.aalto.fi/en/publications/mobile-device-type-substitution/ explicitly labels journal article as peer-reviewed, DOI 10.1145/3191740. Observational device-use substitution, not a device-removal experiment.
- P118: https://www.cs.cmu.edu/~able/publications/wicsa3-aura/ identifies the WICSA 2002 proceedings chapter, pp. 29–43 and implemented architecture. Abstract confirms task-centric adaptation; no new performance evidence extracted. Technical report versions not counted.
Only these three publication identities were externally cross-checked in this pass. Full methods and raw data not re-inspected today. No source PDF redistributed.

## Exit evidence and limits
Index at start: 128 distinct IDs and normalized titles, 105 distinct nonempty DOI strings; 98 publisher relevant-section labels, 30 author-manuscript relevant-section plus published metadata labels; 51 current distinct evidence paths; no independent reproduction flags true. The 100-work numerical target is exceeded as indexed screening; the actual milestone calls for verified relevant papers and documented search and inclusion criteria. The exact historical retrieval denominators, recall, and complete dispositions are unknown. Published design work is relevant prior art but not proof of an empirical claim. No H1–H3 validation, experiment, milestone promotion or revised criteria. Recommend human review of the distinction between a bounded evidence map and a comprehensive systematic review; no change to scope or formal requirements. Next audit should use this explicit path ledger to avoid duplication and inspect other evidence paths, and resolve publication identity and method-depth uncertainties without fabricating historical searches.
