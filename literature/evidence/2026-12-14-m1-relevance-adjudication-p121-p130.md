# M1 supplemental relevance adjudication P121–P130 — cache economics and replica topology

Date: 2026-12-14 JST. Milestone ID: 1 (open). Starting revision: 891b2ff1b2bc8ed76f16c138c57a58978530a03c. Additional spending: JPY 0.

Continuation of P111–P120, using ten indexed cards and five historical method audits. Fresh primary HTML checks for P121 and P129. Queries: site:usenix.org "Integrating Portable and Distributed Storage" lookaside overhead stale cache; site:usenix.org Cimbiosys partial replication retirement consistency filters. Targeted follow-up, not a new systematic discovery census. Existing works only; DOI not established for nine (no DOI listed in proceedings metadata per index), P123 DOI 10.1145/1067170.1067179 secondary corroboration only. All ten provisionally relevant to the program, not direct H1–H3 evidence or uniform independent relevance verification.

| ID | Relevance / competing explanation | Evidence limitation |
|---|---|---|
| P121 | RQ2/RQ3: local content assists authoritative remote storage; cache miss overhead can reverse gains | Fresh FAST 2004 HTML section 6.1, Fig. 5; three trials/cell; historical kernel build |
| P122 | RQ2: deduplication/compression with cached VM state already reduces transferred volume | Historical ATC 2006 review; 23 volunteers, 36 parcels, 817 clustered checkins; counterfactual policies not randomized |
| P123 | RQ2/RQ3: borrowed host plus bootable carried storage, even without network | Historical MobiSys 2005 review; >=10 repeats per Table 2 configuration; orderly suspension, trusted hardware |
| P124 | RQ2/RQ3: portable update logs bridge disconnected hosts | Historical FAST 2002 review; two laptops, different storage stacks; crash/device-loss recovery unimplemented |
| P125 | RQ2/RQ3: application-specific storage crash oracles | Historical OSDI 2014 review; six filesystems, eleven selected applications; incomplete workload coverage |
| P126 | RQ2/RQ3: bounded black-box crash tests | Historical OSDI 2018 review; 24/26 selected historical bugs; bounded sequences not population incidence |
| P127 | RQ2/RQ3: mobile write throughput trades against physical persistence | Historical ATC 2015 review; five users, ten apps, old Android phone; unequal durability semantics |
| P128 | RQ2/RQ3: failed fsync may leave ambiguous observable state | Historical ATC 2020 review; five database applications; modeled fault behavior, not device failure rates |
| P129 | RQ3: selective replication and compact synchronization metadata already exist | Fresh NSDI 2009 HTML sections 3 and 6; eventual connectivity and intact storage, no multi-item coherence |
| P130 | RQ3: semantic file placement without mandatory full master | Historical FAST 2009 review; 30-person interface study, not abrupt host-loss recovery |

Historical records: [P121–122](2026-12-06-isr-lookaside-cas.md), [P123–124](2026-12-06-soulpad-personalraid.md), [P125–126](2026-12-06-crash-consistency-methods.md), [P127–128](2026-12-06-mobile-durability-and-fsync-failure.md), [P129–130](2026-12-07-rq3-selective-replication.md).

## P121: illustrative cache decision sensitivity (not an experiment)

[Original proceedings HTML](https://www.usenix.org/legacy/event/fast04/tech/full_papers/tolia/tolia_html/index.html), section 6.1.3, Fig. 5. Mean elapsed seconds to compile Linux 2.4.18, three trials per cell; device unmounted between runs. No device / current contents / oldest 2.4.0 contents: at 100 Mb/s 287.7 / 292.7 / 358.1; at 10 Mb/s 388.4 / 282.9 / 421.1; at 1 Mb/s 1148.3 / 424.8 / 1094.3. Authors note bandwidth-based bypass was not implemented. Illustrative two-state mixture at 10 Mb/s, assuming per-job fresh-cache probability p and no additional decision/preparation cost: expected cache time = 421.1 - 138.2 p seconds; break-even p = (421.1-388.4)/138.2 = 0.2366 (23.66%). At 100 Mb/s both endpoint means are slower than no device; at 1 Mb/s both are faster. This arithmetic is conditional on historical sample means, not a measured cache-state probability, fitted model, confidence bound, new evaluation threshold, or performance prediction for PDC. Intermediate cache states, preparation cost, correlated trials, decision error and uncertainty are omitted. Raw data and executable artifacts not checked. Adaptive caching is established prior art; no novelty claim.

## P129: distinction between partial replica and absence of a full replica

[Original proceedings HTML](https://www.usenix.org/legacy/event/nsdi09/tech/full_papers/ramasubramanian/ramasubramanian_html/index.html), sections 3.1–3.3 and 6 (tree topology). The convergence argument requires an embedded hierarchy whose root holds the full collection, with periodic bidirectional parent/child sync. Additional peer links are permitted. The model assumes eventual return with persistent storage intact; graceful retirement first synchronizes. No causal or multi-item consistency is provided; a subset of an atomic multi-item update can arrive at a filtered device. The authors report TLA+ and Mace model checking of their own specified goals; this is not a PDC proof or implementation refinement result. A smartphone partial replica therefore does not imply the system can dispense with every full collection copy, or preserve all task dependencies. The historical P130 record offers a competing design without a mandatory full master, but neither study measures PDC task recovery or authority. Do not confuse absence of a personally owned PC with absence of infrastructure storing a complete collection. No new comparator adopted.

No source depth upgrades, index edits, major findings, scientific experiment, independent reproduction or hypothesis promotion.