# RQ3 provisional scope note — interruption distribution versus worst-case prefix

2026-12-12 JST. Milestone 1 remains open. Start 0dc3b1b0f3703e85bce41980a84be4cc291fadd3. [Source reinspection](../evidence/2026-12-12-rq3-optimization-information-boundary.md). This is a bounded explanatory example, not a new mathematical result, selected comparator, protocol change or scientific experiment.

Three information regimes must be distinguished:
- Known fixed capacity and shared dependency costs: static set-union knapsack (P135).
- Unknown cutoff without an assumed distribution: incremental competitive analysis (P145–P148), under the respective utility and capacity assumptions. A deterministic worst-case guarantee differs from expected utility of a randomized ordering at each fixed cutoff.
- Random common departure time with a calibrated distribution: expected recoverable utility, not a worst-case competitive guarantee. An oracle that sees actual departure time in advance cannot be a fair deployable comparator.

## Illustrative known scheduling special case
Assume all independent task bundles are initially ready, deterministic positive transfer-plus-durable-receipt durations p_i, additive nonnegative values w_i earned only at receipt, a single serial link, unlimited receiving capacity, no dependencies across bundles, no preemption, no retries, and no other failures. Let an independent common departure time D have exponential survival P(D >= t)=exp(-lambda*t), lambda>0, known to all policies. A fixed order has nominal completion times C_i. Expected surviving utility is sum_i w_i exp(-lambda*C_i) by linearity of expectation (survival indicators are not independent). This is equivalent to minimizing weighted discounted completion cost, a classical scheduling objective.

For adjacent jobs i,j beginning at time t, the expected utility difference (i then j) minus (j then i) is
exp(-lambda*t) * [w_i exp(-lambda*p_i)(1-exp(-lambda*p_j)) - w_j exp(-lambda*p_j)(1-exp(-lambda*p_i))].
All other nominal completion times are unchanged. Thus ordering by decreasing w_i/(exp(lambda*p_i)-1) is optimal within this narrow fixed-order model by adjacent interchange; this is the known WDSPT rule, not claimed as original. As lambda tends to zero from above, the ranking tends to weighted shortest processing time (apart from ties), not an inference about the exact zero-hazard case where all orders tie.

Arithmetic example, not measured data: p_A=1, w_A=1; p_B=2, w_B=2.5; lambda=ln(2) per time unit. Ordinary value/time prioritizes B (1.25 versus 1); WDSPT prioritizes A (1 versus 5/6). Expected value for A then B = 1/2+2.5/8=0.8125; for B then A = 2.5/4+1/8=0.75. These are exact hypothetical expectations, not observations, effect sizes, thresholds, or a sample. No execution or proof tool used.

## Limits and disconfirmation
Shared runtime/dependencies, eviction, alternative recovery routes, unreliable duration, protocol overhead, variable throughput, warning signals, policy-dependent departure, local capacity, and authorization may violate this special case. A departure distribution cannot be inferred from toy data or assumed exponential for real users. For general survival S(t), expected additive receipt utility is sum w_i S(C_i); adjacent preference can depend on the elapsed time. Expected utility does not ensure minimum per-event recovery and counts only unique tasks satisfying the same semantic requirements.

A candidate optimization method is unnecessary in a bounded case if a relevant existing policy reaches equivalent recovery and costs. A later comparison must match available forecasts, preparation and storage costs, receipt and workload semantics, and disclose prediction calibration separately from evaluation. No baseline or metric newly adopted. Keep the approved governance, H1–H3 and current minimal public feasibility fixture unchanged. Any expanded protocol or major direction remains for human review.
