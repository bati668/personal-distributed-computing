# P075 — Chiwawa upstream descriptor recovery and input boundary

Date: 2026-12-16 JST. Milestone ID: 1 (open). Starting PDC revision: `891321dedf07d205aa6c91c5259a2488ea85cef0`. Additional spending: JPY 0. Documentary source inspection, not experiment or comparator adoption.

## Search and provenance

Known-item queries: "Self-Hosted WebAssembly Runtime" "Nakata" Chiwawa 3778040 pdf; "Chiwawa WebAssembly Nakata Matsubara checkpoint restore github host state WASI". Existing [P075](../papers/p075-self-hosted-wasm-checkpoint-2025.md), [December 4 method record](2026-12-04-portable-runtime-checkpoints.md), [P071–P080 adjudication](2026-12-13-m1-relevance-adjudication-p071-p080.md) and [gap](../research_gaps/2026-12-04-portable-runtime-checkpoint-gaps.md) consulted. ACM DOI https://doi.org/10.1145/3774898.3778040 (2025) remains an existing work; arXiv:2611.27225 (2026) is its later manuscript, not a new work. ACM publisher page and arXiv HTML direct retrieval failed. No new PDF inspection, publisher-version equivalence or evidence-depth upgrade. Previously reported Xeon Silver 4208/Ubuntu 22.04.4/SQLite benchmark and timing results remain historical source evidence, not rerun.

The upstream project README explicitly links the paper: https://github.com/oss-fun/chiwawa . Public GitHub read access retrieved main SHA `8bf562b16908e19d2b3b13b2fa577534c0d5e547` and the following files at that exact revision:
- [Migration design](https://github.com/oss-fun/chiwawa/blob/8bf562b16908e19d2b3b13b2fa577534c0d5e547/doc/migration.md)
- [Socket design](https://github.com/oss-fun/chiwawa/blob/8bf562b16908e19d2b3b13b2fa577534c0d5e547/doc/sockets.md)
- [MIT license](https://github.com/oss-fun/chiwawa/blob/8bf562b16908e19d2b3b13b2fa577534c0d5e547/LICENSE)
- [Cargo manifest](https://github.com/oss-fun/chiwawa/blob/8bf562b16908e19d2b3b13b2fa577534c0d5e547/Cargo.toml)

Upstream revision is NOT identified as the 2025 experiment artifact. Commit date, implementation correspondence, dependency licenses, binary provenance, supported platform and build success remain unverified. No upstream code run or modified. Source documentation is evidence of documented intent/limits, not measured correctness.

## Incremental evidence

Earlier P075 review reports that the paper's mechanism did not cover OS-dependent socket/file state. The currently inspected upstream documentation describes a more extensive design: recording file-open arguments, offset, socket creation/options/address operations, and mapping guest descriptor numbers to newly acquired host descriptors. It specifies reopening files without truncation/exclusive-create, seeking to saved offsets, and opening sockets again. This is a stronger comparison lead than assuming no resource reconstruction; it is not evidence that those functions were present in the paper version.

The same document explicitly limits the reconstruction: file path and preopened-directory descriptor numbers must match; TCP is newly connected, accepted sockets are not restored, and host socket-buffer data is not preserved. Runtime-mutated Wasm tables are omitted. For certain blocked input calls, the saved instruction is replayed, timeouts restart, and input consumed during checkpoint writing may not be preserved. Output calls are handled differently: checkpoint waits for their return. No general exactly-once claim follows.

## Proposed, unexecuted control cases for H2

Compare identical guest module and destination resources under (A) unchanged file content/path, (B) changed content at the same path, (C) new TCP connection with pending input, (D) a guest with runtime table mutation. Use deterministic public fixtures and an external, read-only outcome oracle. Verify logical results against uninterrupted execution, distinguish an explicit rejection from silent semantic divergence, count destination preparation and reconnection/replay costs. For a blocked-input case, a controlled sender could deliver a uniquely labeled input at the checkpoint boundary; check for lost or repeated logical consumption. This is a proposal based on upstream-described boundaries, not a demonstrated defect, performance result, new numerical gate, or approved experimental protocol. Exact timing/control feasibility is unresolved.

A bounded PDC-specific representation may not be necessary if upstream mechanisms plus ordinary application-level recovery preserve equivalent task semantics at comparable total cost. The older gap remains relevant but must not characterize every current runtime as lacking all host-handle reconstruction.

## Status

No new paper, index change, new gap or hypothesis revision. No code, protected criteria, baseline, holdout access, scientific experiment, formal proof, independent reproduction, major claim or spending. Local git DNS failure prevents checkout/check_repository.py; bwrap, rustc, cargo and wasmtime not found on PATH in this run. No installation, fresh isolation preflight or bypass. License adoption and evaluation protocol remain human decisions.
