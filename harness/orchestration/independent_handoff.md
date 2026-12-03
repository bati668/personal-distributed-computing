# Independent execution handoff

Status: a reviewable procedure and executable public components are available; no independent evaluator account, hidden dataset, or private execution host has been provisioned.

## Concrete prerequisites

An independently controlled evaluator must receive an immutable candidate revision, the unchanged acceptance criteria, the evaluation revision, and a documented application workload/protocol. Numerical acceptance thresholds still require the existing human decision before confirmatory experiments. The human selects the evaluator and controls any private dataset; a research agent must not generate, inspect, copy, or select its hidden answers.

The public candidate backend requires an unprivileged Linux x86-64 account, a trusted installed system Python and bubblewrap, and kernel namespace/seccomp support. Run `python3 harness/orchestration/sandbox.py probe` on that host and retain its complete result. The current host rejects the required setup. A failed probe must stop candidate execution; there is no approved unsandboxed fallback.

## Public rehearsal

1. Check out the immutable repository revision without secrets in the checkout.
2. Run `python3 harness/orchestration/run_checks.py` and inspect both test and repository results.
3. Run the public simulator into a new output directory using `python3 -m simulator.run_suite --output experiments/runs/NEW_ID --source-revision EXACT_COMMIT`.
4. Confirm source hashes and deterministic re-execution artifacts, while preserving failed runs.
5. Use `evaluate_public_candidate.py` only for its documented public synthetic trace contract. It binds the candidate to the supplied workload and recomputes metrics but does not validate application outputs.

## Remaining private evaluation design

Private storage, credentials, approved workload/labels, application-output scoring, resource fairness, reporting disclosure policy, and artifact release must be established outside the researcher's credentials. The current code intentionally provides no hidden-dataset path option; a public trace checker is not a sufficient evaluator for secret application workloads. Adding that mode before establishing authority and a workload would misstate the boundary.

Retain evaluator identity or role, candidate/evaluation commits, environment, commands, raw outputs, failures, uncertainty analysis, and the actual basis for independence. Release only permitted aggregate evidence. Two agents in the same workspace or a second run by the author do not establish independence. The [promotion policy](../policies/promotion.md) continues to apply.
