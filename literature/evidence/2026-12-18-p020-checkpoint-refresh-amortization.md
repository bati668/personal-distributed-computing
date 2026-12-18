# P020 — Checkpoint refresh amortization under uncertain future handoff

Date: 2026-12-18 JST. Milestone ID: 1 (open). Starting revision: `ac4cffb5762503b360b9955f8a1d27159e224df8`. Additional spending JPY 0. Targeted primary-source follow-up and conditional arithmetic; not a scientific experiment.

## Search and incremental scope
Queries: "virtual machine replay checkpoint interval recovery time log replay checkpoint age ReVirt time travel virtual machine USENIX"; "USENIX Slingshot checkpoint age replay log interval microdrive checkpoint transfer"; "USENIX adaptive checkpoint interval recovery log replay virtual machine fault tolerance checkpoint replay recovery performance". Selected [P020 published proceedings HTML](https://static.usenix.org/events/mobisys05/tech/full_papers/su/su_html/index.html), sections 3.4–3.6, 4.2, 5.1 and 5.5, Figures 9–10 narrative. DOI 10.1145/1067170.1067180 as recorded in [P020](../papers/p020-slingshot-2005.md), not freshly checked at DOI endpoint. No PDF inspection. TTVM (King et al., USENIX ATC 2005, [proceedings HTML](https://static.usenix.org/events/usenix05/tech/general/king/king_html/index.html)) surfaced as a follow-up lead for checkpoint frequency and replay; not fully screened or registered here. Search denominator unknown; no claim of exhaustive systematic search.

Earlier [P020 work-window supplement](2026-12-18-p020-replica-readiness-vs-work-opportunity.md) and [verification audit](2026-12-11-p020-replica-response-vs-verification.md) distinguish readiness, foreground response and verified work. [P191](2026-12-11-p191-replay-tail-and-output-boundary.md) models request catch-up after replay; [P151](2026-12-18-p151-effective-checkpoint-rate-and-preparation.md) models growing bytes during transfer. The incremental question here is whether paying to refresh a carried checkpoint before a future handoff is justified by the probability that its reduction in replay debt will actually be used.

## Source observations
P020 uses a mobile snapshot plus application events to initialize a nearby VM, and acknowledges that aging snapshots eventually lose their advantage. Missing chunks can require the primary server. Historical Word/VNC workload, Windows XP/VMware, 128 MB guest RAM, iPAQ with optional 4 GB microdrive, emulated 1.5 Mb/s hotspot backhaul, three trials per condition. Thirty workload iterations preceded first stateful-replica creation; discovery excluded. Section 5.5 narrates warm-cache phase durations:

| Phase | Fresh home checkpoint | Carried older checkpoint |
|---|---:|---:|
| New checkpoint at handoff | 4 s | Not required at handoff (earlier preparation omitted) |
| Shipping | 1362 s | 199 s |
| Replay | 302 s | 198 s |
| Sum of described phases | 1668 s | 397 s |

These are printed phase durations, not reconstructed per-trial observations. The carried log includes the 30 earlier workload iterations but a shorter shipping period creates less new foreground work. Replay duration therefore mixes initial log age, new arrivals, prerequisites and replay capacity; 198/30 is not a measured cost per workload iteration. Workload iterations are not logged event counts. No controlled sweep of snapshot age, refresh cost, joint timing distribution, raw traces, current artifact/license or arbitrary offline/host-loss support verified.

## Conditional refresh decision
Consider a serial two-phase idealization: shipping/setup takes s seconds; Q homogeneous event-equivalents are pending at handoff; new work arrives at constant lambda event-equivalents/s during both phases. During replay, capacity is constant mu event-equivalents/s; no replay during shipping. For mu>lambda, catch-up requires (Q+lambda*s)/(mu-lambda) seconds. Total readiness in this stylization is T=(mu*s+Q)/(mu-lambda). For mu<=lambda and positive backlog it cannot catch up while new work continues. This is fluid accounting, not a P020 fit; actual VNC has closed-loop arrivals, variable event costs and quiescing.

Suppose one optional refresh now costs h seconds of non-overlapped time, reducing Q by d at a possible future handoff, with probability p that a single handoff uses the refreshed state before it is superseded. Keep s, lambda and mu fixed, and compare expected sum of non-overlapped refresh cost and readiness time (equal weight, risk-neutral; not an approved metric). Benefit conditional on use is d/(mu-lambda); unconditional net benefit is p*d/(mu-lambda)-h. Refresh is preferable on this narrow objective only if p*d/(mu-lambda)>h. If shipping also changes from s_old to s_new, conditional benefit becomes (mu*(s_old-s_new)+d)/(mu-lambda); a larger refreshed payload can consume the saving.

Illustration (not fitted): s=20 s, lambda=2, mu=5, Q=60, d=60 and h=8 s. Old and refreshed readiness times are 53.33 and 33.33 s, respectively; conditional saving 20 s. Break-even p=0.4. At p=0.2, net benefit=-4 s; at p=0.8, +8 s. If refreshed shipping is 35 s instead of 20 s, conditional benefit is -5 s even before the refresh cost. None is an estimated threshold for PDC or Slingshot. A hard recovery deadline, overlapping refresh, multiple future uses, dependency misses, resource contention, failure during refresh, or different durability/semantics can alter the decision.

## Comparison implications
For RQ2/RQ3 use matched initial snapshot age, missing base and runtime dependencies, event-work backlog (not just count or wall-clock age), foreground arrivals, replay capacity, refresh cost and utilization probability. Include refreshes that are never used, rather than amortizing them only over successful handoffs. Also measure correct continuation, work custody and external-effect status separately. Existing snapshot-plus-replay, adaptive checkpoint scheduling and local-first systems are competing explanations; novelty not established. No new comparator or evaluation criterion adopted, no new experiment, proof, independent reproduction or promotion.
