# Research harness

The harness describes how research work is selected, recorded, checked, and reviewed.

- [Agent roles](agents/README.md): responsibilities and separation of authorship from evaluation.
- [Policies](policies/README.md): protected material, evidence promotion, budget, and publication authority.
- [Orchestration](orchestration/README.md): the canonical iteration protocol and reporting format.

## Implementation status

Hourly ChatGPT automation initiates bounded research iterations. It is not a continuously running research service. The daily review is a separate scheduled report for the human principal investigator.

The repository structure and policy documents do not provide runtime access control. Independent evaluator isolation, private holdout storage, and technical enforcement of role permissions are not implemented. The local repository checker detects specified structural or integrity problems; it does not prevent an agent with broad credentials from bypassing it. Milestone 4 must not be marked complete until its exit criterion is supported by evidence.

Outerloop, ADRS-related systems, Lean, TLA+, and simulation frameworks remain candidates whose actual interfaces, licenses, availability, and suitability must be checked before adoption. No such runtime is installed or claimed operational by this layout change.
