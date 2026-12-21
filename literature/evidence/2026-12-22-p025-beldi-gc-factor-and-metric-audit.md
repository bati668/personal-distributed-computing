# P025 — Beldi GC experimental factor and metric audit

Date: 2026-12-22 JST. Milestone ID: 1 (open). Starting revision: `ee1a2a95061017e7b326f39df75b12ebb0f7a6c2`. Additional spending: JPY 0. Documentary artifact audit only.

## Selection and provenance

After the Jointλ data audit, choose a distinct, bounded M1 evidence-quality question: can the published Beldi GC experiment be reproduced from its available configuration, and what does its latency statistic measure? Earlier [custody](2026-12-08-rq2-rq3-beldi-olive-custody.md) and [artifact deployment](2026-12-20-p025-beldi-artifact-cloud-boundary.md) reviews covered the safety assumption and cloud feasibility, not the correspondence of Figure 16's experimental factor and the plotting pipeline. No additional paper, formal baseline or H3 prerequisite.

Public web queries, 2026-12-22: "Beldi fault tolerant transactional stateful serverless workflows garbage collection exactly once invocation retry log retention OSDI 2020"; "Beldi serverless exactly once garbage collection late retry external effects paper OSDI"; "AWS Lambda CloudWatch Duration metric does not include cold start time function processing duration official AWS Lambda metrics". Select original proceedings, matching publication-format PDF and author artifact, and official metric documentation. Not an exhaustive search. [P025](../papers/p025-beldi-2020.md), OSDI 2020 pp. 1187–1204, [official bibliographic record](https://www.usenix.org/conference/osdi20/presentation/zhang-haoran) (no DOI in proceedings BibTeX). [Author-hosted matching paper copy](https://snowchord.com/papers/beldi-osdi20.pdf), Sections 5, 7.3, 7.5, Figure 16; PDF pages 13–14 (one-based) visually inspected. Same work, no new index entry.

## Source report versus available artifact

Figure 16 shows median latency over time for one write per function invocation, contrasting no GC, GC labeled 1/10/30 minutes, and cross-table transactions. Section 7.5 describes varying T, the lifetime bound used to determine safe reclamation, and explicitly distinguishes it from the one-minute GC scheduling interval. The text mentions a constant-load 30-minute run with writes to a single key, whereas the figure has a 0–60 minute axis. The authors also qualify the latency observation by noting that longer logs increase storage and I/O. No precise graph digitization, effect estimate or confidence interval extracted.

Inspected fixed public artifact [eniac/Beldi @ 91280e1cfcadb5343c8d9320e0942414c06ce706](https://github.com/eniac/Beldi/tree/91280e1cfcadb5343c8d9320e0942414c06ce706), same revision as earlier audit; NOT established as the experimental revision. Relevant source paths are relative to that immutable tree:

| Artifact | Static observation |
|---|---|
| pkg/beldilib/common.go and pkg/beldilib/gc.go | T is initialized as int64(60); GC compares timestamps against current Unix time minus T. |
| gctest1min.yml, gctest10min.yml | Both configure Lambda timeout 60 s; scheduled GC interval is respectively 1 or 10 min. |
| internal/gctest/core/gc/gc.go | Both invoke the same GC entry point. |
| Makefile, scripts/gctest/run.sh | Both configurations use the same gctest build with no T override found in the inspected build path. Full script uses 1860 s load, nominal 10 req/s, four threads, ten connections, ten-second HTTP timeout; fast mode 300 s. |
| internal/gctest/core/main.go | Writes to key K; chooses cross-table TWrite only when DLOGSIZE equals string 101. |
| Makefile and scripts/gctest/run.sh | gctesttxn target sets DLOGSIZE=101, but the inspected transaction-labeled arm calls make gctest, not gctesttxn. Whether another unobserved build/deployment step resolves this is unknown. |
| scripts/gctest/generate.py and gc.pg | Four plotted series, up to 31 timepoints; no 30-minute GC series. |
| scripts/gctest/gctest.py | Retrieves AWS/Lambda Duration p50 and p99 in 60-second buckets, sorts timestamps, drops first and last buckets, saves percentile pairs; generator retains p50 and substitutes sequential indices for timestamps. |
| benchmark/gctest/workload.lua | Sends unique logical invocation IDs in asynchronous request envelopes. |
| result/gctest | Non-truncated recursive tree contains only .gitignore at this output path; no plotted JSON data there. |

Thus the available script path appears to vary collection scheduling rather than T itself. It does not by itself reconstruct all Figure 16 arms or establish the intended cross-table control. Nominal 10 req/s × 1860 s = 18,600 offered requests per full arm, not observed invocations/completions; no sample count recovered. A difference between the source release and the actual paper setup is a competing explanation; do not infer a paper error or misbehavior from this inspection.

## Metric boundary and PDC interpretation

The [official Lambda metric description](https://docs.aws.amazon.com/lambda/latest/dg/monitoring-metrics-types.html) defines Duration as function-code processing time excluding cold starts. This is not the time from user submission to semantically correct durable completion. Per-minute p50 values alone cannot reconstruct a pooled per-request median or failure-inclusive completion latency. The collector does not retain the sample count or timestamp in the saved pairs; the inspected output directory lacks even those pairs. No attempt to query CloudWatch or provision AWS.

Distinguish the maximum old-executor lifetime/fencing contract, collection scheduling, retained state size/I/O, and user-visible completion. Lower internal handler latency alone does not establish a better portable continuation mechanism. H2/RQ2 and H3/RQ3 remain unvalidated. This is a qualification of prior-art reproducibility, not a new acceptance requirement, new gap claim or condition for the pending H3 fixture. No exact experiment revision, original configuration or raw results confirmed. Root MIT license previously verified; dependencies and local execution unverified. No code executed or adopted.
