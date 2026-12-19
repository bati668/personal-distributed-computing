# P236 — Keep-alive miss cost versus durable task custody

Date: 2026-12-19 JST. Milestone ID: 1 (open). Starting revision: `c003d663166814d4d9f4ffbeb70f067e2575b189`. Additional spending: JPY 0.

## Search and selection

Queries: "FaasCache Keeping Serverless Computing Alive with Greedy-Dual Caching EuroSys 2021 paper keep alive memory cost cold start evaluation PDF"; "Serverless in the Wild Shahrad keep alive policy memory waste cold starts Azure Functions ATC 2020 PDF"; "FaasCache Fuerst Sharma 3446757 ASPLOS 2021 publication ACM DBLP". The first query's venue guess was corrected to ASPLOS. Select direct prior art on warm-resource retention and heterogeneous miss costs, with accessible methods. Checked all 235 index identities/titles/DOIs/source URLs: no FaasCache or DOI match; P043 is a different paper by the same authors. The Shahrad paper is a lead only, not counted here. Artifact DOI/version is not a separate paper. Purposive follow-up, not an exhaustive review.

## Entry 1 — P236

[PDF](https://homes.luddy.indiana.edu/prateeks/papers/faascache-asplos21.pdf) and [DBLP metadata](https://dblp.org/rec/conf/asplos/FuerstS21.html): ASPLOS 2021, pp. 386–400, DOI 10.1145/3445814.3446757. DOI resolver failed; no publisher-byte equivalence asserted. Inspected sections 4.1, 6, 7.1–7.3 and rendered PDF pages at zero-based indices 4, 7–10 (five images). [Zenodo artifact listing](https://zenodo.org/records/4321766) exists; archive not downloaded, license/build not verified.

Eq. 1 prioritizes containers using logical recency plus frequency times initialization cost divided by size. The simulator uses Azure traces (day one, functions invoked at least twice, minute buckets spread uniformly for multiple arrivals, application memory divided among functions). Table 2 reports representative/rare/random samples of 400/1000/200 functions and 1,348,162/202,121/4,291,250 invocations. Cold overhead is inferred from maximum minus average runtime, excluding environment creation. Independent sample count and uncertainty for the cited effect not established.

Section 7.1 / Figure 5a: over 3x lower estimated cold overhead versus fixed TTL for representative workloads across 15–80 GB. Rare/random traces favor simpler recency policies in some conditions. Section 7.2 separately evaluates modified OpenWhisk on FunctionBench; host 250 GB RAM, 48-core Xeon, Ubuntu 16.04.5; Figure 8 uses a 48 GB setting and four functions. These measurements are not the trace simulation. No pooled PDC effect or reproduction.

## Interpretation and bounded counterexample

For a fixed set of N completed requests, define a miss-cost accounting quantity A = sum_i (miss_i * incremental_wait_i) / N. Hit ratio alone cannot identify A if miss costs differ. Illustrative—not measured—two policies each have 90 hits out of 100 requests. If ten misses cost 10 seconds apiece, A=1 s/request; if ten cost 0.1 s each, A=0.01 s/request. Same hit ratio, 100-fold difference in this component. This does not imply that these outcomes are feasible for every workload or that overheads add on concurrent critical paths. Report failed/dropped requests separately; a completed-only latency average can conceal lost work.

For PDC, distinguish (1) reconstructible runtime and dependency cache from (2) the last durable copy of acknowledged mutable task state. The former may be evicted subject to startup latency/capacity tradeoffs; the latter cannot be evicted without a surviving authoritative copy or an equivalent recoverability guarantee under the specified failure model. Warm status alone is neither a custody proof nor an external-effect guarantee. A cost-aware cache policy is strong prior art for ordinary runtime reuse, not evidence of safe task migration. An optimized existing cache plus durable checkpoint may suffice. Compare on matched resource budgets, initial warmth, eligible workloads, preparation, task completion and failure semantics; disclose retained memory-time separately from bytes transferred. See [P235 preparation boundary](2026-12-19-p235-provisioning-preparation-boundary.md) and [P211 dependency closure](2026-12-15-p211-early-start-vs-offline-dependency-closure.md).

No new protocol, numerical threshold, comparator adoption, hypothesis transition, major claim, experiment, proof or independent reproduction. Raw trace and implementation not inspected or executed.
