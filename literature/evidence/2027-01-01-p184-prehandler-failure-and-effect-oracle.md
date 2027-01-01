# P184 — Pre-handler failures versus post-effect recovery

Date: 2027-01-01 JST. Milestone ID: 1 (open). Starting revision: `59e298a9e61d864b8896c5149cc917b95ace7f0c`. Evidence class: targeted published-paper and pinned artifact static method audit, not an executed experiment. Additional spending JPY 0.

## Search and identity

Query: "ExoFlow exactly once DAGs" (2027-01-01). Inclusion: existing peer-reviewed workflow recovery paper with an unresolved empirical question about external-effect correctness under injected faults. [USENIX OSDI 2023 proceedings](https://www.usenix.org/conference/osdi23/presentation/zhuang), [published paper](https://www.usenix.org/system/files/osdi23-zhuang.pdf), pp. 269–286, Sections 3.2, 4.2 and 6.2; printed pp. 279–280 visually checked. DOI unknown (official BibTeX does not list one). Same identity as [P184](../papers/p184-exoflow-2023.md). Read both existing [recovery/storage review](2026-12-11-p184-recovery-dependency-boundary.md) and [artifact storage review](2026-12-20-p184-exoflow-local-storage-artifact.md); this audit instead concerns the point of injection and post-fault correctness observation. No new paper or index change.

## Source-reported experiment

Section 6.2/Fig. 7a compares ExoFlow to Beldi with Lambda execution and Beldi state APIs in AWS us-east-1; ExoFlow controller on a single m5.16xlarge and EFS. Authors report approximately 51% lower median latency at up to 400 requests/s without injected failure, and 0–31% additional p99 response latency with a 10% Lambda failure rate. Above 700 requests/s ExoFlow median is higher than Beldi. The figure includes an ExoFlow failure curve, not a corresponding Beldi fault curve. Fig. 7b is a separate reservation-specific performance breakdown. The paper gives a conditional informal correctness argument; it is not an observed count of correct transaction outcomes in Fig. 7a.

## Fixed artifact inspection

Artifact revision 179e1fb754ee42ddbb73db1b7b89d31d8a263b37 (same pinned revision as prior audit, not proven identical to deployed paper runs). Tree listing not truncated. Relevant source paths:

- [Makefile](https://github.com/suquark/ExoFlow/blob/179e1fb754ee42ddbb73db1b7b89d31d8a263b37/experiments/stateful_serverless/Makefile): hotel_failure build injects FAILURE_RATE=0.1 into wrapper via linker flag.
- [wrapper.go](https://github.com/suquark/ExoFlow/blob/179e1fb754ee42ddbb73db1b7b89d31d8a263b37/experiments/stateful_serverless/hotel/wrapper/wrapper.go): tests rand.Float64 against the configured rate and returns a Failure wrapper with nil Go error before parsing the input, preparing the environment or calling the business handler. This models a reported failed attempt before the handler's effects, not an interrupted write or a lost response after commit.
- [failure benchmark](https://github.com/suquark/ExoFlow/blob/179e1fb754ee42ddbb73db1b7b89d31d8a263b37/experiments/stateful_serverless/benchmark/benchmark-exoflow-failure.sh) and [batch script](https://github.com/suquark/ExoFlow/blob/179e1fb754ee42ddbb73db1b7b89d31d8a263b37/experiments/stateful_serverless/benchmark/batch-exoflow-failure.sh): 100-second warmup at target rate 100, ten offered rates 100–1000 in steps of 100; wrk uses four threads, 420 seconds per rate, 10-second client timeout. One pass visible in the batch script; independent repetitions for the paper unknown. No cloud execution.
- [server.py](https://github.com/suquark/ExoFlow/blob/179e1fb754ee42ddbb73db1b7b89d31d8a263b37/experiments/stateful_serverless/server.py): middleware logs start time and duration after call_next returns; not an external database-state oracle.
- [collect_metrics.py](https://github.com/suquark/ExoFlow/blob/179e1fb754ee42ddbb73db1b7b89d31d8a263b37/experiments/stateful_serverless/collect_metrics.py): removes first rounded 10% of rows per worker file, computes median and p99 on remaining latency rows; exception path substitutes zero for unavailable metrics. This does not establish whether any actual paper values were missing. No raw results or per-request effect ledger inspected.

## Interpretation and limits

A handler that is never invoked and an operation that has committed but whose reply is lost are different failures. Under the latter, a retry must be checked for duplicate effects or inconsistent outcomes, not just a response. The inspected benchmark path reports latency and does not show a request-ID-to-authoritative-outcome oracle or inject the post-effect/pre-confirmation cut. This is a bounded observation about the inspected artifact, not an allegation of an upstream correctness bug or proof that no other test exists. ExoFlow's design already reasons about these cases under application idempotence/rollback assumptions. No evidence that PDC improves on it.

For a later external-effect workload, distinguish pre-handler failure, commit with lost acknowledgment, and loss of the execution host plus inaccessible durable dependencies. Compare external authoritative outcomes per logical operation, including incomplete and ambiguous operations, with an independent observable reference where appropriate. This is a diagnostic suggestion, not a new acceptance threshold, comparator selection, or addition to the fixed document-only H3 fixture. Existing recovery systems may suffice; H2/H3 remain unvalidated.

No code executed, raw data analyzed, licenses cleared, new proof or independent reproduction. No credential material retrieved or published. No paid API or cloud start.
