# Literature provenance ledger completion and exit evidence — 2026-12-07 JST

Milestone ID: 1 (open). Start revision: `c4fedb8f076bce9cb7c88ea30d0745f241fddf76`. Bounded documentary audit of existing literature records, not a fresh systematic search or full-method revalidation. No new paper. The purpose is to finish the explicit ledger begun in [continuation](2026-12-06-provenance-audit-continuation.md), [identity audit](2026-12-06-provenance-and-doi-identity-audit.md), and [resource/authority audit](2026-12-07-provenance-resource-authority-audit.md).

## Remaining exact ledger

| Evidence file (relative to this directory) | Current associated IDs |
|---|---|
| 2026-12-04-delegation-and-resumption.md | P064–P065 |
| 2026-12-04-cue-reliability-and-llm-latency.md | P066–P067 |
| 2026-12-04-vdi-economics-and-power-measurement.md | P077–P078 |
| 2026-12-04-vdi-workload-and-consolidation.md | P079–P081 |
| 2026-12-04-mobile-rendering-interaction.md | P085–P086 |
| 2026-12-05-workspace-cost-and-input.md | P103 |
| 2026-12-05-outatime-screening-pilot.md | P104 |
| 2026-12-05-histrio-authority-boundary.md | P105 |
| 2026-12-05-fencing-receiver-boundary.md | P106 |
| 2026-12-05-confirmation-scheduling-h1.md | P107 |
| 2026-12-05-human-attention-coordination.md | P108–P109 |
| 2026-12-06-bounded-deferral.md | P110 |
| 2026-12-06-review-context-and-interruptions.md | P113 |
| 2026-12-06-activity-roaming-interrupted-service.md | P114–P115 |
| 2026-12-06-aura-adaptation-evaluation.md | P119 |
| 2026-12-06-anticipatory-and-isr-method-audit.md | P120 |
| 2026-12-06-isr-lookaside-cas.md | P121–P122 |
| 2026-12-06-soulpad-personalraid.md | P123–P124 |
| 2026-12-06-crash-consistency-methods.md | P125–P126 |
| 2026-12-06-mobile-durability-and-fsync-failure.md | P127–P128 |

All 20 files retrieved at the start revision; inspected search/selection passages and selected method/limitations passages (partial text inspection; not all lines or individual paper cards re-read). All 20 record dated search strings and inclusion/selection rules, including explicit targeted/non-exhaustive limitations. Some records delegate detailed conditions to individual paper cards. Combined with the three preceding disjoint ledgers (31 paths, 96 IDs), the explicit ledger now covers 51/51 current index-linked paths and 128/128 associated IDs. This measures documentary coverage, not independent certification of source methods, relevance, or peer review. The Outatime pilot logs eight visible rows and dispositions for one bounded query; its denominator cannot be extrapolated to all searches. Full historical retrieval and exclusion counts remain unknown.

## Evidence boundaries for exit review

- RQ1: observational resumption proxies (P064/P113), controlled or scripted AI errors (P067/P107/P109), and activity composition (P108) do not estimate a common latency effect. P107's 144 paired tasks are clustered within 48 people. P085 shows the remote-display pipeline can be optimized independently of RTT. An optimized interactive comparator and equivalent task/quality/review obligations are needed; no comparator adopted.
- Economics: P077 reports modeled five-year benefits, P079 uses composite model assumptions and P080 reports provider aggregate session measures. These are not observed costs per correct completed task. P078's energy sampling estimates are local to its dataset.
- RQ2: P119/P120 already optimize task-level resource configuration and switching. P121's portable cache produces large historical resume gains under slow links, while fast links or stale data can reduce the benefit; P122 uses counterfactual analysis on captured VM snapshots. A fair comparison must account for cache preparation, semantics, and useful continuation. No claim of PDC novelty.
- RQ3: P124's crash/device-loss recovery was not implemented in the original prototype, per the stored audit; P125/P126 use bounded crash-testing workloads, not population failure rates; P127/P128 distinguish transaction consistency, durable acknowledgment and ambiguous outcomes. A reliable carried log in the public toy model is an assumption, not a demonstrated device guarantee. P105/P106 show transaction/receiver authority boundaries. No new hypothesis support.

