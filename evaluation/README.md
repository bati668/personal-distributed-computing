# Evaluation

Status: executable public trace, statistics, and diagnostic-measurement components are available. Independent evaluator credentials/environment and private holdout provisioning remain absent.

Research roles may read public evaluation specifications but must not modify this directory or `ssots/acceptance_criteria.yaml`. The existing [acceptance criteria](../ssots/acceptance_criteria.yaml) are provisional and unchanged by this structure migration. Numerical thresholds require human approval before confirmatory experiments.

| Area | Purpose | Current implementation |
|---|---|---|
| [Correctness](correctness/README.md) | Public toy trace semantics and independently derived summaries | Implemented and tested; application-output validation pending |
| [Performance](performance/README.md) | Local Python elapsed time and allocation diagnostics | Implemented; actual device/comparable-resource experiments pending |
| [Statistics](statistics/README.md) | Reproducible descriptive paired bootstrap | Implemented; confirmatory design and effect sizes remain unapproved |
| [Holdout](holdout/README.md) | Boundary to externally protected evaluation material | Documentation only |

The [public candidate interface](../harness/orchestration/evaluate_public_candidate.py) binds output to the supplied synthetic workload and applies the trace checker after sandbox execution. It does not accept private datasets or claim independent evaluation. The actual sandbox is blocked by this host and refuses candidate execution. The repository integrity checker remains a maintenance aid; neither it nor the new components promotes a scientific claim.
