# RQ3 — Causal stability, disconnected replicas, and churn

Date: 2026-12-08 JST. Milestone ID: 1. Starting revision: 56c77b2505f42c2c51ae8c9d39cfb1654590909e.

Queries: "CRDT causal stability dynamic membership garbage collection dynamic replicas peer reviewed causal stability Baquero"; "CRDT garbage collection dynamic membership offline replicas causal stability paper bounded storage"; exact-title institutional metadata and DOI lookups. Targeted screening, not exhaustive. Both DOI/title identities absent from the 155-work index. These are separate proceedings contributions: the 2019 work includes a join model and add-wins memory experiments; the 2020 work develops stability notifications/causal buffering and a remove-wins evaluation. Treat overlapping results as related, not independent replications. Count each distinct published work once, not its manuscript or portal page. Direct DOI landing retrieval failed; both metadata records and manuscript covers agree.

## 1. P156 — VMIL 2019

[Institutional metadata](https://researchportal.vub.be/en/publications/memory-efficient-crdts-in-dynamic-environments/); [accepted manuscript](https://cris.vub.be/ws/portalfiles/portal/75725375/official_paper_final.pdf). Sections 6–7 reviewed, PDF zero-based page 9 image inspected (Figure 8). Four-node test alternates connectivity every 100 updates over 10,000 additions. Reclamation is delayed offline and resumes on reconnection; the figure shows rising memory even with reclamation, not a constant bound. The authors explicitly leave permanent failures and unanticipated departures for subsequent work. The join model grows membership; it is not a retirement protocol. No proof or PDC experiment executed.

## 2. P157 — MPLR 2020

[Institutional metadata](https://researchportal.vub.be/en/publications/from-causality-to-stability-understanding-and-reducing-meta-data-/); [accepted manuscript](https://cris.vub.be/ws/portalfiles/portal/75725237/mplr20_from_causality_to_stability_jimbauwens.pdf). Sections 2.3, 5–6 relevant text reviewed. Page images 9 and 10 requested but inaccessible; no visual numeric extraction. Section 6 uses deterministic logical log-size observations rather than repeated statistical samples. For the vanilla configuration, first cleanup at 101, 301 and 701 operations for 2, 4 and 8 replicas respectively (100 operations per source turn). Sections 6.4–6.6 compare additional stability notifications and log-size heuristics; extra messages trade network use for shorter logs. Trigger thresholds may be exceeded; logical entry count does not establish persistent byte limits. Section 5 also describes incomplete logs that may eliminate redundant entries despite missing causal predecessors. No permanent retirement, phone power, or real task restoration evaluation established by the inspected sections.

## 3. Screening disposition

Both papers included with accepted-manuscript evidence depth; no independent reproduction, code/license audit, or formal adoption. Other search leads (including a recent DISC fairness paper and a thesis on elastic CRDT deployment) deferred, not counted. Compare prior P017/P018, P129/P132 and recent GUARDTs evidence before choosing a candidate. [Gap](../research_gaps/2026-12-08-rq3-replica-retirement.md).
