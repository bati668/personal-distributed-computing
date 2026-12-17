# P113 — Resumption estimand and incomplete-return tail

Date: 2026-12-18 JST. Milestone ID: 1 (open). Starting revision: `2276c4376624a08adb631cdf5fbf7bb9b0230b6b`. Additional spending JPY 0. Targeted primary-source follow-up, not a new paper or experiment.

## Provenance and selection

Iqbal and Horvitz, Disruption and Recovery of Computing Tasks: Field Study, Analysis, and Directions, ACM CHI 2007, 677–686, DOI 10.1145/1240624.1240730.
Search expressions: "Iqbal Horvitz Disruption and Recovery of Computing Tasks Field Study Analysis Directions 2007 resumption time Microsoft Research"; "task context restoration interruption resumption Iqbal Horvitz 2007 1240730 field study".
Sources accessed 2026-12-18:
- https://www.microsoft.com/en-us/research/publication/disruption-recovery-computing-tasks-field-study-analysis-directions/
- https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/CHI_2007_Iqbal_Horvitz-1.pdf
- https://doi.org/10.1145/1240624.1240730 (identity from existing index and publication metadata; resolver not independently opened this run).

Microsoft-hosted 10-page proceedings-format PDF; inspected lifecycle, deployment, results H4–H6 and design implications. Visually checked PDF pages 3, 6, 7, 8 and 9 (one-based). Existing [P113 card](../papers/p113-disruption-recovery-2007.md), [initial review](2026-12-06-review-context-and-interruptions.md), [adjudication](2026-12-14-m1-relevance-adjudication-p111-p120.md), [critical-path gap](../research_gaps/2026-12-12-rq1-critical-path-and-resumption.md), [resume/restart gap](../research_gaps/2026-12-06-resume-versus-restart-context.md), [delegation gap](../research_gaps/2026-12-04-delegation-and-resumption-gaps.md), and [session identity gap](../research_gaps/2026-12-14-session-versus-task-identity.md) checked. No new identity, no index change. Targeted duplication check only.

## Source observations and measurement boundary

Naturalistic DART logs from 27 employees over two weeks: 2,267 hours, 974 login/unlock sessions; 14 interviewees. In the lifecycle definition (PDF p.3), staying in a previously suspended application for over 15 seconds is used as a resumption proxy; this is not a test of recovered intent, artifact validity or completed work. In H4 (p.6), less-visible windows are associated with slower return; visibility was not randomized, and task priority, window placement and display use are plausible alternative explanations.

H5 (p.7) reports mean resumption-phase durations of 16m33s (immediate email), 15m50s (delayed email), 10m58s (immediate IM), 12m02s (delayed IM). H6 examines windows active during the 15 seconds preceding suspension and reports that on average 27% of alerts left users away from those windows for over two hours into resumption. Figure 2 shows return distributions for the four response categories, not an outcome-quality survival curve. H5 and H6 do not necessarily share observation units, aggregation weights, or inclusion/follow-up rules. Raw traces and precise handling of incomplete returns were not obtained.

## New consistency diagnostic (conditional arithmetic, not a reanalysis)

For any nonnegative return duration T with a common population/weighting and P(T > 120 min)=0.27, the restricted mean E[min(T,120)] is at least 120*0.27 = 32.4 minutes, since each such observation contributes 120. The unrestricted mean is no smaller (and may be infinite if non-return is defined as infinite). A common-weight mixture of the four H5 reported means cannot exceed 16.55 minutes. Hence these two summaries cannot both describe that single same-weight nonnegative duration under those assumptions. This is not a claim of error in the paper: H5 phase completion and H6 prior-window return are distinct descriptions; weighting, missing returns and censoring may further differ. The source's 27% is rounded, so the bound is approximate when using it as input. Do not use 32.4 minutes as an empirical PDC latency or a corrected H5 mean.

Toy endpoint reversal (invented deterministic example, no measured timings): same task and quality criterion, A interface restored at 2 s and user takes a further 30 s until the first valid useful action, B restores at 5 s and takes a further 10 s. A wins on technical restoration (2 vs 5 s) but loses on useful continuation (32 vs 15 s). No claim that the extra time is exclusively cognitive, or that AI summaries reduce it.

## Candidate measurement refinement (not a protocol adoption)

Report technical readiness, first user interaction, first semantically valid continuation and quality-checked completion separately for the same task identity. Include all assigned tasks and define observation horizon, return/abandonment/failure and censoring rules before evaluation. A restricted-mean time to valid continuation, deadline success and task-quality outcomes could supplement latency; these are measurement candidates, not new criteria. Treat genuinely abandoned or invalid tasks as explicit outcomes rather than automatically censoring them as though independent. Match resource preparation and review across arms. In addition to full VM migration, existing activity-oriented window restoration, task grouping and action replay are strong alternative explanations: P113 itself proposes them (p.9). Randomized or otherwise justified matched comparisons are needed to isolate any additional benefit of AI-generated context. H1/RQ1 and H2/RQ2 remain unvalidated; H3 unchanged. No independent reproduction, scientific experiment, formal-tool proof, new gap claim or adopted comparator. Source data, software license and reproducible artifact remain unverified. No source copy redistributed.
