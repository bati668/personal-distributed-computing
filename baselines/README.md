# Baseline implementations

Status: [remote_only.py](remote_only.py) is an implemented public infrastructure fixture. No substantive research comparator has been adopted, reproduced from a paper, or frozen for confirmatory evaluation.

The fixture completes one unfinished synthetic task in an online slot and makes no progress in an offline slot. It shares the [simulator](../simulator/README.md), inputs, task semantics, and resource assumptions with the exploratory policy. The source is original project code, not a reproduced Coda, Bayou, remote desktop, or offloading implementation. This intentionally simple reference exercises the evaluation pipeline; its performance cannot establish novelty or an advantage over relevant existing methods.

The human explicitly authorized the foundation implementation on 2026-12-03. Subsequent ordinary research must preserve this fixture and propose substantive comparator changes through the existing process.

This directory is read-only to research execution roles. Selecting or changing a substantive comparator requires the established human-controlled process. A literature reference is not an executable baseline.

For each future accepted comparator, record the source revision, license, environment, workload interface, configuration, correctness checks, and reproduction evidence. Use the same task semantics and comparable resources when assessing a candidate. Candidate proposals belong in [research memory](../research_memory/README.md), not silent edits to a comparator.
