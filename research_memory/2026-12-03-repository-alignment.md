# Repository alignment — 2026-12-03

Milestone ID: 1

Type: repository maintenance, not a research experiment.

Starting commit: `9c5f730d3ec434a79aeb3f62d0bd9bf40518229e`.

## Reason

The assistant had proposed a structured research repository but had only materialized a minimal subset before continuing literature work. The user identified that mismatch. This change implements the proposed artifact organization and documents the real implementation state. It does not count directory creation as research progress or introduce new research claims.

## Changes

- Added `ssots/research_vision.md`, `research_questions.md`, and `research_strategy.md` by expanding the existing mission, H1–H3, and research loop. The existing constitution, acceptance criteria, and milestone definitions remain byte-identical to the starting commit.
- Created all proposed research areas with a guide stating purpose, authority, expected artifacts, and current implementation status.
- Split 21 existing source identities into individual cards and a deduplicated `literature/papers/index.json`. Their evidence depths and lack of independent reproduction are preserved.
- Moved three full screening records into `literature/evidence/` without changing their contents. Old paths remain compatibility links. The source records still contain historical statements from their original iterations.
- Created provisional research-gap notes and three proposed hypothesis cards. No hypothesis was promoted to rejected or validated; no scientific finding was promoted.
- Established role, access, and promotion documentation under `harness/`, with a canonical iteration protocol and Japanese report template.
- Added a standard-library repository checker and an integrity manifest. They detect structural/reference/hash discrepancies; they do not enforce authority, isolate a worker, or execute a scientific evaluation.

## Before and after accounting

| Item | Before | After |
|---|---:|---:|
| Distinct screened works | 21 | 21 |
| Existing full screening records | 3 | 3, preserved |
| Proposed hypotheses | 3 embedded in notes | 3 explicit cards |
| Rejected hypotheses | 0 | 0 |
| Independently validated hypotheses | 0 | 0 |
| Executed PDC experiments | 0 | 0 |
| Mechanically checked PDC proofs | 0 | 0 |
| Additional spending for this maintenance | JPY 0 | JPY 0 |

## Integrity and maintenance verification

The verification procedure checked required directories and guides; the literature index, identities, and referenced files; local Markdown navigation; exact preservation of the three original evidence records; and the protected-file manifest. Seven focused checks passed, including detection of an altered criterion, missing required directory, broken reference, unexpected public holdout entry, and an invalid evidence-manifest reference into holdout. A guarded run also confirmed that the checker did not open holdout contents. See the [verification record](2026-12-03-repository-checks.json). These are software-maintenance checks, not PDC scientific experiments.

The manifest records the starting commit and original evidence hashes. Hashes are useful for detecting accidental changes but are not a security boundary: a process that can alter the checker and manifest could bypass them. Researcher/evaluator credentials and execution environments are not separated by this change.

## Holdout and incomplete capabilities

This is a public repository. `evaluation/holdout/` contains only boundary documentation. Real holdout material must be external and inaccessible to research roles; no such store or isolated evaluator has been provisioned. The checker examines holdout entry names without reading their contents.

Lean/TLA+ artifacts, simulator, baseline implementations, candidate algorithms, and scientific evaluators remain unimplemented. Their directories are prepared and explicitly labeled. H1–H3 remain untested. Milestone 1 remains open.

## Continuation

The canonical loop reads the new SSOTs, literature index, hypotheses, and research-memory records before each iteration. New evidence goes to `literature/evidence/`, paper metadata to `literature/papers/`, and each run gets a dated memory record. Existing hourly and daily tasks should reference this protocol while retaining their schedules and cost constraints.

The next scientific task remains the prior literature plan: inspect the 2026 Carry/Find lead and relevant recent mobile/edge/cloud AI and execution-recovery work. Repository maintenance does not replace that objective.
