# Partial replay and recovery resource boundaries — P370 and P266

Date: 2027-01-02 JST (15:36 start). Milestone ID: 1 (open). Starting revision: 8add2536537a2d066e3830e3d5ef62cee3e39840. Additional spending JPY 0. Targeted reinspection of two indexed works, following the previous recovery-headroom record; no new distinct paper or protocol change.

## Search and provenance

Queries: "Eg-walker shallow snapshots replay" (mostly unrelated and secondary results, excluded); '"Local recovery and partial snapshot" distributed stateful stream processing'; '"Collaborative Text Editing with Eg-walker" critical version replay'. P370 DOI 10.1145/3689031.3696076, [arXiv author copy](https://arxiv.org/pdf/2409.14252), sections 3.5–3.7, 4.3, Fig. 9; PDF indices 7, 8, 11 visually checked. No separate count for arXiv version. P266 DOI 10.1007/s10115-025-02509-z, [publisher full text HTML](https://link.springer.com/article/10.1007/s10115-025-02509-z), sections 4, 6.2–6.7; no PDF or raw data inspected for P266. Existing index parsed: 370 screened works, 290 populated unique normalized DOI strings. Uniformly verified relevance count unknown. Prior records [P370](2027-01-02-p370-editing-workload-replay-boundary.md), [headroom](2027-01-02-recovery-memory-headroom.md), [P266](2026-12-23-p266-recovery-placement-cost-boundary.md) retained. No exhaustive systematic-search denominator.

## New extraction: effect of clearing transient merge metadata

P370 Fig. 9 compares the same implementation with and without section 3.5 optimizations, rather than comparing distinct implementations. Printed CPU-time values (ms, rounded); ratio = disabled / enabled.

| Trace | Enabled | Disabled | Ratio approx. |
|---|---:|---:|---:|
| S1 | 1.8 | 9.8 | 5.44 |
| S2 | 2.7 | 17.1 | 6.33 |
| S3 | 3.6 | 24.4 | 6.78 |
| C1 | 56.1 | 69.8 | 1.24 |
| C2 | 82.6 | 95.4 | 1.15 |
| A1 | 8.9 | 23.9 | 2.69 |
| A2 | 23.5 | 23.7 | 1.01 |

The optimization depends on causal separation in the known event DAG. A newly received concurrent event can invalidate a previously critical version. A2 has no critical versions per the authors; arbitrary replay can still require the whole graph. For two diverging branches of k and m events, section 3.7 bounds the entries of each auxiliary tree by 2(k+m)+1; this is a logical entry bound, not a byte or whole-process memory limit. The algorithm needs the current materialized text and event graph for this partial replay mechanism. Clearing auxiliary state does not establish safe deletion of durable history. Section 3.7 gives an arbitrary-graph time upper bound O(n^2 log n). No independent proof check.

Prior experiment conditions: Ryzen 7950X, 64GB, seven real-derived traces (some repeated to scale), pinned core, no network, at least 100 timing repetitions except OT/A2 (10). These repetitions do not create independent workload samples. Figure 9 is a full-trace merge CPU-time ablation, not actual disconnect recovery, a partial-replay memory measurement, or a physical phone test. No paired raw timing analysis.

## Complementary resource trade-off: P266

In section 6.5, the authors estimate the basic local-recovery (LR) in-flight log payload at parallelism 64: 3200 tuples/s x 1 kB x 30 s = 96,000 kB; extended LR+ doubles that amount. Under the same payload-rate and retained-epoch assumptions, arithmetic extrapolation to 120 s yields 384,000 kB for LR and 768,000 kB for LR+. These are payload estimates, not measured heap usage; decimal kB as written, not MiB. Actual retained epochs, copies, object overhead and checkpoint delay could differ. The article tested checkpoint intervals 30/60/120 s and warns of heap limitations; do not interpret this extrapolation as measurements from those trials. Synthetic Flink 1.14 cluster conditions: 2–64 parallelism, five trials per scheme/condition, single-manager failure, replayable source, task managers 2 vCPU/4 GB; local means regional operator recovery, not a phone. Earlier resource-placement and endpoint caveats remain applicable.

## RQ2/RQ3 interpretation

Avoiding full reconstruction is prior art. The causal replay frontier (P370) and retained stream data window (P266) show different reasons why smaller reconstruction can still require resources elsewhere. A finite time-based retention rule alone cannot guarantee a safe causal frontier for an indefinitely offline writer; this is a conditional design caution, not a newly proven impossibility theorem or PDC result. A later approved comparison should account for retained state, replay source availability, and the work until useful continuation, rather than assume that a small checkpoint proves bounded recovery. No measured peak bound for partial replay or equal-cost device advantage is established. No amendment to M0–M2, baseline selection, threshold, or candidate. H1–H3 remain unvalidated. No new experiment, independent reproduction, or new formal proof.
