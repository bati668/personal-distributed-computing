# Research policies

The governing sources are the [constitution](../../ssots/research_constitution.md) and [acceptance criteria](../../ssots/acceptance_criteria.yaml). Their scope and thresholds are not redefined here.

- [Access policy](access_policy.json) records the intended role boundaries in machine-readable form.
- [Evidence promotion](promotion.md) distinguishes proposed, executed, reviewed, and independently validated work.
- [Protected-file manifest](protected_files.json) supports local integrity checks against recorded file contents.

## Enforcement boundary

These policies are declarative. The repository checker can detect covered changes, but neither a JSON policy nor a hash manifest is an access-control boundary when the same actor can modify it or bypass the checker. Do not describe a successful check as proof of evaluator independence, scientific correctness, or hidden-workload protection.

Technical enforcement will require separately controlled research and evaluation environments and credentials. That is an unresolved implementation task, not a completed outcome of adding these files.

The [candidate runtime](../orchestration/sandbox_runtime.md) now implements mandatory child-process controls and refuses execution when its preflight cannot establish them. This narrower implementation does not enforce the research-role permissions above. The [status record](../implementation_status.json) separates its blocked host execution from the still-unprovisioned evaluator and private storage.

## Holdout handling

This repository is public. Never commit hidden datasets, hidden test cases, their expected answers, restricted evaluator code, or credentials here. The public `evaluation/holdout/` directory documents the intended boundary only. Its contents must not be included in an ordinary research-worker workspace.

There is currently no provisioned private holdout store or isolated evaluator. Do not generate a public holdout and then call it hidden. Human-controlled provisioning and a documented evaluation handoff are required before confirmatory use.

## Existing operational constraints

Additional expenditure is JPY 0. No paid APIs, paid compute provisioning, or financial commitments. Record research in English and report progress to the user in Japanese. Preserve failed experiments and inconclusive findings. Escalate actual scope, budget, criteria, baseline, licensing, or major-publication changes to the human principal investigator; do not ask again for work already authorized.
