# Milestone 1 — incremental coverage and closure brief (193 works)

Date: 2026-12-12 JST. Milestone ID: 1 (open). Starting revision: `fb9b313c82f31ac6869c65e982e063bfa6cd00c6`. Bounded documentary audit extending the [167-work audit](2026-12-08-m1-incremental-exit-audit.md) and [128-work relevance crosswalk](2026-12-07-rq-paper-relevance-crosswalk.md). No new paper, new external search, experiment, or source-method certification in this iteration. Retrieval: pinned repository index, directory listings and named evidence records; inclusion: all 26 incremental IDs P168–P193, not another version or landing page. The prior query strings and selection rules were inspected in the current 24 evidence-file openings (header/search passages only).

## Inventory and provenance

193 entries, 193 distinct IDs and normalized titles (NFKC, lowercase, remove non-letter/non-number characters); 153 populated and unique lowercase DOI strings, 40 null; 149 published relevant-section labels, 44 author/preprint relevant-section plus publication metadata labels, zero independent-reproduction flags. All entries have title, note/evidence path, source URLs and screening date; all indexed note and evidence paths present in their pinned directory listings. These checks are not the repository checker or independent source validation. Literature README still reports 103; use canonical index instead, no overwrite.

The 26 additions map to the following 24 evidence records (relative to this directory). Each retrieved record has a search expression and selection/inclusion or duplicate-handling rationale in its inspected opening; P190's inclusion is documented by the pivot away from the inaccessible source and distinct identity check rather than a separate inclusion heading. Combined with the historical 76-path audit this accounts for 100 current evidence paths; earlier files were not all reread. Historical exhaustive search retrieval/exclusion denominator and independent reviewer agreement remain unknown.

| IDs | Evidence record |
| --- | --- |
| P168–P169 | 2026-12-09-endpoint-retirement-reasons.md |
| P170 | 2026-12-09-pc-replacement-risk-set.md |
| P171 | 2026-12-09-trusted-mobile-io-lifecycle.md |
| P172 | 2026-12-09-trusted-display-action-binding.md |
| P173–P174 | 2026-12-09-lease-clock-session-boundaries.md |
| P175 | 2026-12-09-multi-service-compensation-boundaries.md |
| P176 | 2026-12-10-rq2-migration-continuation-endpoints.md |
| P177 | 2026-12-10-rq2-checkpoint-state-exclusion.md |
| P178 | 2026-12-10-rq2-dependency-validated-replay.md |
| P179 | 2026-12-10-rq2-cache-result-binding.md |
| P180 | 2026-12-10-rq2-provenance-freshness.md |
| P181 | 2026-12-10-p181-session-state-and-device-handoff.md |
| P182 | 2026-12-10-p182-local-first-browser-custody.md |
| P183 | 2026-12-11-p183-roaming-vs-host-loss.md |
| P184 | 2026-12-11-p184-recovery-dependency-boundary.md |
| P185 | 2026-12-11-p185-segank-refresh-vs-availability.md |
| P186 | 2026-12-11-p186-migration-completion-denominator.md |
| P187 | 2026-12-11-p187-forecast-bound-vs-realized-error.md |
| P188 | 2026-12-11-p188-prediction-vs-migration-accuracy.md |
| P189 | 2026-12-11-p189-cell-prediction-vs-service-continuity.md |
| P190 | 2026-12-11-p190-cache-and-replay-boundary.md |
| P191 | 2026-12-11-p191-replay-tail-and-output-boundary.md |
| P192 | 2026-12-11-p192-unum-dependency-local-gc.md |
| P193 | 2026-12-11-p193-scmp-reclamation-vs-outcome.md |

## Primary relevance allocation extension

Keep the previous 128 assignments unchanged; add a single primary navigation label to each of P129–P193 based on title and prior evidence. Ranges inclusive; labels are analyst judgment, not exclusion or quality ratings. A paper can inform other questions; primary assignments cannot quantify direct causal evidence.

| Primary category | Earlier 128 | Added IDs | Current |
| --- | ---: | --- | ---: |
| RQ1 | 31 | P183 | 32 |
| RQ2 | 39 | P150–P153, P173–P181, P184, P186–P193 | 61 |
| RQ3 | 24 | P129–P149, P154–P167, P182, P185 | 61 |
| Endpoint | 14 | P171–P172 | 16 |
| Resource/economics | 20 | P168–P170 | 23 |

Counts sum to 193; added ranges partition the 65 incremental IDs. Of those additions, 59/65 (90.8%) primarily serve RQ2/RQ3 under this allocation. RQ1 has one new primary allocation (Mosh, not an AI study). Earlier works were also revisited, so the count does not measure research time or quality. Across the corpus, 122/193 (63.2%) are primarily RQ2/RQ3. Do not infer global publication scarcity or saturation from our targeted corpus.

## Specific gaps and evidence for prioritization

- RQ1: the [P067 review](2026-12-04-cue-reliability-and-llm-latency.md) tests LLM response onset rather than WAN RTT; [P107](2026-12-05-confirmation-scheduling-h1.md) has scripted errors and 48 participants with 144 nested pairs; [P094](2026-12-10-p094-assignment-adoption-audit.md) addresses coding assistant access/uptake, not network resilience. Seek an equivalent-task comparison with equal AI availability, randomized network conditions, human-blocked time, review/correction and objective quality; include an optimized remote interactive baseline, not an artificially weak desktop. No verified direct joint comparison in the selected records, not proof of its absence elsewhere.
- Endpoint: [P035 published-version audit](2026-12-11-p035-published-ar-hybrid-method-audit.md) reports 28/143 diary sessions alongside a conventional computer (9/14 participants); self-selected sessions and an AR laptop with its own processor, not an intervention removing PC ownership. [P036/P037](2026-12-03-spatial-performance-and-energy.md) use existing computer hosts. Seek a phone + wearable + borrowed/remote-compute study with required versus optional PC fallback, software compatibility and sustained work outcomes. Do not reinterpret display substitution as PC substitution.
- Economics: [P077](2026-12-04-vdi-economics-and-power-measurement.md) models hospital VDI benefits over five years, not observed five-year realized savings; [P078](2026-12-11-p078-sampling-estimand-and-cost-audit.md) is observational device/period measurement, not a matched ownership intervention. P168–P170 add retirement and lifetime evidence, not a PDC total-cost comparison. Seek endpoint purchase/replacement, subscription, metered energy, network, support, recovery and user time per equivalent correct task; separate incremental research budget (zero) from hypothetical deployment economics.
- RQ2/RQ3: the [matched matrix](../research_gaps/2026-12-11-rq2-rq3-matched-comparison-matrix.md) is only a provisional design. Existing workflow/local-first/remote methods remain strong comparators; no algorithm or baseline adoption.

## Human review brief

The existing exit criterion is target 100 verified relevant papers and documented search/inclusion criteria. The index and incremental provenance documentation strongly support the numerical screening target and documentary coverage; the prior targeted reviews are not an exhaustive systematic database census. Recorded evidence depth is not independent relevance or method verification; some papers are adjacent mechanisms or contextual evidence. Recommend human review of closure with these limitations, rather than indefinite count expansion or imposing a new coverage threshold. Next bounded task under the still-open milestone: revisit the deferred METR counterevidence and seek a direct RQ1 equal-quality, network-condition comparison (or record a bounded negative search); distinguish assignment, actual adoption, completion, human waiting and review. No research direction, formal criteria, baseline, license or milestone changed. No holdout access, new execution, independent reproduction or promotion. JPY 0.
