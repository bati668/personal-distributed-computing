# P266 — Recovery placement, resource cost and endpoint boundary

Date: 2026-12-23 JST. Milestone ID: 1. Starting revision: 2dbc2aa6839a27bd407c2b59b9c2e8c96d0543cc. Additional spending JPY 0.

## 1. Primary-source screening

Search expression: `distributed task state migration checkpoint replay` (public web search). Selected the publisher's open-access research article because it reports selective recovery on a real runtime with explicit infrastructure and endpoint definitions. [Version of record HTML](https://link.springer.com/article/10.1007/s10115-025-02509-z), DOI 10.1007/s10115-025-02509-z; Sections 3–6, 7–8 and artifact statement inspected. Article published June 30, 2025. PDF, table cells/figure images and raw trials not independently retrieved; numerical ranges below come from the authors' prose. Journal review procedures and trial independence not separately checked. The 2022 precursor named in the article is not counted. Canonical index checked for both titles, DOIs and RegSnap strings; no matching entries. Related evidence filenames inspected, not exhaustive full-text deduplication.

## Method and conditions

The system stores regional snapshots and buffers input at region boundaries to avoid restarting the entire job. Extra buffers can isolate smaller recovery units. Local here means a subset of stream operators, not offline execution on a carried device. Recovery depends on surviving replay data or a broader checkpoint. The comparison uses modified Flink 1.14 against its global recovery mode, not VM migration or Clonos; operator placement is adjusted.

Synthetic workload: seven logical pipeline stages, five intermediate stages holding artificial 10 MB state per instance, 1 KB tuple payload, parallelism 2–64, input rate p × 50 tuples/s, balanced routing, one task-manager shutdown, five trials per reported condition. The cluster contains 200 containers across six machines; task manager containers have 2 vCPU and 4 GB memory. Authors report recovery improvements 18–68% versus global recovery, but Section 6.4 reports basic and extended layouts allocate 2× and 3× as many task managers respectively for the example single region (parallelism 8: 8, 16, 24). In-flight logs also consume heap. These are allocated task-manager counts, not measured billing or physical-machine count. No matched-cost advantage is identified by that comparison alone.

Synthetic recovery endpoint combines output downtime and time to restore a pre-failure latency reference using a ten-second sliding window. Nexmark q4/q5/q8 (modified window implementation, five-trial averages) instead measures from detected failed operator to last recovered operator marked running. These endpoints are not interchangeable. For q5 the extended recovery was slightly slower than basic recovery; q8 differences were under one second. The benchmark is not a real knowledge-work user task. No independent uncertainty estimate, per-trial raw records, randomized fault-position schedule or semantic output verification is claimed here.

## RQ2 inference (not an empirical result)

A smaller recovery unit or snapshot is insufficient to establish lower end-to-end cost when extra capacity, replay buffers, placement constraints and post-restart backlog are necessary. The reported gain is conditional on the topology and failure location; the selected single-manager failure is not correlated loss of a borrowed host and its replay source. Running status need not mean a useful, correct output is available. This is direct counterevidence to a novelty claim based solely on partial recovery and a reason to preserve the existing H2 requirement to count preparation and replay; it is not a new acceptance criterion or additional H3 prerequisite.

## Artifact and execution boundary

[Author artifact at inspected HEAD](https://github.com/takdir-rex/regsnap-plus/tree/8501c9dad2e58aea5ef55eebb375f6fa57939018) identifies the Flink release-1.14 derivative, Clonos-derived logs, linked synthetic/Nexmark repos and scripts. Repository metadata reports Apache-2.0. The exact experimental commit, release provenance, transitive licenses, raw data and runtime feasibility remain unverified. No download, build, adoption or execution.
