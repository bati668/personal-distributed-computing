# Provisional gap: namespace reconstruction and recoverable work

2026-12-04. Milestone ID: 1. Untested synthesis, not a novelty claim, evaluation change, or adopted architecture.

[Plan 9 published review](../evidence/2026-12-04-plan9-method-review.md) and [residual dependency review](2026-12-04-residual-dependency-gaps.md) motivate distinguishing (1) reconstruction of resource names and bindings, (2) availability and authorization of their targets, (3) recovery of live execution or semantically equivalent task progress, and (4) correctness of external effects.

Candidate counterexample for H2/H3: a reconstructed namespace resolves identical names but a target service is unavailable, a binding was changed after login, or an external action remains ambiguous. A compact descriptor alone would not restore useful work. Candidate future observations include binding reconstruction accuracy, service reachability, semantic continuation, preparation and verification costs. Existing namespace export, distributed file systems, checkpointing, and modern derivatives are competing prior art; further review is required. No acceptance criteria or comparator selection changed.
