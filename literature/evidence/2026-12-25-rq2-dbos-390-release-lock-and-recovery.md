# RQ2 — DBOS Python 3.9.0 release, dependency lock and recovery boundary

Date: 2026-12-25 JST. Milestone ID: 1 (open). Starting revision: `88c5eb578f39da675004ac0583b0a0cd66437e31`. Additional spending JPY 0. Documentary release and dependency inspection, not an experiment or a comparator adoption.

## Search and incremental scope

Queries: "DBOS durable execution open source"; "DBOS transact python sqlite recovery workflow version idempotency docs"; "DBOS transact python GitHub releases MIT pyproject"; "site:docs.dbos.dev python SQLite limitations multiple processes DBOS recovery"; "site:docs.dbos.dev DBOS workflow recovery executor ID self hosted". Access date 2026-12-25. This is targeted artifact screening, not a systematic search census. The [Dec 20 DBOS fencing review](2026-12-20-rq2-dbos-checkpoint-fencing-boundary.md) already pinned source 685f5122431859a7440c8b77645224522d55deb8 and inspected ownership tests. Do not repeat its findings as new. The [Dec 25 Restate review](2026-12-25-rq2-restate-release-licensing-and-fault-domain.md) motivates a permissively licensed comparator. Increment: match the earlier DBOS source snapshot to an actual distribution, inspect its upstream lock and distinguish a local restart fixture from an actual host-loss comparison. No new paper, DOI not applicable to these software documents. Index unchanged: 279 works, no indexed title/record matching DBOS by name. Scoped filenames and directly relevant records inspected, not a full corpus text deduplication.

## Fixed release and provenance

[GitHub 3.9.0 release](https://github.com/dbos-inc/dbos-transact-py/releases/tag/3.9.0), published 2026-12-18T16:55:16Z; GitHub commits/3.9.0 resolves to [685f5122431859a7440c8b77645224522d55deb8](https://github.com/dbos-inc/dbos-transact-py/tree/685f5122431859a7440c8b77645224522d55deb8), identical to the previously inspected snapshot. [PyPI 3.9.0](https://pypi.org/project/dbos/3.9.0/) lists both artifacts uploaded Dec 18 and publish attestations linking the same source commit:
- dbos-3.9.0.tar.gz: SHA-256 134f6fceb7313a5a05c069451461613e6c0fde864307e45c6d401baefd419062.
- dbos-3.9.0-py3-none-any.whl: SHA-256 484b3865805372085fa4ad09f7816d88287b9de1817088e219c6337a7e7ee77e.

These are registry-reported metadata, not locally verified hashes or independently verified attestations. No downloads, installation, CI execution or signature checks. The universal wheel tag is for the top-level distribution only; it does not establish native dependency availability or smartphone execution.

## Dependency and licensing evidence

[Root MIT LICENSE](https://github.com/dbos-inc/dbos-transact-py/blob/685f5122431859a7440c8b77645224522d55deb8/LICENSE) blob fbfc96becbfce6026378db95a29dc68a6bfb3979. [Manifest](https://github.com/dbos-inc/dbos-transact-py/blob/685f5122431859a7440c8b77645224522d55deb8/pyproject.toml) blob 382a8ce75d3ace8d5f137c44cea5eb05d00a31f8 specifies Python >=3.10 and seven lower-bounded direct runtime dependencies. [PDM lock](https://github.com/dbos-inc/dbos-transact-py/blob/685f5122431859a7440c8b77645224522d55deb8/pdm.lock) blob 839c8eae4d8e507fa3c01968fbcb19f55311f708 was retrieved and inspected. Lock version 4.5.1, groups default/dev/otel, 89 package stanzas counted (not 89 distinct runtime packages). Selected default pins: PyYAML 6.0.3, python-dateutil 2.9.0.post0, croniter 6.2.4, psycopg and psycopg-binary 3.2.12, click 8.4.2, SQLAlchemy 2.0.50, typing-extensions 4.16.0, greenlet 3.2.4. The lock also includes aiosqlite 0.22.1 in dev, not a default dependency. Do not install the whole development group to run a synchronous fixture; first resolve the actual target and markers, exact Python/OS/ISA, artifact hashes, licenses and advisories. No manifest-lock consistency check using PDM, dependency closure audit, native wheel compatibility, or build attempted. Root MIT is not a transitive license approval.

## Recovery feasibility and scope

[Python guide](https://docs.dbos.dev/python/programming-guide) documents a default SQLite database and recommends Postgres for production. [Recovery docs](https://docs.dbos.dev/production/workflow-recovery) describe restarting with the same executor ID or manually recovering a stopped executor via recover_workflows without Conductor. Application version compatibility, deterministic workflow control flow, serializable values and reachable persistent state remain prerequisites ([architecture](https://docs.dbos.dev/architecture), [workflow tutorial](https://docs.dbos.dev/python/tutorials/workflow-tutorial)). Current documentation is mutable, not asserted to match every 3.9.0 implementation detail. The earlier same-process fencing test remains unexecuted.

Possible later diagnostic distinction, not protocol or baseline selection:
- Local process restart with a surviving SQLite file: tests checkpoint replay, not disappearance of the physical host; SQLite persistence on that host is not external custody.
- Borrowed host permanently lost, independent store reachable: a compatible replacement can attempt recovery using a surviving system DB. Disclose manual failure detection/coordination, deployment, credentials, and access costs. Compare to VM/runtime state with an equivalent surviving storage domain.
- Sole database copy lost with host or unreachable: cannot infer successful recovery. Distinguish a locally retained edit/result from externally accepted work; a DBOS library alone is not an offline replication protocol.
- A restart after a receiver effect but before checkpoint persistence may repeat the step; receiver-level idempotency remains separate, already documented on Dec 20.

A future deterministic CPU-only task with local simulated external receiver could avoid paid inference, but no new test case is added to the frozen H3 fixture. No execution, timing, effect size, proof, scientific validation, novelty assertion or independent reproduction. No commercial services started or adopted.
