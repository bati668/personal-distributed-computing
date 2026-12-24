# RQ2 — Restate release artifact, licensing and fault-domain matching

Date: 2026-12-25 JST. Milestone ID: 1 (open). Starting revision: `06ccdafb198c361923058ab9698b278ae801f283`. Additional spending JPY 0. Targeted documentary/artifact inspection, not a PDC experiment.

## Search and incremental scope

Public queries on 2026-12-25: "Restate durable execution journal recovery"; "Restate server github license release durable steps idempotency external side effects"; "site:docs.restate.dev idempotency external system ctx.run crash versioning"; "ExoFlow github exactly once workflows artifact license". Select an obtainable application-level journal release for comparison with P075 Chiwawa and native checkpoints; not a systematic literature census. The pinned index has 279 distinct indexed works. No new paper: product documentation, code and release metadata have no applicable paper DOI, experimental sample or peer-review status. Prior [Restate streaming audit](2026-12-23-rq2-rq1-restate-streamed-output-boundary.md) did not pin a release or inspect licensing; [DBOS fencing audit](2026-12-20-rq2-dbos-checkpoint-fencing-boundary.md), [ExoFlow recovery](2026-12-11-p184-recovery-dependency-boundary.md), [durable execution papers](2026-12-03-durable-execution.md), [retry boundaries](2026-12-03-retry-and-edgevdi.md) and [P075 recent audit](2026-12-25-p075-chiwawa-p3-scheduling-and-socket-oracle.md) already establish the general recovery and effect boundaries. Increment here is release-level reproducibility metadata and explicit licensing/availability comparison, not a new claim that replay or idempotency is novel. Scoped filename inspection found the prior streaming review; no full historical text deduplication.

## Immutable release identity

[Restate v1.8.2 release](https://github.com/restatedev/restate/releases/tag/v1.8.2) published 2026-12-17T00:27:29Z, tag resolves to [9599f7b2e9efbdefb444ab40ff8bb73415f5af11](https://github.com/restatedev/restate/tree/9599f7b2e9efbdefb444ab40ff8bb73415f5af11). Main observed at 4db7345de632d900040059e4c9355e903093bd42 (2026-12-23 UTC); use the release rather than treating main as the release. [Cargo manifest](https://github.com/restatedev/restate/blob/9599f7b2e9efbdefb444ab40ff8bb73415f5af11/Cargo.toml) blob 0da19de549156f94d1345fe7d30cb5e766e7dd45, workspace v1.8.2, Rust 1.100.0, BUSL-1.1; toolchain file blob 63202c6f2e9c53a98e1b9263dc37968266db5f5b.

GitHub release API returned these asset digest metadata (not locally calculated):
- restate-server-x86_64-unknown-linux-musl.tar.xz: SHA-256 17faa54fd4f5af2dd7148af20aed12e6f45d4bd5ce5594c59c0aa58feb640b3a
- restate-server-aarch64-unknown-linux-musl.tar.xz: SHA-256 ceb4279ebe74ecc8a6d6f7a923c5d0f0cbc1d4eec61c96842b6a58715dc26019
- source.tar.gz: SHA-256 c8b7744e740441dc3846d5ddb2648ead352eb91e5fe9b468efd5cf46c9ea4492

Assets not downloaded, signatures, bytes and dependency closure not verified; no SDK version pinned, service implementation or runtime exercised. Native binaries for two ISAs are a distribution fact, not proof of cross-ISA journal portability, compatibility with Android/iOS, or recovery of arbitrary processes.

## License boundary

[Release LICENSE](https://github.com/restatedev/restate/blob/9599f7b2e9efbdefb444ab40ff8bb73415f5af11/LICENSE), blob 82a68338267bbde13cf9b0a04682778284ef3f35: Business Source License 1.1, non-production use allowed, additional grant permits internal deployments and licensee-authored services and certain abstraction-layer platforms, but excludes a managed service exposing Restate APIs for third-party deployment registration and invocation. Change date stated as four years after release; change license Apache-2.0. The license itself distinguishes BSL from open source. Do not classify the present server release as an unrestricted Apache/MIT OSS. A bounded local non-production comparator is plausible under the text, but PDC as a public marketplace for third-party execution would require an explicit license/architecture assessment; no commercial legal conclusion or adoption. Chiwawa root MIT and previously inspected DBOS root MIT are differently licensed alternatives, not complete dependency approvals. ExoFlow's existing AWS-oriented artifact reproduction is not authorized by the zero-cost rule.

## Matched fault domains (candidate interpretation, not protocol change)

Official mutable docs inspected 2026-12-25: [key concepts](https://docs.restate.dev/foundations/key-concepts), [request lifecycle](https://docs.restate.dev/guides/request-lifecycle), [Python durable steps](https://docs.restate.dev/develop/python/durable-steps), [Pydantic integration](https://pydantic.dev/docs/ai/capabilities/durable_execution/restate/). Handler restart replays completed journal entries; interruption before result recording can rerun a step even after an external effect (receiver cooperation needed). A single server's recovery depends on persistent disk; replicated-server progress requires a reachable majority. Current docs not proven identical to release v1.8.2. No vendor performance numbers imported.

A bounded future comparison may use an equivalent deterministic task with one externally observable, uniquely identified logical operation. Compare VM/runtime snapshots and application journaling with the same durable storage fault domain and destination preparation, not a VM whose only disk disappears against a journal arm whose remote store remains accessible. Suggested diagnostic cases (not adopted):
1. Executor disappears, independent store and compatible replacement remain reachable: measure total useful continuation time and bytes, including journal access, reconstruction and service deployment; not just payload sent from old executor.
2. Executor and its sole state copy disappear: explicitly record unavailable recovery unless an independently persisted copy exists. No success inferred from ability to restart an empty service.
3. External receiver commits, executor fails before result persistence: report logical effect count from receiver history, result correctness and physical retries; repeat with receiver-supported stable idempotency key and disclose its retention.
4. Journal/authority unreachable from carried device: report recoverable local work separately from authoritative completion. No majority or durable-store access assumed during a partition.

Keep the existing H3 M0–M2 public text fixture unchanged; this is a later optional H2 diagnostic. No selected scientific baseline or new numeric criterion. No experimental settings or measured timings exist for this review. Distinguish release metadata from verified binaries and successful builds. No scientific experiment, independent reproduction, new proof, candidate execution, major claim or promotion.
