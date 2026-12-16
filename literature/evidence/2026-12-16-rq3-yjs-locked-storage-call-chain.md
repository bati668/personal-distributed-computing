# RQ3 — Yjs locked dependency provenance and storage call chain

Date: 2026-12-16 JST. Milestone ID: 1 (open). Starting revision: dad43e49d95573864de16b142ff2ac5cbd1192f0. Additional spending: JPY 0. Static source and manifest inspection, not an experiment.

## Purpose and search

Follow up the [December 7 Yjs browser review](2026-12-07-rq3-yjs-browser-coverage.md), [observer interference review](2026-12-12-rq3-indexeddb-observer-interference.md), [minimal fixed-version handoff](2026-12-10-rq3-minimal-fixed-version-handoff.md) and previous [Coda artifact review](2026-12-16-p209-coda-artifact-feasibility.md). Prior work already identified the adapter revision and its initial-load semantics. The incremental work here is resolving the original lock's runtime dependency source revisions and comparing the actual IndexedDB helper call chain with a second explicitly identified compatible source-version combination. This does not add a fixture condition or select a new baseline.

Targeted web queries on 2026-12-16: "github yjs y-indexeddb v9.0.12 source storeUpdate transaction oncomplete synced Yjs MIT"; "github yjs yjs v13.6.27 release LICENSE package.json y-indexeddb lib0 IndexedDB"; "Yjs y-indexeddb persistence crash durability transaction completion API indexedDB MDN". Followed by direct GitHub commit resolution and pinned file retrieval. Include upstream manifests, licenses, source and official API specification relevant to the existing comparator; exclude documentation as additional paper identities. Search totals/exclusion ledger unavailable. P016 DOI 10.1145/3359591.3359737 remains an existing paper; no new DOI or paper. No PDF analyzed.

## Historical lock and source identities

