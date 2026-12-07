# RQ2/RQ3 — RIFL retention and client continuity

2026-12-08 JST; Milestone ID: 1. Starting revision: e6a3d2f91b19900f76c9bdfea725762f4ec0404c. Targeted revisit, not a new paper. Query: RIFL implementing linearizability large scale low latency client lease expiration completion record stale RPC client crash section 9. Include primary text only for mechanism and experimental claims; deduplicate against P028 by DOI. [Existing P028](../papers/p028-rifl-2015.md), [earlier extraction](2026-12-03-retry-and-edgevdi.md).

Source: Lee et al., SOSP 2015, [published PDF](https://web.stanford.edu/~ouster/cgi-bin/papers/rifl.pdf), DOI [10.1145/2815400.2815416](https://doi.org/10.1145/2815400.2815416). Inspected sections 3, 4.1–4.4, 6.6, 7.1–7.2 and 9; visually checked zero-based PDF pages 3, 4, 5, 9, 10, 13 and 14.

- A retry retains its original client/sequence identity; the authority couples the effect and durable result record atomically. Result records follow the affected object during server migration.
- Acknowledged prefixes permit reclamation. A blocked oldest request may pin later records; the described implementation limits unreclaimable requests to 512 per client. An expired lease prevents unsafe retries, not necessarily ambiguity resolution. Section 7.2 reports a 30-minute term and renewal after 15 minutes; these are implementation parameters, not universal limits.
- Section 9 explicitly discusses lost client state, layered RPCs and human-recognizable external outcomes. Server migration does not demonstrate migration of a live logical client between personal devices.
- Figure 7: one client, four servers, one million sequential 100-byte writes, InfiniBand, triple replication, log cleaner disabled. Median 14.0 vs 13.5 microseconds. No mobile energy or WAN-departure measurement.

The [official RAMCloud repository](https://github.com/PlatformLab/RAMCloud) identifies itself as no longer maintained. Exact paper-era revision, license/dependency audit and build feasibility not established in this iteration. No code executed or comparator adopted. See [provisional comparison](../research_gaps/2026-12-08-rq3-rifl-client-custody.md). No new indexed work, no independent reproduction, zero additional spending.
