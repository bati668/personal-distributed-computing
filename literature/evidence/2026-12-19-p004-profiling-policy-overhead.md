# P004 — Profiling cost and policy-dependent state estimates

Date: 2026-12-19 JST. Milestone ID: 1 (open). Starting revision: `40d4268fde1d489e1f2b8f2b860b6416f841ab8d`. Additional spending: JPY 0. Targeted source/method review, not a PDC experiment or a new work.

## Search and identity

Known-item query: "MAUI making smartphones last longer code offload Cuervo 2010 energy profiler training cost solver periodic profiling battery measurement pdf". Include the existing ACM MobiSys 2010 work only; exclude alternative copies and secondary reports as new papers. [P004 card](../papers/p004-maui-2010.md), [previous methods review](2026-12-04-offload-method-review.md). The earlier review concerns placement and handset energy; this audit specifically checks the cost of collecting the placement inputs, not just the cost of transferring state.

Cuervo et al., MobiSys 2010, pp. 49–62. DOI [10.1145/1814433.1814441](https://doi.org/10.1145/1814433.1814441) is already indexed; direct resolver access failed today, so do not change verification label. [Microsoft Research publication metadata](https://www.microsoft.com/en-us/research/publication/maui-making-smartphones-last-longer-with-code-offload/) and [CMU-hosted proceedings PDF](https://www.andrew.cmu.edu/course/15-821/assets/READINGS/PAPERS/cuervo2010.pdf) retrieved. Sections 5.1–5.3, 6, 7.1, 7.3.1–3 reviewed; rendered PDF pages 6, 7, 8 and 11 (one-based) inspected, including Figures 6 and 13. Publisher-byte identity not verified.

## Published methods and data

In Section 5.2.1, the authors compare five ways to estimate transfer size during a game using a nearby server. They distinguish per-call serialization/difference calculation from reuse of past estimates; LastDiff refreshes on actual remote invocations. Oracle is a zero-computation, perfect-information reference, not an implementable profiling method. Figure 6 labels the following game frame rates:

| Strategy | FPS |
|---|---:|
| FullDiff | 4.4 |
| FullSerial | 10.3 |
| LastDiff | 17.6 |
| LastSerial | 13.4 |
| Oracle | 17.7 |

LastDiff / FullDiff = 4.0 from the rounded published values; this is a descriptive ratio of system outcomes, not a measured isolated cost of serialization, an uncertainty estimate, or a new experiment. Section 7.3.3 separately reports mean state transfers of 23 KB without compression versus 12 KB using differences for the game. Do not combine the two figures into a per-byte or causal energy estimate. Section 7.1 gives the historical HTC Fuze/.NET platform and desktop server; number of independent trials and raw per-frame distributions for Figure 6 not established. No raw traces or artifact/license checked. Profiling histories did not survive separate program runs in the described implementation; remote CPU load was not explicitly modeled by the profiler. A cached profile may therefore be inaccurate on another borrowed server. The measured transfer size itself depends on previous remote placement decisions, so profile values are not policy-invariant observations.

## Interpretation for PDC

For an equivalent task under matched initial state, include the work required to estimate resource costs and to collect/move the state, not only payload bytes. Conceptual accounting for a serial path: T = T_profile + T_prepare + T_transfer + T_execute + T_recover, with disjoint phases; for overlapped execution use observed critical-path wall time instead of adding overlapping durations. Both profiling cost and state estimation error are relevant; a policy that repeatedly reuses the same host can have a warm delta base that another host lacks. Treat initial residency/history as part of the comparison, not as free input. A future adaptive scheduler must distinguish a genuinely lower overhead from advantages caused by different prior placements or ignoring the cost of observing state. MAUI already addresses this trade-off, weakening a novelty claim based on adaptive profiling alone. No new scientific threshold, comparator adoption, or change to the fixed-version H3 fixture. H1–H3 remain proposed; no code execution, independent reproduction, proof, or hypothesis promotion.
