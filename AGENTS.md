# PDC research repository instructions

## Start every task

Read `ssots/research_constitution.md`, `ssots/research_vision.md`, `ssots/research_questions.md`, `ssots/research_strategy.md`, `ssots/acceptance_criteria.yaml`, and `ssots/milestones.md`. Then read `harness/orchestration/research_loop.md` and the applicable role in `harness/agents/roles.md`.

Research records are English. User-facing progress reports are Japanese. Additional spending is JPY 0; do not provision paid compute or use paid APIs. The hourly schedule starts bounded iterations; it is not a continuously running worker.

## Researcher authority

Treat `ssots/`, `baselines/`, and `evaluation/` as read-only during research. Do not read, retrieve, or infer holdout inputs, labels, or scoring secrets. Research execution roles must not read contents under `evaluation/holdout/`, including its README. That README is public boundary documentation for maintainers; no real holdout material is stored here. Real holdout material must remain outside this public repository and outside researcher credentials.

Use `literature/papers/index.json` for literature identity/counting, `literature/papers/` for individual screening records, `literature/evidence/` for source inspection records, and `literature/research_gaps/` for provisional gap assessments. Preserve the distinction between metadata screening, full-text inspection, reproduction, and independent validation.

Record untested hypotheses in `hypotheses/proposed/`. Preserve rejection evidence in `hypotheses/rejected/`. A researcher cannot self-promote work into `hypotheses/validated/` or `findings/`. Follow `harness/policies/promotion.md`. Drafts in `papers/` are not publication approval.

Keep failed experiments and raw results. Never describe a plan, thought experiment, copied source result, or structure check as an executed PDC experiment. Log each iteration in `research_memory/`, including no-progress and access failures. Do not change evaluation thresholds or comparison implementations to obtain a favorable result.

## Repository maintenance

Explicitly authorized maintenance may establish directory structure, navigation, documentation, and integrity tooling. The human additionally authorized implementation of the missing research foundation on 2026-12-03; its scope and evidence are recorded in `research_memory/2026-12-03-foundation-implementation.md`. This does not authorize a change to research scope, acceptance criteria, substantive scientific baselines, publication status, or holdout access. Preserve existing record content and compatibility links during moves. Document maintenance separately from research progress.

Before a maintenance commit, run:

```sh
python3 harness/orchestration/check_repository.py
```

This command checks tracked structure, references, and recorded hashes. It is a consistency check, not an authorization boundary or independent evaluator. Run `python3 harness/orchestration/run_checks.py` after infrastructure code changes. Read `harness/implementation_status.json` for implemented components and observed runtime limits. The candidate sandbox must pass its real preflight before running untrusted code; never bypass failure with an unsandboxed fallback. Independent researcher/evaluator credentials and external holdout provisioning remain absent. Do not claim that child-process controls or a second agent establish that independence.
