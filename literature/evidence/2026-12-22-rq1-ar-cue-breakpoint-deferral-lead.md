# M1 — RQ1: AR resumption cues and the distance to a task boundary

Date: 2026-12-22 JST. Milestone ID: 1 (open). Starting revision: `adaeed1c96160ce1a3aecfc12c5b36052eaceee6`. Additional spending JPY 0. Targeted abstract-level follow-up and analytical interpretation only; not a reproduced result.

## Search and disposition

Queries run: "AR Cue Reliability for Interrupted Task Resumption Affects Users Resumption Strategies and Performance CHI 2025 experiment reliability"; "ACM CHI augmented reality interruption task resumption cue reliability user study false cues task completion 2025 2026"; '"AR Cue Reliability" Bahnsen OSF data full text pdf'; '"AR-Cues Change Users" Bahnsen Grundgeiger pdf 2026 OSF'; '"3790673" "breakpoint" site:dl.acm.org'; '"AR-Cues Change Users" experiment results breakpoint participants site:dl.acm.org'; '"AR-Cues Change Users" site:programs.sigchi.org'; '"AR-Cues Change Users" Bahnsen Grundgeiger full text open access preprint data osf 2026'; '"AR-Cues Change Users’ Strategy" experiment task resumption results'. Purposive citation-following, not exhaustive; retrieval/exclusion denominator unknown. The complete pinned index contains 255 records, 205 populated DOI fields, 199 relevant published-section and 56 manuscript-plus-publication-metadata labels, and 255 distinct IDs. The 2026 work below is not indexed by title or DOI. Keep it as an uncounted lead pending method verification, not a new counted paper. Existing P066 is not counted again.

## Uncounted lead — AR-Cues Change Users’ Strategy for Dealing with Deferrable Interruptions

Kilian L. Bahnsen and Tobias Grundgeiger, CHI 2026 (conference 13–18 April 2026), article 552, 17 pages, DOI 10.1145/3772318.3790673. Sources accessed:
- Author institution conference report: https://www.hw.uni-wuerzburg.de/aktuelles/news/single/news/hola-que-tal-psyergo-auf-der-chi-2026-in-barcelona-1/
- Author institution bibliography and abstract: https://www.mcm.uni-wuerzburg.de/psyergo/team/pd-dr-habil-tobias-grundgeiger/publikationen/
- DBLP publication identity: https://dblp.dagstuhl.de/rec/conf/chi/BahnsenG26.html
- ACM PDF attempted but inaccessible: https://dl.acm.org/doi/pdf/10.1145/3772318.3790673

Depth: institution-provided abstract and publication identity only. No primary full text/PDF obtained; no PDF page image examined. DBLP identifies closed access. Do not use third-party summaries for numerical results. Abstract reports a mixed factorial study with 50 participants in a physical sorting task, deferrable interruptions at different distances to a coarse task breakpoint, and a cue/no-cue condition indicating the next correct action after interruption. Cue users were more likely to accept interruption at fine boundaries, except when a coarse boundary was one step away, and reported lower stress. The effect did not eliminate the preference for coarse boundaries. Exact group sizes, randomization, exclusion rules, measured effects, variance, test statistics, device configuration, data/code access and licensing are not verified. This study does not test WAN latency, AI output quality, mobile state migration or PC replacement. Do not infer causal effect sizes or equivalence from this abstract.

## Relation to existing records (not new literature)

- [P255](2026-12-22-p255-codellaborator-interruption-and-denominator.md) distinguishes endogenous idle-trigger events from other AI intervention triggers and reports no significant overall task-time difference.
- [P066](2026-12-04-cue-reliability-and-llm-latency.md) previously recorded cue omission versus correct-cue availability, and a missing-cue error concern in detailed results. Rechecked the official conference abstract https://programs.sigchi.org/chi/2025/my-schedule/content/188761; direct ACM article open failed in this run. Do not replace earlier detailed extraction with the more favorable abstract or infer equivalence. Incorrect cues were not tested in the earlier record.
- [P110](2026-12-06-bounded-deferral.md) already covers waiting for an available attention interval, including an upper deferral bound; the [existing transport fixture](../research_gaps/2026-12-06-bounded-deferral-transport-fixture.md) separates deferral from transport loss.
- [P197 gap](../research_gaps/2026-12-12-rq1-granularity-and-avoidable-interruption.md) already distinguishes new from unavoidable interruption; [P066 gap](../research_gaps/2026-12-04-cue-reliability-and-llm-latency-gaps.md) already separates missing and stale cues.

The narrower unresolved question is an interaction, not the novelty of deferral or AR cues: whether a version-valid resumption cue changes the benefit of waiting for a nearby natural boundary under the same workload, output quality and failure conditions. The 2026 abstract provides prior art for the human-side interaction even without distributed failures. It does not establish that the interaction transfers to network-dependent AI work. Preserve cue availability/validity separately from notification receipt; missing and wrong cues must not be pooled.

## Analytical interpretation (not a protocol or experiment)

For an illustrative sequential decision, let d be the cost of delaying attention to the next natural boundary in common cost units, F be the expected resumption/verification/error cost of switching now, and C that cost after the boundary. With all other costs equal, switch now only if F-C <= d. F and C must be conditional on the actual cue regime, task and failure conditions, not inferred from UI inactivity; uncertainty, overlap of work and deadline/quality constraints can invalidate the simple scalar model. For example, a correct cue may lower F while a lost or stale cue increases it, changing the preference even with unchanged network RTT. This is a symbolic decision condition, not an estimated effect, numerical acceptance threshold, or candidate selection. Do not interpret proximity in steps as elapsed seconds. No actual task traces, coefficients or data were collected.

No index update, hypothesis revision, H3 prerequisite, protected file change or promotion. A later matched H1 comparison may be challenged if established boundary-aware deferral with reliable context presentation accounts for the advantage. No scientific experiment, independent reproduction, machine-checked proof, or new novelty claim.
