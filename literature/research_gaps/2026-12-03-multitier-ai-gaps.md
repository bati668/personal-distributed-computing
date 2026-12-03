# Provisional gaps: task-level AI placement and correction

Milestone ID: 1. Exploratory interpretation, not validated novelty.

- **Placement versus completion:** [P023](../papers/p023-edgeshard-2025.md) and [P024](../papers/p024-ce-collm-2025.md) show layer-level placement and adaptive inference are established. PDC still needs equal-quality task-level comparisons that include human review, transfer, aggregate compute and recovery. Existing systems may already address pieces of this question; continue search.
- **Correction versus commitment:** [P022](../papers/p022-correctable-operation-2026.md) shows a bounded setting where speculative local action and remote correction can outperform either alone, but delayed stale results sometimes cause errors. For knowledge work, examine whether revision-aware results and safe deferred commitment preserve correct outcomes under reordering and disconnection. Existing durable execution and optimistic concurrency work are competing explanations; this is not a new protocol claim.
- **Carry versus find:** average availability is insufficient to establish that a required resource can be left behind. The 2026 Carry/Find lead remains full-text inaccessible. Investigate failure coverage, fallback and user-owned resources before claiming PC nonownership.

The existing [H1](../../hypotheses/proposed/H1.md), [H2](../../hypotheses/proposed/H2.md), [H3](../../hypotheses/proposed/H3.md) are not modified or promoted. See [source inspection](../evidence/2026-12-03-multitier-ai.md). No benchmark, algorithm or acceptance threshold is selected.
