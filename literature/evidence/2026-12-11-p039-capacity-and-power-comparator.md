# P039 — Capacity-constrained power comparison and comparator sensitivity

Date: 2026-12-11 JST. Milestone ID: 1. Starting revision: `4b403214f361df54bc6493e3c6c5e2e79e20df06`. Additional spending: JPY 0. Known-item source audit and arithmetic, not an executed PDC experiment.

## Search, identity and scope

Search expression: '"Power efficiency of thin clients" Vereecken 10.1002/ett.1431'. Accessed 2026-12-11. Selected indexed P039 to extend the earlier [spatial review](2026-12-03-spatial-performance-and-energy.md) and [energy card audit](2026-12-05-card-audit-energy-economics.md) with a distinct capacity/comparator calculation; also read the [marginal-capacity review](2026-12-09-shared-energy-marginal-capacity.md). No new work identity. Ghent [journal metadata](https://biblio.ugent.be/publication/1140934) confirms European Transactions on Telecommunications 21(6), 479–490 (2010), [DOI 10.1002/ett.1431](https://doi.org/10.1002/ett.1431). The workshop record https://biblio.ugent.be/publication/1265766 has the same title/authors; conservatively excluded from counting. The [author manuscript bundle](https://backoffice.biblio.ugent.be/download/1140934/1140947) begins with a different paper (PDF pages 1–3); exclude it from this review. Inspected manuscript sections 3.2.2–3.2.5 and 5–6, visual pages 7, 8, 10–12 (one-based PDF). Publisher DOI retrieval failed; no depth upgrade.

## Method and conditional arithmetic

The authors measure period-specific devices under controlled CPU load and use analytical office scenarios, not a matched modern user-task trial. Table 1 and 2: desktop base 82.6 W, slope 13.9 W; laptop base 28.6 W, slope 10 W; terminal 4 W; server base 217 W, slope 10.42 W; capacities 1401 (desktop) and 4*1435 (server); PUE 2. Access-network per-user active powers 2.7, 7.6, 12.2 W. Local CPU load 0.2, negligible per-session CPU overhead and traffic-dependent power assumed. Deeper network equipment is omitted in the example, local standalone apps assigned no network power. No lifecycle, current price or quality-equated task energy result.

Reconstruct a simplified active-state calculation from equations 10, 11, 15–16 and Table 1, applying PUE once to measured server power (interpretation consistent with Figure 2, not recovered author code). Define q=0.2*1401/(4*1435)=0.0488153310, server load N*q, feasible N<=1/q=20.4854 under this CPU-only model. P_desktop=82.6+0.2*13.9=85.38 W; P_laptop=28.6+0.2*10=30.60 W. P_thin(N)=4+P_net+2*(217/N+10.42*q). This uses the desktop-derived workload on both reference PCs as in the simple 20% scenario; equal CPU load is not proof of equivalent completed work. Memory, latency, contention and tail capacity may further reduce feasible sharing.

| Network | P_thin at N=20 (W) | Reduction vs desktop | Reduction vs laptop | Strict break-even N vs laptop |
|---|---:|---:|---:|---:|
| ADSL2 | 29.4173 | 65.55% | 3.86% | >18.9663 |
| VDSL2 | 34.3173 | 59.81% | -12.15% | >24.1343 |
| PON | 38.9173 | 54.42% | -27.18% | >32.4300 |

Reduction=1-P_thin/P_reference. Break-even N=434/(P_reference-4-P_net-2*10.42*q), with a positive denominator. For integer N, only ADSL2 can beat the laptop within the simplified CPU limit (19 or 20). The other two require more users than the model permits. Computed with inline Python, no candidate execution. The values are a reconstruction with rounded source inputs, not a new measurement, original code reproduction or a modern deployment forecast. In particular the paper's R=P_reference/P_thin is a ratio, not percent energy saved.

## Interpretation and limitations

A large saving against an old desktop can coexist with an increase against a laptop, even before adding AR/phone display power, storage, recovery or preparation. Increasing consolidation without checking the capacity/quality constraint can make an infeasible design appear efficient. The manuscript's idle-user results additionally depend on whether servers and network enter reduced-power states. Future cost comparisons should disclose reference-device type, actual equivalent output and deadline, feasible concurrency, endpoint and network boundaries, and attributable versus incremental energy. Do not reuse the historical numerical break-even as a current threshold. The source reports a repeated 'server' label for two different measurement variation values in section 5; no correction inferred and no raw observations were available for uncertainty analysis. Existing gaps remain tentative; no comparator adopted, no criteria or hypothesis change, no independent reproduction.
