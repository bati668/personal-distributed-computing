# Canonical research loop

## 1. Establish the starting state

Read the repository revision and these governing records:

- [Research vision](../../ssots/research_vision.md)
- [Research questions](../../ssots/research_questions.md)
- [Research strategy](../../ssots/research_strategy.md)
- [Research constitution](../../ssots/research_constitution.md)
- [Acceptance criteria](../../ssots/acceptance_criteria.yaml)
- [Milestones](../../ssots/milestones.md)
- [Access policy](../policies/access_policy.json)

Read [the literature index](../../literature/papers/index.json), relevant evidence, existing hypotheses, and recent research-memory records. Do not access holdout material. Verify repository access and actual execution capabilities; if access fails, state that limitation and use only available evidence.

## 2. Select a bounded task

Choose one task from the earliest unresolved milestone, or document why an exception is necessary. Distinguish literature screening, candidate design, implementation, exploratory execution, and independent evaluation. Existing authorization allows routine research under the constitution; scope, spending, criteria, baseline, licensing, and major-publication changes remain human decisions.

## 3. Gather and preserve evidence

For literature work, verify primary sources, record the query and access date, and deduplicate by DOI or canonical work identity. Store individual paper records in `literature/papers/`, supporting screening records in `literature/evidence/`, and tentative gaps in `literature/research_gaps/`. Record abstract-only access and inaccessible sources explicitly. Update the paper index without counting another version of the same work as a new paper.

For hypotheses, add or revise traceable proposals under `hypotheses/proposed/` and record what would contradict them. Retain original predictions and their source evidence. A claim from a paper is not a result reproduced by this project.

Execute only feasible work with zero additional spending. Preserve candidate revision, code, environment, commands, inputs, seeds where relevant, raw outputs, and failures. Record unexecuted plans as plans. Do not claim a successful run from code inspection or a formal proof from an unverified model.

## 4. Check integrity and interpretation

Run the local repository checker and inspect its output. Treat protected criteria, baselines, and evaluation definitions as read-only during ordinary research. Report any detected divergence; do not edit the policy or reference hashes to hide it.

Separate exploratory findings from confirmatory conclusions. Apply the [promotion policy](../policies/promotion.md) before adding anything to validated hypotheses or findings. Consult [implementation status](../implementation_status.json) and actual run records rather than inferring runtime capability from file presence. The public synthetic suite, finite-state checker, and candidate sandbox code are available; the sandbox currently fails its required host preflight. Independent evaluator credentials/environment and hidden-workload infrastructure remain absent, so ordinary hourly runs cannot claim that these requirements were satisfied merely by invoking another agent.

For an authorized code iteration, run the [infrastructure checks](run_checks.py), preserve the relevant public run artifacts, and retain failures. Candidate execution must use [sandbox.py](sandbox.py) and stop if isolation is unavailable. The trusted built-in toy simulator is an infrastructure exploration; do not extend its results into H3, device-performance, or independent-validation claims. A numerical setting for a public fixture or descriptive bootstrap is not a scientific acceptance threshold.

## 5. Record and report

Append a dated English iteration record under `research_memory/`, linked to new evidence, hypotheses, experiments, or candidate artifacts. Identify the starting revision and the output commit when available. Preserve negative and inconclusive results. Use numeric Milestone IDs from the milestone registry.

Every iteration produces a concise Japanese user report, including no progress, execution failure, or blocked access. Use the [report template](report_template.md). Distinguish screened-paper counts from full-method verification and reproduced results. Report unknown numbers as unknown.

The daily review summarizes the last 24 hours of verified repository changes and available execution records, including costs, failures, hypothesis status, and decisions needed from the human. When repository or run history is unavailable, explicitly limit the report to the evidence that was accessible.

The existing hourly and daily schedules are managed outside this repository. Editing this protocol does not create, resume, or reschedule an automation.
