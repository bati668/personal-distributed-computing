# Public analytic fixtures for confirmation scheduling — 2026-12-06 JST

Milestone ID: 1. Starting revision: `c490278fc26705be1d6efad6cc6d0193776f89c1`. Follow-up to [recurrence audit](../evidence/2026-12-06-p107-recurrence-audit.md) and [public workload candidate](2026-12-06-h1-public-workload-candidate.md). These are public, hand-derived expected outputs under the literal stationary interpretation of the printed equation, not executions, hidden inputs, pass thresholds or adopted baselines.

Use constant confirmation cost c, per-step diagnosis and redo costs both 1, correction cost zero, final verification mandatory, and p=0.8 for each step unless specified. No original code executed. For one step V=(c+0.2*(1+1))/0.8. For two steps let V1=(c+0.4)/0.8. If the next checkpoint is step 1, the residual value is 2*V1. If the next checkpoint is step 2 (followed by an optimal residual policy after a first error), it is (c+0.2*3+0.16*(3+V1))/0.8 = (1.2*c+1.16)/0.8. Thus the two candidates tie at c=0.45; this is a mathematical boundary within the artificial fixture, not an empirical effect or acceptance threshold.

| Fixture | c | first-checkpoint 1 cost | first-checkpoint 2 cost | expected decision |
|---|---:|---:|---:|---|
| one step, p=0.8 | 1 | 1.75 | n/a | step 1 |
| two steps, p=0.8 each | 0.25 | 1.625 | 1.825 | step 1 |
| two steps, p=0.8 each | 1 | 3.5 | 2.95 | step 2 |
| two steps, p=1 each | 1 | 2 | 1 | step 2 |

For p=0 at the first action, with unchanged retry probabilities and positive confirmation cost, the literal model cannot advance with finite expected cost. Do not turn this edge case into zero or silently replace it with perfect repair. An alternative model with guaranteed correction is a separate fixture family. Later tests should distinguish adaptive recovery (the table) from a fixed open-loop checkpoint sequence. The objective omits initial execution time if it is treated as common, and does not automatically model time when a user is free to do other work.

For the proposed synthetic expense task, compare final-only, every-step and a source-faithful adaptive policy after clarifying repair semantics. Keep any model parameters shared between interfaces and record preflight, output hashes, error tapes and actual measurement provenance when execution is authorized. For H1, account separately for network delay, human availability, active review, redo, and elapsed time. The scheduling gain may disappear if notification delivery or user availability dominates; no test of that claim has been executed. No code changes, no acceptance criteria changes, no holdout, no formal selection.