# Research harness

The harness describes how research work is selected, recorded, checked, and reviewed.

- [Agent roles](agents/README.md): responsibilities and separation of authorship from evaluation.
- [Policies](policies/README.md): protected material, evidence promotion, budget, and publication authority.
- [Orchestration](orchestration/README.md): the canonical iteration protocol and reporting format.

## Implementation status

Hourly ChatGPT automation initiates bounded research iterations. It is not a continuously running research service. The daily review is a separate scheduled report for the human principal investigator.

The [runtime status](implementation_status.json) distinguishes available code from verified deployment. The [candidate sandbox](orchestration/sandbox_runtime.md) constructs a constrained child process and requires a successful kernel-level preflight. The current host rejects isolation setup, so it does not launch the candidate. Public fixture execution, trace replay, statistics, diagnostic measurement, and finite-state exploration run locally without this optional candidate backend.

Independent evaluator isolation, private holdout storage, and technical separation of researcher/evaluator credentials remain unprovisioned. Candidate-child constraints do not restrict the maintainer or research agent that possesses the repository credentials. The local repository checker detects specified structural or integrity problems; it does not prevent an agent with broad credentials from bypassing it. Milestone 4 must not be marked complete until its full exit criterion is supported by evidence.

No external orchestration framework is adopted. A project-owned Python simulator and finite-state checker are implemented with the standard library. TLA+ source is present; TLC and Lean are unavailable and have not been executed. The hourly/daily schedule is unchanged.
