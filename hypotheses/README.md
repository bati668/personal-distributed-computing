# Hypothesis Register

This directory tracks the existing H1–H3 research hypotheses and their evidence. On initialization, all three are proposed; none has been experimentally validated or rejected in this project.

| Hypothesis | Question | Canonical record | Status |
|---|---|---|---|
| H1 | RQ1: sensitivity of asynchronous AI workflows to network latency | [H1](proposed/H1.md) | Proposed; untested |
| H2 | RQ2: overhead and semantics of portable task state | [H2](proposed/H2.md) | Proposed; untested |
| H3 | RQ3: recoverable completion with local fallback | [H3](proposed/H3.md) | Proposed; untested |

The corresponding [question register](../ssots/research_questions.md) and [acceptance criteria](../ssots/acceptance_criteria.yaml) govern interpretation. Hypothesis IDs are stable across revisions and status changes.

## Recording and transitions

- `proposed/`: candidate claims, competing explanations, and evidence plans. Literature support or a successful exploratory run does not by itself move a claim to validated.
- `rejected/`: claims or explicitly scoped versions rejected with a documented reason and traceable evidence. Absence of evidence, lack of power, or an unfinished experiment is inconclusive rather than automatic rejection.
- `validated/`: scoped claims with applicable acceptance gates satisfied and independent reproduction documented. A literature-only observation, review by another agent, or repeated execution by the same evaluator does not establish independence.

Keep one canonical active record for each hypothesis. A status transition must retain its prior formulation, applicable workload/failure assumptions, linked experiment and analysis artifacts, reviewer or evaluator provenance, and the reason for the decision. Preserve the earlier state in version history and append a transition entry to `research_memory/`; update this index and relevant references together. Record material reformulations as new versions so that a rejected claim cannot silently become a different claim with the same apparent evidence.

Document any proposed change to a comparator or criterion separately for the existing human decision process; never change those controls to improve an outcome. Findings may be promoted only after independent validation, and major publication remains subject to human approval. The independent evaluator and holdout isolation are not yet implemented.