The [adapter lockfile](https://github.com/yjs/y-indexeddb/blob/6084e843e59a11b0e29414d305929f77eeedc7f0/package-lock.json) blob 51a6bb4340ea3c262a999400fe272fc1eba07fde (lockfileVersion 3) resolves the following three packages, with registry URLs and SHA-512 integrity fields. Yjs is a development resolution of the adapter's peer dependency. The original adapter source and its declared non-development dependency/peer chain have now been checked at these revisions:

| Package | Version | Source commit (tag resolved) | Manifest / license |
|---|---|---|---|
| y-indexeddb | 9.0.12 | [6084e843e59a11b0e29414d305929f77eeedc7f0](https://github.com/yjs/y-indexeddb/tree/6084e843e59a11b0e29414d305929f77eeedc7f0) | eb42614b9531de995294944c54b01a38efc659b6 / c8c5c6da79fb2b2494dfd994a2d4b0631c3314ae |
| yjs | 13.6.1 | [2e9a648d081990fcd74f18f662a2ce416d078a76](https://github.com/yjs/yjs/tree/2e9a648d081990fcd74f18f662a2ce416d078a76) | 3919dcda600df3ee2d7c3bc35b186d0d3e3f4c51 / c8c5c6da79fb2b2494dfd994a2d4b0631c3314ae |
| lib0 | 0.2.74 | [aad999cf2cd57549734e6846667879af888f7fe9](https://github.com/dmonad/lib0/tree/aad999cf2cd57549734e6846667879af888f7fe9) | 5131823a3e4fb117a38d2350830789fa22b55eea / ac0e51dad333d7ac570176d537ff7f61a5e5e174 |
| isomorphic.js | 0.2.5 | [148de7725571bc66431d4ef16160d21a207e048c](https://github.com/dmonad/isomorphic.js/tree/148de7725571bc66431d4ef16160d21a207e048c) | a4faf445395cb89df7d26bcb4d72e2099efa2c83 / fa92d450a2e1147a3da889049e84311e910c7ccc |

All four pinned LICENSE files identify MIT. This is a source-level check of the declared runtime chain for this particular lock, not clearance of a browser application or toolchain, packaged tarballs, bundled code, notices or security advisories. No package bytes downloaded, integrity fields recomputed, or software installed. The adapter and Yjs declare Node >=16 and npm >=8; lib0 >=14. The observed local executable paths alone do not establish compatibility or browser execution.

For a second version-specific source inspection, resolve [Yjs 13.6.27](https://github.com/yjs/yjs/tree/987c9ebb5ad0a2a89a0230f3a0c6b31f095d5f2d) and [lib0 0.2.99](https://github.com/dmonad/lib0/tree/b895c1d7540a5b1a9f7fffcce20f709e771c79e4). Their pinned manifests declare lib0 ^0.2.99 and isomorphic.js ^0.2.4 respectively, and MIT licenses were read. These are compatible declared version ranges with adapter 9.0.12, not an observed installed combination or a newly selected lock. The earlier lock is not silently replaced. No claim that either historical version is current, secure or suitable for production.

## New dependency-level evidence

The pinned [adapter source](https://github.com/yjs/y-indexeddb/blob/6084e843e59a11b0e29414d305929f77eeedc7f0/src/y-indexeddb.js) blob 07f4fbb6da0b0b0621b5696370aabf230f7293a8 has _storeUpdate issue idb.addAutoKey without exposing a per-edit completion acknowledgment. synced/whenSynced describes initial loading. The two pinned helper implementations explain why even exposing the request Promise alone is insufficient:

- [lib0 0.2.74 indexeddb.js](https://github.com/dmonad/lib0/blob/aad999cf2cd57549734e6846667879af888f7fe9/indexeddb.js#L20-L129), blob 0b5e327e72ee4cde95650242f308a34dd223cf24: rtop lines 20–25 resolves on request.onsuccess; transact lines 78–81 calls db.transaction(stores, access) without durability options; addAutoKey lines 128–129 wraps store.add in rtop.
- [lib0 0.2.99 indexeddb.js](https://github.com/dmonad/lib0/blob/b895c1d7540a5b1a9f7fffcce20f709e771c79e4/indexeddb.js#L20-L126), blob a2288686738857b3b3ea160d577fddc86bfb9d7b: same relevant call semantics at lines 20–25, 75–78, 125–126. This is a scoped comparison, not a full semantic diff.
- [W3C IndexedDB 3.0 working draft, 2026-10-30](https://www.w3.org/TR/2026/WD-IndexedDB-3-20261030/), sections 2.7, 2.8 and transaction commit/abort: request success is distinct from transaction completion; omitted durability options use default, not an explicit strict hint. [MDN durability reference](https://developer.mozilla.org/en-US/docs/Web/API/IDBTransaction/durability) corroborates the distinction. Neither a commit callback nor a strict hint proves survival of destruction of the only storage device.

For the existing unexecuted public fixture, distinguish (1) in-memory edit, (2) request success, (3) transaction completion, (4) exact content recovered in the carried profile after the effective cut. These observables are not interchangeable. A forced abort may illustrate request success followed by rollback, but no such execution was performed here. An instrumented version must not be presented as unmodified upstream behavior, and observation must not alter ordering silently. Do not add receipt-conditioned cuts to the primary M0–M2 cells or exclude failed departures based on a later C commit. The strong ordinary local-first comparator remains capable in principle of satisfying the bounded workload if required assets and data arrive; no new PDC contribution or upstream defect established.

## Execution and limits

No app or candidate execution, new experiment, independent reproduction, proof, license approval or package installation. No new papers. Local git ls-remote failed DNS (exit 128); /mnt/data empty, Node/npm/Chromium and Python present, bwrap not on PATH. No checkout or repository checker execution; run_checks not applicable to documentation only. Prior actual isolation failure not retested. Preserve current human decision dependencies and fixed fixture. No protected-root edits, holdout read, cloud startup, or paid API. No full historical duplicate or hash audit.
