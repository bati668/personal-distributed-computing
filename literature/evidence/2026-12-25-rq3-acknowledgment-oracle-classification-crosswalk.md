# RQ3 — Acknowledgment uncertainty versus trial-outcome uncertainty

Date: 2026-12-25 JST. Milestone ID: 1 (open). Starting revision: `c276f6ae02037dbd9135fdff35395b627bc91210`. Additional spending JPY 0. Targeted crosswalk of existing evidence for the pending fixed-version handoff; not a new protocol, acceptance rule, baseline selection, new gap claim, experiment, or independent evaluation.

## Source reinspection and provenance

Actual web search on 2026-12-25: "RIFL exactly once RPC completion". Reopened three already indexed primary PDFs (known-item follow-up, not a systematic search). Relevant excerpts and page images inspected (PDF page numbers here are one-based). No independent DOI resolver check or new index entry.

- P028 [RIFL](https://web.stanford.edu/~ouster/cgi-bin/papers/rifl.pdf), SOSP 2015, DOI 10.1145/2815400.2815416 printed in PDF. §§3, 9, page images 3 and 14: request identity, durable result coupled to mutation, migration and lease-controlled retirement. The reliable-client condition and loss of higher-layer client state are explicit in §9; a lost reply does not distinguish commit from noncommit. Prior [method record](2026-12-03-retry-and-edgevdi.md) reports 100-byte writes, one client, four RAMCloud servers, triple replication, one million writes; the reported latency result is not a mobile or permanent-client-loss measurement. No new performance extraction today.
- P286 [PACE](https://research.cs.wisc.edu/adsl/Publications/ram-osdi16.pdf), OSDI 2016, DOI unconfirmed. §1 and §4.1 Listing 1, page images 1 and 10: all replicas of a shard crash and later recover; checker uses whether a response was received and the recovered data. Prior [method record](2026-12-25-p286-pace-acknowledgment-recovery-boundary.md) reports three replicas, eight systems, strong persistence configurations; no independent repeated-trial uncertainty established. Not a permanent-access-loss test.
- P287 [Elle](https://www.vldb.org/pvldb/vol14/p268-alvaro.pdf), PVLDB 14(3), 2021, DOI 10.14778/3430915.3430918 printed in PDF. §§2–3, page image 4: externally observed histories may admit several interpretations; traceable values help infer dependencies, but absent observations limit detection. Prior [method record](2026-12-25-p287-elle-indeterminate-history-oracle.md) reports generated transaction histories, 1–5 operations per transaction, 100 objects, 24-core Xeon, 128 GB and 100 s cap. No phone recovery evaluation. The paper's formal reasoning is not a proof executed here.

Read the existing [matched manifest](2026-12-09-rq3-matched-trial-manifest.md), [cutoff observability](2026-12-09-rq3-fault-cutoff-observability.md), [semantic oracle](2026-12-09-rq3-semantic-oracle-deletion-controls.md), [fixed-version handoff](2026-12-10-rq3-minimal-fixed-version-handoff.md), and [Pathfinder review](2026-12-25-p285-pathfinder-oracle-false-negatives.md). The classifications below instantiate their existing distinctions; no additional diagnostic is required.

## Concrete interpretation issue: do not conflate two kinds of unknown

The M2 trigger is the observed F3 visible edit at B (AB -> A), not a receipt or commit at C. The outcome is isolated C text A followed by F4 AZ; no external authoritative effect is in scope. Assume functioning apparatus and equivalent task semantics except where stated. These examples are manually constructed, not observed outcomes or additional fixture cases.

| Observation after attempted M2 | Existing manifest classification | What cannot be inferred |
|---|---|---|
| E1 and E5 established; no E2 receipt; C has A and reaches AZ before reopening | Known success S for the scoped local continuation | Whether any remote effect committed; whether a physical device loss is survivable |
| E1 and E5 established; no E2 receipt; C has AB (stale), or A but F4 fails due to missing declared runtime | Known failure F; retain partial recovery separately | Whether the edit was ever committed elsewhere |
| E1 and E5 established; E2 received; C has AB | Known failure F | Receipt is not proof of C custody |
| E5 not established, or B/R supplies data before isolated read, even if C shows AZ | U / intended condition indeterminate or contaminated; retain raw observation | Isolated continuation |
| E1 trigger not established | U for intended M2 condition; retain attempt, distinguish setup failure | Outcome under the intended fault position |

A missing optional receipt does not turn an otherwise observable wrong answer into missing data. Conversely, receipt presence cannot turn a wrong answer into success. E2 is essential only to the separate optional receipt-conditioned M3 diagnostic when a comparable receipt contract exists. No M3/M4 inclusion in the primary matched strata. M1 tests ABX recovery only, not F4 continuation. Existing S/F/U denominators remain unchanged; external-effect indeterminacy is not automatically trial-level U. The evaluator's observations cannot be fed back as a recovery source.

RIFL is direct counterevidence to novelty based on ambiguity alone; PACE/Elle are complementary verification techniques, not interchangeable comparators for an offline editor. This crosswalk reveals no new mandatory requirement or unresolved design defect in M0–M2. The remaining critical path is human protocol/comparator/licensing approval and actual supported isolated execution; later independent confirmation has separate gates. If ordinary local-first meets the task at comparable cost, no special PDC candidate is justified for this fixture. Do not extend text-only results to exactly-once external actions, power-loss durability or general PC replacement.

No candidate executed, new scientific experiment, formal proof, independent reproduction, threshold change, promotion, or adoption. No new paper, no license or current artifact feasibility audit.