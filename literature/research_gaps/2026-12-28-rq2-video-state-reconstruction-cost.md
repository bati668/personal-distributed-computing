# RQ2 — Accounting for planned state reconstruction across a work session

Date: 2026-12-28. Status: tentative, untested; not a new acceptance criterion or a claim of novelty.

[P312 evidence](../evidence/2026-12-28-p312-video-state-migration-cost-boundary.md) establishes application-selected state, pre-initialization and replay as prior art. [P276 evidence](../evidence/2026-12-24-p276-direction-migration-deadline-boundary.md) addresses placement/forwarding decisions rather than an executed data-plane handoff.

Open comparison question: for an equivalent portable task, is useful recovery still cheaper over the complete work session once recurring state capture, destination readiness, input replay availability and sudden source loss are included? A small cutover could be achieved by substantial work before handoff. Counterevidence would include an existing application-aware comparator achieving equivalent outcomes at equal or lower total resource cost, or a candidate failing to reconstruct the required task semantics. Explicitly distinguish planned handoff from abrupt loss, elapsed time from cumulative service-operation time, and content identity from occurrence identity where replay is involved. No new baseline, metric threshold, hypothesis promotion, or experiment performed.
