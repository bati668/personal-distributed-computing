# Research Questions

Status: draft questions derived from the existing H1–H3 hypotheses. None has been validated or rejected through a PDC experiment.

## Program question

For which specified workloads, resource arrangements, and failure conditions can a user complete and preserve useful work without owning a dedicated PC, while satisfying the existing correctness and evaluation requirements?

The [vision](research_vision.md) defines the provisional meaning of dedicated-PC nonownership. The [acceptance criteria](acceptance_criteria.yaml) are unchanged. Creating this question register does not close Milestone 3; the evidence-backed gap and confirmatory protocols remain unresolved.

## Question register

| Question ID | Question | Existing hypothesis | Evidence still needed |
|---|---|---|---|
| RQ1 | Under which conditions do asynchronous AI-assisted workflows incur less user-visible delay from network latency than comparable interactive remote-desktop workflows? | [H1](../hypotheses/proposed/H1.md) | Equal-quality task comparisons that include human review, corrections, and failed work |
| RQ2 | When does a portable task-state representation reduce total transfer and recovery overhead relative to whole-VM migration while preserving equivalent task semantics? | [H2](../hypotheses/proposed/H2.md) | A precise state model, relevant existing comparators, and correctness/recovery evidence |
| RQ3 | Under which intermittent-connectivity and host-departure conditions does local fallback improve recoverable task completion, and what resources does it require? | [H3](../hypotheses/proposed/H3.md) | Working-set coverage, failure traces, reconciliation behavior, and measured local resource costs |

## Falsifiable interpretations

### RQ1: sensitivity to latency

In a later protocol, vary network conditions while holding the task's required output quality and applicable review obligations constant. Observe task completion time, time the user is blocked, correction work, and task success. The proposed benefit is challenged if it disappears after these costs are included or if it is attributable to a different task or quality level.

Asynchronous behavior alone is not a novelty claim: phase separation and latency-sensitive interaction already appear in the [state/interactivity evidence](../literature/evidence/2026-12-03-state-and-interactivity.md). Modern AI-workflow evidence is still needed.

### RQ2: portable task state

A later protocol must specify what is captured, reconstructed, replayed, or unavailable after transfer. Observe end-to-end time until useful continuation, bytes transferred, preparation costs, correctness, and recovery after failure. A small transfer does not support H2 if it excludes required reconstruction or cannot preserve the task's observable semantics.

Task data convergence, execution continuation, and external effects are separate obligations. Candidate comparisons involving VM migration, application checkpoints, and replication must be assessed against the [existing prior-art record](../literature/evidence/2026-12-03-offline-state-and-phone-resources.md) before selection. No baseline is selected or modified by this document.

### RQ3: local fallback

A later protocol must disclose the data and runtime already present locally, the preparation needed, and the failure model. Observe completed work that remains recoverable, pending and authoritative outcomes, reconciliation effort, and local resource use. The proposed benefit is challenged when it depends on unreported preloading, loses pending work on departure, or fails to preserve required task semantics.

Disconnected operation is established prior art. The question concerns bounded PDC configurations and failure conditions, not whether offline file editing is possible in general. See the [Coda, Bayou, and local-first evidence](../literature/evidence/2026-12-03-offline-state-and-phone-resources.md).

## Protocol decisions still open

Workload selection, reference implementations, randomization and repetition plans, effect sizes, uncertainty analysis, and any confirmatory thresholds require a documented protocol under the existing governance. These measurement candidates are not numerical acceptance criteria. Inconclusive evidence remains inconclusive; it does not automatically support or reject a hypothesis.

Research agents may not access the holdout. Independent evaluator isolation and technical enforcement of holdout separation have not yet been implemented, so no independent-validation or protected-holdout claim is supported by the repository structure alone.
