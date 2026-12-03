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
| [formal/](formal/README.md) | Executable finite-state safety model and TLA+ source; Lean/TLC execution pending |
| [simulator/](simulator/README.md) | Deterministic public task-custody model and paired scenario runner |
| [baselines/](baselines/README.md) | Remote-only infrastructure fixture; scientific comparator selection pending |
| [algorithms/](algorithms/README.md) | Exploratory local-fallback policy |
| [evaluation/](evaluation/README.md) | Correctness, performance, statistics, and external holdout boundary |
| [experiments/](experiments/README.md) | Plans, executed runs, raw results, failures, and reproducibility evidence |
| [research_memory/](research_memory/README.md) | Iteration and maintenance records |
| [findings/](findings/README.md) | Findings promoted through independent evidence and review |
| [papers/](papers/README.md) | Manuscripts from this program; distinct from source-paper notes |
| [harness/agents/](harness/agents/README.md) | Research, implementation, evaluation, and human roles |
| [harness/policies/](harness/policies/README.md) | Authority, promotion, and integrity policy |
| [harness/orchestration/](harness/orchestration/README.md) | Iteration protocol, report format, and repository checks |

The design label `pdc-research/` denotes this repository root. The GitHub repository remains `bati668/personal-distributed-computing`.

## Research state after the 2026-12-03 foundation implementation

- Milestone ID 1 remains open: [24 screened distinct works](literature/papers/index.json), with mixed evidence depth.
- H1–H3 remain proposed and unvalidated. Public synthetic exploration and finite-state checks exercise infrastructure; they do not establish application correctness, deployment performance, novelty, or independent reproduction.
- The simulator, trace checker, descriptive paired analysis, local diagnostic measurements, and bounded safety explorer are executable. The candidate sandbox is implemented with mandatory preflight and fail-closed behavior; this host rejects the required isolation setup.
- Independent evaluator credentials/environment and private holdout storage remain unprovisioned. Milestones 4–7 are not complete. See the [implementation status](harness/implementation_status.json) and [execution record](experiments/2026-12-03-foundation.md).
- Acceptance criteria, constitution, and milestone definitions were preserved. Original dated screening records are retained under `literature/evidence/`; old paths remain navigation links.

See the [alignment record](research_memory/2026-12-03-repository-alignment.md) for historical provenance and the [implementation record](research_memory/2026-12-03-foundation-implementation.md) for the subsequent authorized work.

## Execute the foundation

The recorded runs use Python 3.12 on Linux with its standard library for the public model and checks. The optional candidate backend additionally requires a compatible Linux x86-64 host, system Python, bubblewrap, and usable kernel isolation facilities. It refuses to run if preflight fails.

```sh
python3 harness/orchestration/run_checks.py
python3 formal/check_custody.py --tasks 3 --capacity 2
python3 -m simulator.run_suite --output experiments/runs/my-new-run --source-revision YOUR_COMMIT
python3 harness/orchestration/sandbox.py probe
```

The suite refuses to overwrite an existing output directory. Its manifest binds source and result hashes; raw event traces, failures, analysis, and scope travel with the run. Commands and observed outcomes for the first execution are in the [experiment record](experiments/2026-12-03-foundation.md).

## Check repository consistency

From the repository root, using Python 3 with its standard library:

```sh
python3 harness/orchestration/check_repository.py
```

The checker verifies expected paths, literature references/identities, local Markdown links, preserved evidence, and recorded protected-file hashes. It exits nonzero on a detected discrepancy. It does not run a scientific experiment, validate a hypothesis, enforce permissions, or create an isolated evaluator. Real holdout material must never be committed to this public repository.

For research execution, follow the [canonical loop](harness/orchestration/research_loop.md). Do not treat a successful structure check as evidence that the full research runtime exists.
