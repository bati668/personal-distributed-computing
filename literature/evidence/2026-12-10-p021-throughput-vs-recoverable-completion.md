# P021 — Useful computation versus recoverable user-task completion

Date: 2026-12-10 JST. Milestone ID: 1 (open). Starting commit: 6b3ccd45403908dbd5e344291a60ea3bbdf6f395. Evidence class: targeted reinspection of an existing work and descriptive arithmetic; no PDC execution or independent reproduction. Additional spending: JPY 0.

## Search and provenance

Query: `FemtoClouds Habak Ammar Harras Zegura 2015 experiment churn completed tasks oracle throughput pdf`. Include the indexed primary conference paper and publisher metadata only; exclude duplicate versions and secondary summaries from the count. P021 already exists ([paper card](../papers/p021-femtoclouds-2015.md), [initial evidence](2026-12-03-offline-state-and-phone-resources.md), entry 9). New distinct papers: 0.

- Habak, Ammar, Harras, Zegura, IEEE CLOUD 2015, pp. 9–16. [Publisher DOI](https://doi.org/10.1109/CLOUD.2015.12) resolved to IEEE bibliographic information on this date.
- [University-hosted original PDF](https://cse.buffalo.edu/faculty/tkosar/cse710_spring20/habak-cloud15.pdf): inspected Sections II–IV, including rendered pages 3–5 and 7 (one-based PDF pages), Table V, and Figures 4–6. Publisher PDF byte identity not checked.

## Method and interpretation

The controller assigns computation and collects output before worker departure; incomplete or unreturned work may require reassignment from scratch (II.A, III). The optimization weights completed tasks by their execution load, not by the number of distinct user tasks. The heuristic explicitly anticipates departure and schedules early result collection. The client description includes result notification, transfer, and local deletion; no end-to-end durable receipt protocol or controller-loss experiment is established by these passages.

Section IV.A defines compute utilization using work attributable to completed tasks. Network busy time includes transfer activity. Simulated arrivals of devices and tasks are Poisson. Section IV.B's stability experiment replaces each departing worker with an equivalent arriving worker immediately, unlike IV.C's prototype churn with a gap before rejoining. Do not treat these as the same failure model.

Section IV.C uses Galaxy S5 (Android 4.4.4), Nexus 10 and Nexus 7 (2013 tablets, Android 5.0.2). Full presence is one hour; the churn condition emulates two-minute average presence and one-minute average time until return. The reference oracle is retrospective with connectivity and execution-time knowledge, not a deployable baseline.

| Table V condition | Oracle (MFLOPS) | FemtoCloud (MFLOPS) | FemtoCloud/oracle (derived) |
|---|---:|---:|---:|
| Full presence | 16.54 | 14.23 | 86.03% |
| Emulated arrival/departure | 10.31 | 8.86 | 85.94% |

The measured system's throughput is 37.74% lower in the churn condition relative to full presence, while the oracle is 37.67% lower. These are descriptive ratios of published rounded aggregates, not estimated causal effects, confidence intervals, task-completion probabilities, or PDC results. Both denominators change. Counts of unique arrivals, admitted tasks, aborted attempts, unreturned results, correct user-visible completions and per-trial dispersion cannot be recovered from Table V. No raw task traces or artifact license inspected; no reproduction attempted.

## RQ3 implications (prospective only)

Maintain a unique logical task identity across retry attempts. For a common offered cohort of N tasks and a fixed horizon D, record correct recoverable completions divided by N separately from admitted-task completion, computation-weighted throughput, CPU work spent on failed/repeated attempts and result-transfer costs. Report still-pending and unknown outcomes rather than removing them. Define custody at the surviving user-accessible destination, not merely at a borrowed controller. A controller receipt is not automatically durable custody on the carried device.

Constructed example, not measured: two tasks of 9 and 1 arbitrary compute units. A scheduler completing only the 9-unit task achieves 90% of offered computation but only 50% of logical tasks. The estimands differ even without duplicate attempts. No assertion that FemtoCloud uses this particular workload.

Relevant prior art includes presence-aware scheduling and early collection, so neither constitutes novelty for PDC. A residual question is whether recovery and correctness on user-controlled surviving storage improve under the same offered workload and failures after counting preparation, re-execution and transfer costs. Existing result collection may suffice; no gap is established by this review alone. This is a measurement caution, not an adopted protocol, baseline change or new acceptance threshold. Do not expand the [existing fixed-version public fixture](2026-12-10-rq3-minimal-fixed-version-handoff.md) with distributed scheduling cases pending approval.

H1–H3 remain proposed/unvalidated. No scientific experiment, proof check or independent reproduction performed. No protected changes, holdout access or candidate execution.
