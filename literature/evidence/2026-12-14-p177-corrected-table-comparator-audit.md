# P177 — corrected Table 2 and comparator sensitivity

Date: 2026-12-14 JST. Milestone ID: 1 (open). Starting revision: 76866e618c8b6c6f520df404e3ac3a044365789f. Additional spending: JPY 0. Documentary audit only.

## Search and provenance

Targeted query: "Plank Libckpt transparent checkpointing under Unix 1995 USENIX full paper pdf Tennessee checkpoint". Selected existing P177 for source-version and comparator review after reading the index, paper card, prior [state-exclusion review](2026-12-10-rq2-checkpoint-state-exclusion.md) and [closure packet](2026-12-12-m1-closure-decision-packet.md). The earlier method review did not record the correction sheet or appendix table. No new distinct work; DOI remains unestablished. Publisher metadata: [USENIX](https://www.usenix.org/conference/usenix-1995-technical-conference/libckpt-transparent-checkpointing-under-unix). Author bibliography gives pp. 213–223. The newly located [legacy publisher entry](https://www.usenix.org/legacy/publications/library/proceedings/neworl/plank.html) lists ASCII and PostScript files; ASCII retrieval failed at both legacy and nonlegacy URLs; PostScript not retrieved this iteration. No publisher-final inspection claim.

The [Cornell course copy](https://www.cs.cornell.edu/courses/cs717/2001fa/papers/plank_j.usenix.95.pdf) and [author copy](https://web.eecs.utk.edu/~jplank/plank/papers/USENIX-95W.pdf) are both 14-page PDFs. Visually inspected zero-based pages 1 and 13 in each. Both include a correction notice stating that the published Table 2 interchanged mean checkpoint duration and mean checkpoint size; both display the same corrected column headings and selected values. Byte identity and original printed table not checked. These are alternate copies of the same work, not independent evidence or a new registration. Retain existing access-depth label conservatively.

## Descriptive comparator sensitivity

Source: corrected appendix Table 2, five scientific applications on SPARCstation 2, SunOS 4.1.3, NFS-backed disk; three applications have programmer-directed variants. Compare the minimum reported total checkpoint overhead among the four no-directive checkpoint configurations with the minimum among the four directive configurations for each of those three applications. No-checkpoint runs excluded because recovery capability differs. This is a post hoc descriptive best-of-configurations comparison, not a preregistered estimator, statistical test or reproduced result.

| Workload | Best no-directive overhead (s) | Best directive overhead (s) | Relative reduction | Total runtime reduction (same selected rows) |
|---|---:|---:|---:|---:|
| MAT | 10.3 (incremental + fork) | 9.8 (fork) | 4.85% | 0.054% |
| SOLVE | 34.9 (fork) | 6.6 (incremental + fork) | 81.09% | 3.30% |
| CELL | 70.4 (fork) | 41.5 (fork) | 41.05% | 2.56% |

Calculation: 100*(1-directed/ordinary); total runtimes respectively 931.0 vs 930.5, 857.6 vs 829.3, 1130.3 vs 1101.4 seconds. Arithmetic performed on published aggregate values, not raw measurements. MAT has 11 checkpoints in each selected row; SOLVE and CELL have 7 each. Equal counts do not establish equal failure exposure or checkpoint timing. Section 6.4 notes application-specific placement and modified minimum interval for CELL. No repeated-run uncertainty or end-to-end failure recovery data extracted. Configuration selection is optimistic; generalization unsupported. Checkpoint foreground overhead, asynchronous checkpoint duration, checkpoint size and whole-job elapsed time are different metrics.

## Relevance and limits

For RQ2/H2 this is counterevidence against novelty based solely on application-aware state exclusion and against using only an unoptimized full snapshot comparator. A large relative saving in checkpoint overhead is not the same as a large saving in total task time. Candidate future comparisons should report these metrics separately and account for matched recoverable work, checkpoint placement, preparation, restore/replay, and semantic correctness; no baseline or protocol adopted. The source does not establish heterogeneous migration, external-effect consistency, or borrowed-host loss recovery. No candidate code executed, scientific experiment, independent reproduction, proof or new PDC claim. License and build feasibility unverified. No thresholds or protected paths changed.
