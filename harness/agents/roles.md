# Role specification

Authority is defined by the [research constitution](../../ssots/research_constitution.md). This document assigns responsibilities; it does not grant tool credentials or override that constitution.

| Role | Responsibilities | Boundaries |
|---|---|---|
| Researcher | Survey prior work, record evidence depth, propose or challenge hypotheses, preserve negative findings, and select a bounded task from the current milestone. | Treat SSOTs, baselines, and evaluation definitions as read-only. Do not access holdout material or mark self-produced results independently validated. |
| Implementer | Build candidate algorithms, candidate formal models, and simulator code; record reproducible exploratory executions and failures. | Use the approved baselines and evaluation definitions. Propose necessary changes for review rather than changing them to improve a result. Do not use hidden workloads for development. |
| Independent evaluator | Reconstruct an immutable candidate, execute the approved evaluation in a separate environment, preserve raw outputs, and report failed as well as passed checks. | Do not repair the candidate during evaluation or alter criteria. A new candidate revision requires a new evaluation record. Release only the permitted results of hidden evaluation. |
| Human principal investigator | Control research scope, budget, acceptance criteria, baselines, major direction changes, licensing, and major publication decisions; review evidence and authorize changes requiring those decisions. | An agent cannot assign this authority to itself. Routine research already authorized by the constitution does not require repeated approval. |

## Evidence for independence

An independent evaluation record must identify the candidate commit, evaluator identity or role, execution environment, approved evaluation revision, run commands, and accessible result artifacts. It must explain what separated evaluation from candidate development and how hidden material was kept out of the developer's workspace.

Two agents sharing the same workspace and repository credentials do not establish technical isolation. Literature cross-checking, a second reading of a proof, and code review must be reported under their actual names. A claimed proof from a source is not a proof checked by this project.

## Maintenance versus research execution

An explicitly authorized repository maintenance task may repair documentation or the layout and record the migration. That does not grant ordinary research iterations permission to modify protected criteria, baselines, evaluation code, or policy. Preserve the authorization and change provenance in research memory. Never alter a protected-file manifest merely to conceal an unexpected change.
