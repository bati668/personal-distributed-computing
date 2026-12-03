# Personal Distributed Computing research

Investigate whether dedicated personal PC ownership can be replaced by secure, persistent access to computing resources across wearables, phones, edge hosts, and cloud. Feasibility, novelty, and economic advantage remain research questions.

## Start here

Read the [vision](ssots/research_vision.md), [questions](ssots/research_questions.md), [strategy](ssots/research_strategy.md), and [constitution](ssots/research_constitution.md). The [acceptance criteria](ssots/acceptance_criteria.yaml) and numeric [milestones](ssots/milestones.md) govern research claims. Agent instructions are in [AGENTS.md](AGENTS.md).

Additional spending is **JPY 0**. Scheduled research/reporting is hourly, with daily human review. Records are English; user-facing reports are Japanese. A scheduled iteration is not a continuously running research process.

## Repository layout

| Location | Content |
|---|---|
| `ssots/` | Vision, questions, strategy, constitution, milestones, and acceptance criteria |
| [literature/papers/](literature/papers/README.md) | Individual source-paper records and deduplicated index |
| [literature/evidence/](literature/evidence/README.md) | Source-inspection evidence and original screening records |
| [literature/research_gaps/](literature/research_gaps/README.md) | Provisional gaps, competing explanations, and novelty checks |
| [hypotheses/](hypotheses/README.md) | Proposed, rejected, and independently validated hypothesis records |
| [formal/lean/](formal/lean/README.md), [formal/tla/](formal/tla/README.md) | Formal reasoning artifacts when applicable; not yet implemented |
| [simulator/](simulator/README.md) | Simulation models and configuration; not yet implemented |
| [baselines/](baselines/README.md) | Protected comparison implementations; none frozen yet |
| [algorithms/](algorithms/README.md) | Candidate implementations; not yet implemented |
| [evaluation/](evaluation/README.md) | Correctness, performance, statistics, and external holdout boundary |
| [experiments/](experiments/README.md) | Plans, executed runs, raw results, failures, and reproducibility evidence |
| [research_memory/](research_memory/README.md) | Iteration and maintenance records |
| [findings/](findings/README.md) | Findings promoted through independent evidence and review |
| [papers/](papers/README.md) | Manuscripts from this program; distinct from source-paper notes |
| [harness/agents/](harness/agents/README.md) | Research, implementation, evaluation, and human roles |
| [harness/policies/](harness/policies/README.md) | Authority, promotion, and integrity policy |
| [harness/orchestration/](harness/orchestration/README.md) | Iteration protocol, report format, and repository checks |

The design label `pdc-research/` denotes this repository root. The GitHub repository remains `bati668/personal-distributed-computing`.

## Research state at the 2026-12-03 structure alignment

- Milestone ID 1 remains open: [21 screened distinct works](literature/papers/index.json), with mixed evidence depth.
- H1–H3 remain proposed and unvalidated. No PDC experiment, mechanical proof, or independent reproduction has been completed.
- The repository structure, records, and maintenance checks are available. Simulation, evaluators, protected execution environments, and external holdout provisioning are not implemented.
- Acceptance criteria, constitution, and milestone definitions were preserved. Original dated screening records are retained under `literature/evidence/`; old paths remain navigation links.

See the [alignment record](research_memory/2026-12-03-repository-alignment.md) for provenance and the distinction between maintenance and research progress.

## Check repository consistency

From the repository root, using Python 3 with its standard library:

```sh
python3 harness/orchestration/check_repository.py
```

The checker verifies expected paths, literature references/identities, local Markdown links, preserved evidence, and recorded protected-file hashes. It exits nonzero on a detected discrepancy. It does not run a scientific experiment, validate a hypothesis, enforce permissions, or create an isolated evaluator. Real holdout material must never be committed to this public repository.

For research execution, follow the [canonical loop](harness/orchestration/research_loop.md). Do not treat a successful structure check as evidence that the full research runtime exists.