## Final nine null-DOI identity checks

Access date 2026-12-07 JST. Known-item retrieval by opening these nine exact publisher URLs (no new keyword query or historical search denominator). Include only exact current indexed work, matching title, authors, venue and year; exclude any alternate version, landing page or ISBN as separate work or DOI. Metadata/abstract access only, not a new methods audit.

| ID | Primary publication source | Outcome |
|---|---|---|
| P069 | https://www.usenix.org/conference/osdi18/presentation/shan | OSDI 2018, pp.69–87; BibTeX has no DOI |
| P085 | https://www.usenix.org/conference/nsdi25/presentation/li-yang | NSDI 2025, pp.595–611; BibTeX has no DOI |
| P087 | https://www.usenix.org/legacy/event/usenix08/tech/lange.html | 2008 refereed paper, pp.419–432; no DOI shown |
| P089 | https://www.usenix.org/conference/osdi26/presentation/li-tianyu | OSDI 2026, pp.2027–2045; BibTeX has no DOI |
| P097 | https://www.usenix.org/conference/usenixsecurity23/presentation/kim-yoonsang | Security 2023, pp.929–946; BibTeX has no DOI |
| P106 | https://www.usenix.org/conference/osdi-06/chubby-lock-service-loosely-coupled-distributed-systems | OSDI 2006; BibTeX has no DOI |
| P121 | https://www.usenix.org/legacy/events/fast04/tech/tolia.html | FAST 2004, pp.227–238, four authors; no DOI shown |
| P122 | https://www.usenix.org/conference/2006-usenix-annual-technical-conference/design-tradeoffs-applying-content-addressable | ATC 2006; BibTeX has no DOI |
| P124 | https://www.usenix.org/conference/fast-02/personalraid-mobile-storage-distributed-and-disconnected-computers | FAST 2002; BibTeX has no DOI |

All nine exact records retrieved. No new DOI verified; no proof of absence outside publisher metadata. Combined with prior eight and six distinct null-ID checks, 23/23 have a recorded publication identity recheck; keep DOI fields null. No new index entry.

## Milestone 1 decision material (existing exit criterion only)

The milestone registry calls for target 100 verified relevant papers and documented search and inclusion criteria. Index semantics are explicitly screened distinct works, not certified methodological quality. Recomputed 128 rows, 128 unique IDs and normalized titles, 105 unique nonempty DOI strings, 23 null DOI fields, all 128 with source URLs, 98 published relevant-section and 30 author-manuscript relevant-section plus published metadata labels, zero independent-reproduction flags. All 51 current evidence paths now covered by the bounded documentary ledger. This provides evidence of numerical screening coverage and recorded search/selection conditions, but the exact historical retrieval recall/dispositions, publication-version equivalence, and independent relevance/method checks across every work remain unresolved. Some indexed works are design/position contributions rather than empirical studies; a DOI or venue does not by itself prove evidence quality. Do not retroactively invent PRISMA denominators or make full-method verification a new formal gate.

Recommendation for human review: consider whether the documented targeted evidence map satisfies the existing exit criterion, with the above limitations explicitly accepted, or whether a bounded relevance/identity review is needed before transition. Do not claim a comprehensive systematic review. No SSOT/status change, no major publication, no experimental claim, no criteria or baseline change. H1–H3 remain proposed. Next bounded work while transition pending: assemble a paper-level relevance crosswalk tied to RQ1–RQ3 and flag ambiguous/overlapping work families without changing the index; prioritize identity issues affecting whether at least 100 relevant distinct works are supported.
