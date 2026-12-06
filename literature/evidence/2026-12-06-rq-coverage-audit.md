# RQ coverage and Milestone 1 readiness audit — 2026-12-06 JST

Milestone ID: 1. Starting revision: `852a442ae51c23b7b81118af440b79b2f7a62472`. This is a bounded coverage audit of the existing index, not a new systematic review or verification of every study. Search date: 2026-12-06. Public web queries:
- "Quantifying the Effects of Working in VR for One Week 2022 study 16 participants productivity IEEE"
- "AR productivity in the wild diary study AR laptops 2025 working real world settings study participants"
- "The Impact of Response Latency and Task Type on Human LLM Interaction and Perception 2026 study"
- "Snowbird Interactive Resource Intensive Applications Made Easy phase separation remote execution 2007"

Inclusion: existing distinct works with identifiable relevance to the registered questions or endpoint feasibility. For the focused recheck, use accessible primary article sections, author manuscripts or the authors' official abstract; do not count alternate versions. The earlier reviews document local query strings and inclusion rules, but they are targeted web searches, not a comprehensive database search with a complete exclusion log.

## Index integrity
128 entries, 128 distinct IDs, 128 distinct titles after lowercase and removal of non-letter/non-number characters, 105 nonempty DOIs (105 unique after lowercase). Evidence-depth labels: 98 full_text_relevant_sections, 30 preprint_full_text_relevant_sections_published_metadata. No new papers or index update. This is a count of recorded evidence labels, not an independent source audit of all 128 papers.

## Selected coverage map (nonexhaustive, overlapping, not a frequency estimate)
| Question | Existing candidate families and IDs | Missing joint evidence in this audit |
|---|---|---|
| RQ1 | Thin clients and phase placement P009/P010/P082/P087; AI productivity P061–P063/P094–P096; human-LLM latency P067; confirmation and shared attention P107–P113 | Equal AI capability, same task and objective correctness, controlled WAN RTT, asynchronous versus interactive workflow, measured human review/correction and endpoint constraints in one protocol |
| RQ2 | VM/process migration P006/P008/P012/P068/P121–P123; task semantics P114–P120; heterogeneous runtimes P070–P076; external effects P025–P030 | End-to-end equivalent task continuation with warm/cold preparation and failure recovery across borrowed hosts; fair optimized comparators |
| RQ3 | Disconnection and local-first P013–P018/P058–P060/P124; mobile offload P004/P011/P021–P024; crash/durability P125–P128 | Application-level local fallback including input coverage, energy, reconciliation, abrupt host loss and authoritative effects |
| Endpoint feasibility (cross-cutting) | P034–P038, P066, P097–P100, P101–P103 | Whether a phone/wearable plus borrowed resources can actually complete selected work without requiring an owned PC |
| Cost/adoption (cross-cutting) | P039–P050/P077–P081 | Comparable total cost and adoption evidence under an explicit ownership boundary and real workload demand |

The map is analyst-selected from index titles and prior records; entries may belong to several questions. It does not rank paper quality or claim coverage saturation.

## Focused primary-source recheck
- P010 Snowbird, DOI 10.1007/978-3-540-76778-7_8, [proceedings PDF](https://opendl.ifip-tc6.org/db/conf/middleware/middleware2007/Lagar-CavillaTLSO07.pdf), abstract and limitations/Fig. 8, PDF pages 1 and 16 visually inspected. Phase-aware VM placement is established; the benefit depends on the duration of compute phases, placement overhead and speedup. Authors report the prototype's mode detection/change about 10 s, typical migration about 60 s plus lazy fetches. These are historical prototype costs, not contemporary device or AI measurements. Existing note: ../papers/p010-snowbird-2007.md.
- P067 Human-LLM latency, DOI 10.1145/3772318.3790716, [publisher-indexed text](https://doi.org/10.1145/3772318.3790716), sections 3–4. Direct DOI follow-up unavailable. GPT-4o interface, 2/9/20 s response-onset delays, creation/advice tasks, 240 retained participants from 309 valid logs (63 excluded for latency fidelity among 69 exclusions). Delayed onset affected perceived thoughtfulness, but no remote-desktop comparison or WAN RTT intervention. Post-randomization exclusions and subjective outcomes limit interpretation. See 2026-12-04-cue-reliability-and-llm-latency.md.
- P035 AR productivity diary, DOI 10.1109/TVCG.2025.3592962, [published metadata/abstract](https://pubmed.ncbi.nlm.nih.gov/40711904/), [author preprint v1](https://arxiv.org/html/2502.14241v1), sections 2 and 3.6. 14 participants, 143 sessions, 103 hours, two weeks, AR laptop with keyboard/trackpad base. 98/143 sessions involved another physical display (68.5%); 28/143 involved a computer (19.6%), 9 distinct participants. Counts overlap across device types, sessions within participants are dependent. No random assignment to PC-free work, no inference that 19.6% required a PC or that the other sessions were feasible without one. Published final detailed text not rechecked. See 2026-12-03-endpoints-and-xr.md.
- P034 VR workweek, DOI 10.1109/TVCG.2022.3203103, [authors' institutional abstract](https://www.microsoft.com/en-us/research/publication/quantifying-the-effects-of-working-in-vr-for-one-week/). Sixteen analyzed participants, five eight-hour days per condition; two early VR withdrawals. Abstract describes worse ratings for most measures. This iteration rechecked the abstract only, not full method or prior noted statistical inconsistency. Not an optical AR or no-owned-PC study.

## Readiness assessment
Numeric screening target exceeded, search/inclusion records exist, but the count is not a certification of 100 verified relevant works under the milestone exit criterion. Source relevance, depth, publication type, search completeness and explicit exclusions need a traceable review. In particular, do not infer a missing field-wide comparator from a limited index. Recommend human review of exit evidence; no status change. No new experimental evidence, baseline adoption, or formal verification. See ../research_gaps/2026-12-06-rq-comparison-readiness.md.
