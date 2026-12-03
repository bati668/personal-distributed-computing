# Endpoint semantics and interface sufficiency — provisional gap

Date: 2026-12-03. Milestone ID: 1. [Source review](../evidence/2026-12-03-endpoints-and-xr.md). No novelty or validation claim.

P032 and P033 make it difficult to claim newness merely from moving deduplication or application state with a user. Durable workflow and retry mechanisms (P025–P030) are relevant competing approaches. A portable intent/outbox on a phone can retain pending work, but if the authoritative service applied an effect and its response was lost, local state alone cannot generally distinguish that history from one in which no effect occurred. In the absence of a reachable status query, durable recipient-side idempotency, or another trustworthy witness, mark the outcome unresolved rather than automatically retrying or reporting success. This is a conditional reasoning example, not a formal proof of all cross-provider models.

P034–P035 additionally suggest that PC nonownership must be evaluated at the task boundary rather than at the display or VM boundary. Distinguish:
- display replacement (can the user interact?);
- compute substitution (can equivalent applications execute?);
- task custody (is useful work recoverable?);
- authoritative external completion (was the effect accepted?).

Candidate future protocol (not adopted, no thresholds): use the same task semantics and verify output correctness, required hardware/dependencies and whether a separate PC was needed, blocked time, preparation and recovery cost, and user-reported discomfort/withdrawal separately. Compare appropriately capable local-first, remote-desktop and hybrid approaches where feasible; no comparator selected. Falsifiers of a claimed PC-free configuration include unsupported required applications, unreported fallback to a dedicated PC, or failure to preserve intended effects. Self-rated productivity cannot substitute for task success; avoid drawing safety/ergonomic conclusions from a synthetic simulator.

Next: screen controlled AR monitor comparisons, mobile MR workspaces and spatial window-management studies, and primary evidence on end-user total cost and task compatibility. Pursue cross-authority recovery counterexamples in parallel; no research scope or acceptance criteria changed.
