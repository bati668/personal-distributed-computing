# Evidence and promotion policy

Use the [acceptance criteria](../../ssots/acceptance_criteria.yaml) without changing their substance or inventing numerical pass thresholds. Not every criterion applies identically to every research question; record applicability and unresolved requirements for human review.

## Evidence states

| State | Required evidence | Appropriate destination |
|---|---|---|
| Literature record | Identifiable primary source, exact access depth, method, limits, and provenance | `literature/papers/` and `literature/evidence/` |
| Proposed hypothesis or gap | Falsifiable claim, competing explanations, source links, and untested status | `hypotheses/proposed/` or `literature/research_gaps/` |
| Executed exploration | Commands, candidate revision, environment, inputs, seeds where relevant, raw outputs, failures, and interpretation | `experiments/`, with an iteration record in `research_memory/` |
| Rejected or revised hypothesis | Evidence and reasoning against a precisely identified version; retain the original and residual uncertainty | `hypotheses/rejected/`, linked to the original proposal and supporting record |
| Independently validated claim | Independent execution evidence, evaluation provenance, uncertainty, applicable criteria, remaining limits, and human promotion decision | `hypotheses/validated/` and `findings/` |
| Major publication | Traceable validated claims and explicit human publication approval | `papers/` |

Candidate rejection can be documented from contradictory evidence without pretending all related questions are settled. An inconclusive result is not a rejection or validation. Use cross-links and version history when a hypothesis changes; do not rewrite its earlier prediction after observing outcomes.

## Validation handoff

The author supplies an immutable candidate revision and a reproducible development record. The evaluator separately executes the approved evaluation and retains the evaluation revision, environment, commands, outputs, and failures. The human principal investigator reviews the evidence before promotion into validated hypotheses or findings. Separate paper review is insufficient evidence for this transition.

No such independent execution or validated PDC result exists at this stage. The current literature milestone is not promoted by directory creation, passing repository checks, or collecting citations.

Hidden evaluation materials remain outside this public repository and outside the author's accessible environment. A public findings record may link only to information approved for release; it must not expose hidden test inputs or answers.
