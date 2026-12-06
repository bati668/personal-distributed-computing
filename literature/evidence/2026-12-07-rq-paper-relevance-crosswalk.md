# Paper-level primary relevance crosswalk — 2026-12-07 JST

Milestone ID: 1 (open). Start revision: `7a1bd7186185f533e4bdba3263d6240917869b9c`. This extends the selected [RQ coverage audit](2026-12-06-rq-coverage-audit.md) and [closure review](2026-12-07-provenance-audit-closure-review.md) with an exhaustive ID allocation, not another selected-paper matrix or a fresh systematic search. No index change.

## Method and counts

Read the entire canonical index at the starting revision and assigned each indexed ID to one primary research-use category, using title and existing evidence context, then checked nine borderline paper cards (P016, P032, P033, P053, P066, P111, P112, P115, P118). IDs below use inclusive ranges. Assignment is an analyst-selected navigation aid: a paper may also inform other questions; assignment does not certify relevance, peer review, causal evidence, novelty or applicability. Programmatically expanded the ranges and compared against the index: 128 assignments, 128 unique IDs, no missing or unknown IDs. Index has 105 non-null DOI strings, 98 published relevant-section labels and 30 manuscript relevant-section plus publication metadata labels. No new registered work.

| Primary category | Exact IDs (inclusive ranges) | Count | Why relevant / restriction |
|---|---|---:|---|
| RQ1 — interaction, scheduling and review | P009–P010, P061–P065, P067, P082–P088, P090–P096, P104, P107–P113, P115 | 31 | Remote interaction baselines, AI task performance and human attention/interruptions; many are adjacent evidence only |
| RQ2 — state, mobility and execution continuity | P001–P003, P005–P008, P012, P019–P020, P025–P031, P051, P068–P076, P089, P105–P106, P114, P116–P123 | 39 | Distributed OS, migration, checkpoints, durable execution, activity context and authority; not all measure full recovery |
| RQ3 — disconnected operation, local resources and recoverability | P004, P011, P013–P018, P021, P032–P033, P053–P060, P124–P128 | 24 | Offload, local-first, invariants, reservations, storage durability; offload is not itself offline fallback |
| Endpoint feasibility (cross-cutting) | P034–P038, P052, P066, P097–P103 | 14 | AR/mobile usability, access control, device substitution and task resumption |
| Resource feasibility and economics (cross-cutting) | P022–P024, P039–P050, P077–P081 | 20 | Inference placement, infrastructure supply, energy, VDI costs and workload characteristics |

94 primary RQ assignments, 34 cross-cutting. These are not 94 directly validated papers or 34 irrelevant papers. The vision explicitly includes interfaces, economic and resource feasibility. Under a narrower hypothetical count limited to primary RQ categories, there would be only 94 entries (six short of the target of 100); this is a sensitivity illustration, NOT an alternative exit criterion or a request to exclude cross-cutting work. No count of independently verified relevant papers is established by this categorization alone.

## Relevance and study-type flags

- P016 is design/qualitative prototype evidence; P032 is an architectural argument; P033 is a position paper. They inform semantics, not a numerical effect estimate.
- P111/P112 are human–robot supervision experiments, not AI/VDI experiments; P115 is an analytical queueing model with illustrative numerical examples, no empirical fitting in the stored card. Transfer of those models to PDC must be tested. P115's source mirror filename differs from the internal title; publication-version equivalence remains unverified.
- P066's physical sorting task supports resumption-interface design, not equivalent distributed knowledge work. P053's Pi verifier results and modeled credential availability concern authority, not task completion. P118 describes task/service mobility, but its inspected prototype lacks comparative transfer/performance measurements.
- Relevant but non-interchangeable outcomes: RQ1 human blocked time, RQ2 semantically equivalent useful continuation, RQ3 recoverable correct work and authoritative acceptance. Do not pool effect sizes across these categories or equate citations with independent experiments.

## Focused work-family recheck

Access date 2026-12-07 JST. Known-item search strings: "Mobile Transaction Management in Mobisnap Springer 10.1007"; "Mobisnap mobile transaction management 2000 reservations conflict avoidance mobile database system 2003 authors"; "10.1145/1066116.1189038 reservations"; "Amoeba performance distributed operating system 1989 experiences 1990 Tanenbaum van Renesse paper"; "Experiences with the Amoeba Distributed Operating System 10.1145/96267.96281"; "Integrating Portable and Distributed Storage Internet Suspend/Resume USENIX". Include only already indexed works and exact publisher/institutional records; no other version or landing page added. Targeted search results, not complete retrieval counts.

| Family | Identity and access | Dependence caution |
|---|---|---|
| P001/P002 Amoeba | [P001 institutional metadata](https://research.vu.nl/en/publications/experiences-with-the-amoeba-distributed-operating-system-3/), DOI 10.1145/96267.96281, 1990, seven authors; [P002 Wiley abstract](https://onlinelibrary.wiley.com/doi/10.1002/spe.4380190303), DOI 10.1002/spe.4380190303, 1989, three overlapping authors. | Distinct journal articles about same project; exact reused measurements unknown; not independent implementations. |
| P058/P059 Mobisnap | [P058 Springer abstract](https://link.springer.com/chapter/10.1007/3-540-44472-6_33), 2000 proceedings citation (online publication 2001), DOI 10.1007/3-540-44472-6_33; [P059 USENIX HTML](https://www.usenix.org/legacy/publications/library/proceedings/mobisys03/tech/full_papers/preguica/preguica_html/index.html), 2003, §§1–2; [institutional DOI metadata](https://novaresearch.unl.pt/en/publications/reservations-for-conflict-avoidance-in-a-mobile-database-system-2/), DOI 10.1145/1066116.1189038. | Same system, overlapping authors and transaction/reservation mechanism, but different articles. P059 elaborates leased reservation types and transparent verification; P058 abstract already describes reservations. Do not count the technique as two independent confirmations; exact raw-data reuse unknown; P058 full method not freshly inspected. |
| P008/P121 ISR | [P121 USENIX HTML](https://www.usenix.org/legacy/event/fast04/tech/full_papers/tolia/tolia_html/fast04.html), FAST 2004, §6.2.1. P008 indexed DOI 10.1109/MCSA.2002.1017484 (not freshly re-opened this run). | P121 explicitly evaluates a portable-cache approach using ISR atop VMware/Coda, including a particular compressed 41 MB memory image and cold-cache resume at different link speeds. This is a dependent system/workload family, not a second independent validation of VM-based mobility. P008/P122 raw trace overlap not established. |

These family flags extend, rather than replace, the earlier [family ledger](2026-12-05-screening-family-ledger-tranche2.md). The present sources give no basis to merge or remove any of the checked distinct publications. Study-family dependence affects synthesis; it does not automatically collapse distinct works for bibliography counting. No complete source-level study-family equivalence audit or pooled inference.

## Decision boundary

The prior documentary exit review remains available. A human may accept the targeted literature map against the existing broad scope, or request additional direct source/relevance verification. The crosswalk cannot resolve that decision. Do not adopt a narrower count or change the milestone register. Next bounded work: distinguish candidate comparator versus contextual evidence inside RQ2 or RQ3, prioritizing identity/semantics and a genuinely relevant public baseline before any protocol adoption. No experiment, independent reproduction, new formal proof, validation, or major claim.
