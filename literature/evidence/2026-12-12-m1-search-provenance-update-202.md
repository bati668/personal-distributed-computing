# Milestone 1 — Incremental search provenance and core comparator boundary audit

Date: 2026-12-12 JST. Milestone ID: 1 (open). Starting revision: `bb7a136556dfa1909ccb86ad1d56e11d5bdc74ce`. Additional spending JPY 0. Documentary review, not a fresh systematic search, primary-source reinspection, experiment, or independent certification.

## Incremental corpus provenance

Followed the [180-work update](2026-12-10-m1-180-work-decision-update.md) and [prior search audit](2026-12-06-search-provenance-audit.md). At the pinned revision, the complete index contains 202 screened distinct-work records, 162 unique populated DOI strings, 40 without DOI, zero NFKC/case/punctuation-normalized title duplicates, and zero independent reproduction flags. Depth labels: 157 published relevant-section, 45 manuscript relevant-section with publication metadata. Directory listings confirm all 202 indexed note paths and all 109 distinct current evidence paths exist. This is path presence, not per-file integrity verification.

The 180-row prefix has 87 distinct current evidence paths, and the 22 subsequent rows each introduce a distinct evidence path. Retrieved all 22 and reviewed their introductory search/selection/identity passages (not a new full-method audit). All 22 contain recorded search expressions and a selection rationale; not every record states every element as an explicit uniform eligibility rule. Earlier records are covered by the historical 87-file documentary audit, not reread in full here. Together these audits cover the 109 current evidence paths at the level of documented search/selection provenance. No total retrieval denominator, complete exclusion ledger, exhaustive database coverage, or independent relevance adjudication has been established.

| IDs | Documentary selection trace | Boundary for interpreting results |
|---|---|---|
| P181–P185 | Session guarantees, browser-local custody, Mosh, ExoFlow, Segank; targeted identity/citation follow-up | Session guarantees and roaming require surviving state; workflow recovery requires persistent dependency storage; local snapshot availability is conditional |
| P186–P190 | Mobility prediction, placement, proactive migration and replay; primary methods and alternative-version checks | Prediction accuracy, migration completion conditional on success, and end-to-end task recovery are different outcomes |
| P191–P193 | FTMB, Unum, SCMP; durable effects and reclamation | Recovery logs must survive; deduplication within a retention or clock model does not establish arbitrary external-effect finality |
| P194–P198 | Fatigue, delay perception, fillers, short bursts and wearable delegation; title/DOI and study selection | Perceived time, brief tasks, preliminary experiments, paid human assistance and completed quality-checked AI work are not interchangeable |
| P199–P202 | Context-aware handoff, Duet, cross-device survey and MFA; primary-method access or deferral | Interface transfer is not execution recovery; survey references are not additional PDC registrations; symbolic security does not measure practical workflow benefit |

Explicitly retain the following recorded decisions: P187 indexes the 2015 conference version, not a second record for the 2017 extension; journal full-method access was unavailable. P190 defers Vasilakos 2020 as an unindexed lead, then selects Kim 2022. P197 does not count the short HCOMP poster separately. P199–P201 defer XDBrowser for insufficient primary-method access; the 510 works in P201's survey are not PDC index rows. P194 is a preliminary poster-associated published study: the cited peer-review policy concerns proposals, not an independently verified full-paper review process. These limits should remain visible rather than retrospectively treating all records as identical evidence quality. P201 and P202 published-format copies have no confirmed publisher-byte equivalence. No index edit or additional count proposed.

## Core comparator boundary audit (record-based)

Reviewed previously extracted methods in [Amoeba/Sprite](2026-12-04-amoeba-sprite-method-review.md), [cloudlets and edge VM migration](2026-12-04-cloudlet-and-edge-migration-review.md), [ISR method audit](2026-12-06-anticipatory-and-isr-method-audit.md), [state continuity cards](2026-12-05-card-audit-state-continuity.md), and [disconnected work](2026-12-03-offline-state-and-phone-resources.md). This revisits established core evidence specifically to separate comparison obligations rather than repeating identity screening.

| Comparator family / indexed works | What the historical method tests | What must not be inferred |
|---|---|---|
| Sprite P006, ISR P008 | Process eviction/migration; VM suspend and resume with surviving home or shared storage | Recovery after loss of the sole state holder; source-independent execution |
| Cloudlet P003, Kimberley P019, edge VM P012 | Prepositioned base + overlays, or migration over working paths | Fair overhead comparison against a deliberately cold full VM, or survival of abrupt source loss |
| Coda P013/P014, Bayou P015, local-first P016 | Cached file operation, tentative/committed replication, qualitative local-first prototypes | Missing inputs become available, pending state on a lost host survives, or external effects are committed |
| Slingshot P020 | Nearby service replicas backed by a home server; scripted workload evaluation | Dedicated-PC nonownership if an equivalent owned server remains required |

A strong comparator need not win every scenario: test against the existing method in its supported failure model, and explicitly record unsupported conditions rather than treating them as measured failures. H2 needs cold/warm preparation and source-dependency accounting; H3 needs a matched local-first comparator rather than just a remote-only negative control. The current minimal fixed-version M0–M2 document fixture remains unchanged and pending approval. These are protocol interpretation notes, not new criteria or adopted baselines.

## Disposition

The quantitative screening target is surpassed, and traceable documentary coverage is stronger; the number of uniformly verified relevant works under the milestone exit criterion remains unknown. Recommend human closure review of the existing evidence, not claiming completion or adding another numerical requirement. No new papers, experiments, proofs, validated hypotheses, or independent reproductions. No new external search (this was an audit of existing recorded queries); no code, protected paths, or holdout access. No major claim.