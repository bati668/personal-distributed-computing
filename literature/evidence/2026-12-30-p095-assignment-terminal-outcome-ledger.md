# P095 — Assignment, terminal outcome, and timed-analysis denominators

Date: 2026-12-30 JST. Milestone ID: 1 (open). Starting revision: 2f3a4ac97a1df3312c12c880c1c07e03316935a0. Additional spending JPY 0. Targeted source audit, not a new study or replication.

## Selection and provenance

Queries on 2026-12-30: "AI agent task completion benchmark"; "Echoes of AI Borg maintainability participants incomplete tasks dropout phase 1 2026". Selected the already indexed P095 because the publisher reports assignment and noncompletion categories separately. DOI 10.1007/s10664-026-10889-1, Borg et al., Empirical Software Engineering 31:161 (2026-06-09), [publisher HTML](https://link.springer.com/article/10.1007/s10664-026-10889-1), sections 3.3.2, 3.4.1, 4.1.1–4.1.2, 4.2.1, 5.1 and abstract. Relevant published HTML accessed; no PDF analyzed in this iteration. The [original screening](2026-12-04-agent-work-and-ar-permissions.md), [December 21 artifact analysis](2026-12-21-p095-downstream-time-analysis-unit.md), [latency crosswalk](2026-12-21-rq1-matched-latency-outcome-crosswalk.md) and [crossed uncertainty note](2026-12-27-m1-crossed-participant-workload-uncertainty.md) already cover downstream artifact clustering and completer-selection bias. This follow-up specifically audits the upstream assignment-to-outcome ledger, rather than repeating their descriptive time reaggregation. No new paper or evidence-depth upgrade.

## Source-reported counts, not reconstructed individual outcomes

The late-2024 Java web-application experiment assigned AI-preferring developers nonrandomly to Task 1 AI assistance and selected a comparison cohort; Task 2 randomized manual evolution of earlier solutions. The publisher reports the following Task 1 figures in section 4.1.1, before its described reclassification of one assisted submission. These are reported categories, not harmonized unique-person counts.

| Category | AI cohort | No-AI cohort |
|---|---:|---:|
| Originally assigned | 118 | 106 |
| Valid solutions, reported before reclassification | 38 | 38 |
| Did not start | 51 | 36 |
| No valid submission | 20 | 23 |
| Explicit withdrawal | 9 | 8 |

The AI-column categories total 118; the comparison column totals 105, one below the stated 106. The source also retains two valid submissions by one AI participant and reclassifies one comparison submission as assisted, reporting 39/37 solutions afterward. These facts prevent assuming every solution row represents a distinct assigned person. The count difference is unresolved; no individual-level reconciliation or missing outcome imputation attempted. Do not interpret 38/118 versus 38/106 as a causal AI effect or every noncompletion as an AI failure.

Sections 3.3.2 and 3.4.1: acceptance-test failures excluded from analysis; 67 self-reported durations replaced recorded durations; 11 excessively long time values were removed (eight Task 1 and three Task 2). Task 2 had 225 reserved/assigned participants, 75 valid submissions, and 72 timed observations (section 4.2.1). The authors' Task 1 median time reduction of 30.7% therefore concerns observed timed successes, not all originally assigned tasks. No fully autonomous whole-problem agent was observed (section 4.1.1); no controlled RTT, AR, or PC-nonownership intervention. No raw data obtained this run; no inferential reanalysis.

## PDC methodological implication

Preserve one immutable assignment identifier and separate attempt, output and predecessor identifiers. A ledger should distinguish never started, started but unaccepted at observation close, explicit cancellation/withdrawal, acceptance failure, accepted output, and missing duration. Allow a retry or crossover to change actual exposure without rewriting original assignment; report both explicitly. The prior crosswalk already explains why a completer-only latency contrast can reverse. The new concrete source audit shows why even the denominators of such a comparison need provenance and reconciliation. Multiple outputs may belong to one person or assignment. An absent duration does not negate verified acceptance, and an absent acceptance is not an observed successful duration. This is a diagnostic suggestion within H1, not a changed criterion, adopted scoring rule, or evidence of H1/H2/H3. No novelty assertion, license adoption, or new threshold.
