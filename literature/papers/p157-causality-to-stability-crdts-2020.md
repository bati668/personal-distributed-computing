# P157 — From Causality to Stability: Understanding and Reducing Meta-Data in CRDTs

- Authors: Jim Bauwens, Elisa Gonzalez Boix.
- Venue: ACM MPLR 2020, pp. 1–12.
- DOI: [10.1145/3426182.3426183](https://doi.org/10.1145/3426182.3426183).
- Access: accepted author manuscript and institutional publication metadata; publisher DOI landing unavailable. Relevant sections reviewed 2026-12-08.
- Method: Eager stability notifications and partial-log handling of causally buffered messages in pure operation-based CRDTs.
- Author experiment: Section 6: Flec actors on one notebook (i7-8559U, 16 GiB, macOS 10.15.5, Node.js 13.12.0, TypeScript 3.9.5); deterministic remove-wins set workload; 2/4/8 replicas; four-replica comparisons with notifications every 10 or 50 operations.
- Reported result: More frequent notifications reduce log size at the expense of extra messages; log-size-triggered messages are a heuristic, not a hard cap.
- Limits: Logical log entries and message counts are proxies, not phone storage bytes, WAN energy, or permanent-host-departure recovery. No independent PDC reproduction.
- Relevance: RQ3/H3; prior art for log reclamation and intermittent connectivity.
- Reproduction: not performed; artifact license and executability not verified.

Sources: [metadata](https://researchportal.vub.be/en/publications/from-causality-to-stability-understanding-and-reducing-meta-data-/), [manuscript](https://cris.vub.be/ws/portalfiles/portal/75725237/mplr20_from_causality_to_stability_jimbauwens.pdf), [evidence](../evidence/2026-12-08-rq3-causal-stability-churn.md).
