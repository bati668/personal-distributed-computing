# Research Strategy

Status: operational plan derived from the existing constitution, milestones, acceptance criteria, and research records. It does not change research scope or acceptance criteria.

## Governing records

Read the [constitution](research_constitution.md), [vision](research_vision.md), [questions](research_questions.md), [acceptance criteria](acceptance_criteria.yaml), and [milestones](milestones.md) before selecting a task. Preserve the authority and restrictions recorded there. Numeric Milestone IDs remain stable.

At initialization of this strategy, the research remains at Milestone 1; consult the milestone register and subsequent research records for later progress. Question documents, directory scaffolding, source reviews, and agent reviews are not evidence that later milestones have been completed.

## Progression and artifact destinations

| Stage | Work | Record location | Evidence required before advancing |
|---|---|---|---|
| Literature | Search primary sources; deduplicate; record methods and limitations | `literature/papers/`, `literature/evidence/` | Verified relevance and traceable sources; distinguish abstract screening from method review |
| Research gap | Compare existing approaches and competing explanations | `literature/research_gaps/` | A bounded gap supported by the literature, including counterevidence |
| Hypothesis | Specify a falsifiable question, assumptions, and possible disconfirmation | `hypotheses/proposed/` | A measurable claim connected to a question and prior work |
| Evaluation design | Specify correctness, comparators, measurements, and uncertainty analysis | `evaluation/` under the existing authority rules | Appropriate independent evaluation and protected criteria; human-approved numerical thresholds before confirmatory work |
| Formal and baseline work | Reproduce relevant methods and formalize applicable properties; keep reference baselines under their existing authority | `formal/`, `simulator/`, `experiments/`; controlled references in `baselines/` | Reproducible execution and evidence relevant to the claim; formal methods only when applicable |
| Candidate and experiment | Implement candidates and execute feasible experiments | `algorithms/`, `experiments/` | Preserved code, environment, inputs, seeds where used, raw results, failures, and analysis |
| Validation | Check applicable gates and independently reproduce evidence | `hypotheses/validated/`, `findings/` | Independent evidence, traceable claims, and explicitly limited conclusions |
| Publication | Prepare papers and supporting evidence | `papers/` | Human approval for major publication and all relevant acceptance gates |

The [existing milestones](milestones.md) define exit criteria, including the target of 100 verified relevant papers. A count of screened citations is not that milestone's completion criterion. Incidental observations may inform later questions, but do not silently skip unresolved gates.

## One bounded iteration

1. Read the current repository state, governing records, and recent entries in `research_memory/`. Avoid duplicating completed work or a concurrent iteration.
2. Select a bounded task from the earliest unresolved milestone. Explain any justified exception without changing scope or criteria.
3. Record source identity, access depth, assumptions, and limitations. Distinguish another paper's result from a PDC inference or experiment.
4. When an experiment is authorized and feasible, label it exploratory or confirmatory, preserve its reproducible inputs, and retain negative and failed results. Do not use holdout information for candidate development.
5. Append the iteration's evidence and decisions to the appropriate artifact locations and `research_memory/`; reference exact commits or immutable artifacts when available. Do not overwrite historical failures to make a candidate appear stronger.
6. Report in Japanese: numeric Milestone ID, verified changes, literature counts when known, hypothesis/experiment status, GitHub result, additional spending, blockers, next task, and human decisions required. Report lack of progress and failure as well as success.

English is the repository record language. The existing hourly research/report schedule and daily human review are retained; this strategy does not create or reschedule automations.

## Controls and honest status

- Additional spending is JPY 0; do not start paid APIs, paid compute, or financial commitments.
- Research agents treat `ssots/`, `baselines/`, and evaluation controls as read-only. They must not change acceptance criteria or baselines; proposed changes are recorded separately for the existing human decision process. The principal investigator retains authority over scope, budget, criteria, major direction, licensing, and major publication.
- Research-agent access to the holdout is prohibited. The public `evaluation/holdout/` location must not be treated as a suitable place for real secret evaluation data.
- Independent evaluator isolation and technical holdout protection are **not implemented**. Documentation, directory names, and self-checks do not create that isolation. Confirmatory work requiring these controls must wait until the controls exist and are verified under the existing policy.
- Formal proof, specification checks, runtime correctness, performance, statistics, held-out evaluation, and independent reproduction answer different questions. Passing one does not substitute for the others.
- Outerloop, ADRS, Lean, TLA+, simulators, or other orchestration/execution tools remain candidates; verify identity, license, feasibility, and cost before adoption. Mentioning them in a plan is not an implementation claim.

## Current research priorities

Continue the literature review recorded in the [latest evidence](../literature/evidence/2026-12-03-offline-state-and-phone-resources.md): examine the 2026 Carry/Find lead through accessible primary sources; investigate recent device/cloudlet/cloud AI comparisons; and examine execution continuation and external-effect recovery. Complete methodological extraction for earlier abstract-only entries. Seek adoption and total-cost evidence separately from technical prototype results.

These priorities extend the existing plan within the approved broad scope. H1–H3 remain proposed, and no independent experimental validation has been recorded.
