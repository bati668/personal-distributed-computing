# Evaluation

Status: evaluator implementation and independent execution environment are not yet available.

Research roles may read public evaluation specifications but must not modify this directory or `ssots/acceptance_criteria.yaml`. The existing [acceptance criteria](../ssots/acceptance_criteria.yaml) are provisional and unchanged by this structure migration. Numerical thresholds require human approval before confirmatory experiments.

| Area | Purpose | Current implementation |
|---|---|---|
| [Correctness](correctness/README.md) | Observable semantics and specification conformance | Not implemented |
| [Performance](performance/README.md) | Comparable-resource measurements | Not implemented |
| [Statistics](statistics/README.md) | Uncertainty and preregistered analysis | Not implemented |
| [Holdout](holdout/README.md) | Boundary to externally protected evaluation material | Documentation only |

The repository integrity checker is a maintenance aid. It is not an implementation of these evaluators and does not make a result independently validated.
