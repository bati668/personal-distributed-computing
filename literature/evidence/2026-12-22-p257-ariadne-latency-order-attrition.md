# P257 — HUD latency, order and attrition

Date: 2026-12-22 JST. Milestone ID: 1 (open). Starting revision: `891d64e4566f8a9bf781a74dc76b739a38cbbcdf`. Additional spending JPY 0. Targeted literature screening; not a PDC experiment.

## Search and selection

Web queries on 2026-12-22: "augmented reality head mounted display latency task performance human study remote assistance delay wearable 2025 2024"; "augmented reality latency task performance study registration latency manual task head mounted display empirical IEEE". Selected the 2026 ARIADNE article because it manipulates display lag and reports both primary and secondary task outcomes, with a crossover design. Other hits (guided assembly, surgical feedback and matched real/virtual latency) were not method-screened or counted in this iteration. No title/DOI duplicate in the pinned 256-entry index. This is a focused search, not an exhaustive inclusion/exclusion ledger.

## Entry 1 — source and method

Kana Okano, Andrew Whitig, Marisa Smith, Aaron Gardony. A high-fidelity testbed for evaluating ambulatory augmented reality human-machine interfaces. Human-Intelligent Systems Integration, version of record 2026-02-24; DOI 10.1007/s42454-026-00092-4. Read publisher HTML sections 2–7 and data/rights statements: https://link.springer.com/article/10.1007/s42454-026-00092-4. No PDF or separate figure-image inspection claimed.

Counterbalanced two-period within-person pilot, simulated AR in Varjo VR-3/Unity VR; added head-to-HUD lag 0 or 150 ms. All practiced the fixed condition first. Of 34 enrolled, 6 technical exclusions and 5 sickness withdrawals left 23 analyzed. Two gesture input systems (18/5 completers). Bayesian logistic accuracy and ex-Gaussian response-time models include condition-by-session and participant random intercept; paired Wilcoxon tests for aggregate navigation metrics.

## Author-reported results and limitations

Section 4: detection-response task (DRT) estimated accuracy fixed .92 (95% HPD .89–.95), lagged .82 (.79–.85). Fixed-first sequence .87 to .86; lagged-first .79 to .98. Main search duration 9.9 vs 10.6 min; no statistically significant difference in navigation metrics. Section 6 reports all sickness withdrawals followed fixed condition. Section 4 contains a directional wording inconsistency for session accuracy (.83 first vs .92 second); discussion describes improvement. Raw data restricted for privacy, no software/license verification. Article CC BY-NC-ND 4.0, not a code license. No article figure or dataset reproduced.

## PDC interpretation (researcher inference)

The rounded marginal accuracy difference is 10 percentage points, not an independently fitted contrast or confidence interval. 11/34 = 32.35% of enrollees were excluded or withdrew. Sequence-specific results and missing outcomes caution against treating completer marginal means as a population effect. With only two periods, condition, period, learning and carryover require care; the fixed-only practice introduces unequal exposure histories. Device/gesture variability, small sample and simulated overlay lag limit external validity. A non-significant duration comparison does not establish equivalent speed. No evidence that 150 ms is an acceptable WAN RTT, that fixed HUD has zero physical latency, or that AI delegation improves performance.

For RQ1, task-level correctness and secondary interaction errors can change even where completion-time differences are inconclusive. A responsive local presentation path and asynchronous remote execution are distinct mechanisms; their effects need not be interchangeable. Preserve order, all attempts, missing outcomes and quality in any later approved comparison; do not turn the reported numbers into simulation parameters or thresholds. This extends P256's measurement issue without changing the hypothesis or any evaluation gate. No new protocol/comparator selected and no novelty claim.
