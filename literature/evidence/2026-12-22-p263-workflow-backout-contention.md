# P263 — Workflow backout, contention and recovery boundaries

Date: 2026-12-22 JST. Milestone ID: 1 (open). Starting revision: 1da0ca9ddef569fd73cb6f78a949b4092beb9ec6. Additional spending JPY 0.

## Search and selection
Queries: "distributed durable execution workflow external side effects replay non deterministic exactly once recovery OSDI SOSP reliable state machines paper"; "durable execution workflow recovery external side effects idempotence OSDI 2025 2026 systems paper checkpoint"; "Consistency and Correctness in Data-Oriented Workflow Systems Stonebraker CIDR 2026 pdf"; "CIDR 2026 call for papers review process peer reviewed CIDR 2026 conference". Target a new empirical comparison of recovery mechanisms and their correctness limitations. P089 already indexed, not recounted. P263 title and author identity absent from the pinned 262-work index; no valid DOI found (PDF placeholder; DBLP no DOI). Official proceedings, [review policy](https://www.cidrdb.org/cidr2026/cfp.html), accepted-paper listing and [PDF](https://www.vldb.org/cidrdb/papers/2026/p9-stonebraker.pdf) identify a distinct conference paper. This targeted known-item follow-up is not a systematic retrieval census. The bibliography uses the conference year 2026, not the PDF's 2025 copyright/reference-format year.

## 1. P263 — Method and evidence
Primary PDF sections 2, 4–8, 9 inspected, with page images at zero-based indices 3, 5, 6 (external services and Tables 1–3). Python DBOS extension on PostgreSQL 14. Synthetic purchase benchmark: 1,000 products, 10,000 customers; uniform or skewed access, varying concurrency; transaction isolation SERIALIZABLE, either across the workflow or within each saga step. Payment delay is simulated (1 second), not a measurement of a real external provider. Selected reported goodput / P90 latency / abort rate:

| Condition | Saga | Physical backout |
|---|---|---|
| Uniform, 1 worker | 24.0 orders/s; 51 ms; 0% | 43.7 orders/s; 30 ms; 0% |
| Uniform, 50 workers | 319.0; 110 ms; 0% | 397.9; 196 ms; 48.8% |
| Skew 0.9, 50 workers | 67.1; 245 ms; 0% | 24.8; 1724 ms; 45.7% |
| Skew 0.9, 20 workers, injected delay | 15.9; 1100 ms; 0% | 2.0; 24554 ms; 42.5% |

Arithmetic on published aggregates: one-worker backout goodput / saga = 1.82; delayed-condition saga / backout = 7.95; delayed-condition backout / saga P90 = 22.32. No pooled effect, significance claim or confidence interval. Hardware, repetitions, run duration, raw observations and experimental revision not established in this inspection. Section 8.1 says four scenarios but lists three categories; no invented fourth scenario. The throughput and abort columns are author-reported, not recomputed from observations.

The important boundary is that workflow-wide correctness remains a design objective rather than an implemented general guarantee (sections 7 and 9). Replay-based correction described in section 7.4 does not cover external service calls. Section 6.1 requires cooperation for retry safety, with manual resolution where outcome cannot be determined. Saga intermediate states may be visible to other workflows.

## Increment relative to existing records
[P175 compensation review](2026-12-09-multi-service-compensation-boundaries.md), [observation contracts](2026-12-19-rq2-rq3-compensation-observation-contract.md) and [DBOS checkpoint fencing](2026-12-20-rq2-dbos-checkpoint-fencing-boundary.md) already identify semantic recovery and external effects. Increment here is the empirical reversal of recovery-method ranking under different workload contention/delay, plus explicit nonimplementation of the broader correctness promise in the paper prototype. H2 comparisons should not equate a portable task log with preservation of a stronger transaction/observation contract, nor compare a heavily contended arm to an uncontended arm. A plausible conventional solution may suffice; no new novelty or disconfirmation claim. This is a future optional diagnostic, not an added requirement for the H3 fixed-version text fixture.

Artifact: the paper links https://github.com/DBOS-project/dbos-transact-py ; public repository page and MIT label visible on 2026-12-22. The current repository is not established as the exact experimental prototype. Prior December 20 source/license inspection covers a different pinned snapshot; no dependency closure, build or run today. No license or baseline adoption. No PDC experiment, proof, or independent reproduction.
