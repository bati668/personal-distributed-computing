# RQ3 — Python relay dependency and advisory boundary

Date: 2026-12-09 JST. Milestone ID: 1 (open). Starting revision: e7210b047f0f00ff30a858b5656cfa5743bbaf61. Additional spending: JPY 0. Static technical screening, not experiment, dependency lock or adoption. Continues [store/transport screening](2026-12-08-rq3-durable-relay-recovery-probe.md).

## Scope and searches
Queries: "pycrdt 0.14.13 pypi dependencies anyio typing extensions rust wheel license"; "Hypercorn 0.18.0 h11 h2 wsproto hpack hyperframe priority Python security advisory"; "site:github.com/advisories anyio idna Python CVE 2026 idna 3.11"; "site:github.com/advisories hpack hyperframe wsproto priority Python CVE"; "site:github.com/advisories Rust yrs pycrdt vulnerability"; exact PyPI versions and upstream source tags. Accessed 2026-12-09. Include upstream manifests, published advisories and registry metadata. No new scholarly work, DOI or published experimental conditions applicable. Target CPython 3.13 Linux, asyncio, no extras. Justified incidental RQ3 readiness work while milestone 1 remains open; no advancement.

## Candidate version constraints (not a resolved lock)
Previously screened roots: pycrdt-websocket 0.16.6, pycrdt-store 0.1.5, sqlite-anyio 0.2.10, Hypercorn 0.18.0. Inspect the following exact releases:
- [pycrdt 0.14.13 manifest](https://github.com/y-crdt/pycrdt/blob/0.14.13/pyproject.toml), blob ed300fa6d773186775ae9f4b2ecc26bf5a462040: Python >=3.11, anyio >=4.14.0,<5; MIT classifier, native extension. [Registry](https://pypi.org/project/pycrdt/0.14.13/) lists cp311-abi3 manylinux x86_64 wheel.
- [AnyIO 4.16.0 manifest](https://github.com/agronholm/anyio/blob/4.16.0/pyproject.toml), blob 4503369b260133ea923cb11a35e2eef62d25034a: MIT; Python >=3.10; idna >=2.8, typing_extensions >=4.16.0 for Python <3.15, exceptiongroup only for Python <3.11. This is an important version-specific distinction: on CPython 3.13 typing_extensions is still required. No Trio extra. Candidate leaf versions [idna 3.20](https://pypi.org/project/idna/3.20/) and [typing_extensions 4.16.0](https://pypi.org/project/typing-extensions/4.16.0/) (PSF-2.0).
- [h2 4.4.1 manifest](https://github.com/python-hyper/h2/blob/v4.4.1/pyproject.toml), blob 9ea90beeb0d4b4ba61c50b988186e3eb3a46af43: MIT; Python >=3.10; hyperframe >=6.1,<7 and hpack >=4.2,<5. Candidate releases [hyperframe 6.1.0](https://pypi.org/project/hyperframe/6.1.0/) and [hpack 4.2.0](https://pypi.org/project/hpack/4.2.0/) both MIT.
- [wsproto 1.3.2 manifest](https://github.com/python-hyper/wsproto/blob/1.3.2/pyproject.toml), blob fa55bc567f97a3fe682a7ee73ecbb713ebe44e61: MIT, Python >=3.10; h11 >=0.16.0,<1. Candidate [h11 0.16.0](https://pypi.org/project/h11/0.16.0/) MIT and [priority 2.0.0](https://pypi.org/project/priority/2.0.0/) MIT (registry lists Python >=3.6.1, not proof of runtime support on 3.13).

The reviewed declared ranges admit these choices, giving 14 named Python distributions including four roots; this is a provisional graph, not a verified closure. Leaf metadata/markers, exact wheel METADATA, all hashes and licenses, JS/browser dependencies and actual interoperability are not fully verified. No resolver or package executed. No latest-version or safety claim.

## Advisory screening
| Advisory | Affected | Patched | Candidate |
|---|---|---|---|
| [CVE-2025-43859](https://github.com/advisories/GHSA-vqfr-h8mv-ghfj), 2025-04-24 | h11 <0.16.0 | 0.16.0 | 0.16.0 |
| [CVE-2025-57804](https://github.com/advisories/GHSA-847f-9342-265h), 2025-08-23 | h2 <4.3.0 | 4.3.0 | 4.4.1 |
| [CVE-2026-71554](https://github.com/advisories/GHSA-6hr6-w5qg-qmwg), 2026-08-03 | h2 <=4.4.0 | 4.4.1 | 4.4.1 |
| [CVE-2026-63374](https://github.com/advisories/GHSA-82r6-8w77-94w6), 2026-07-07 | anyio <4.14.2 | 4.14.2 | 4.16.0 |
| [CVE-2026-64847](https://github.com/advisories/GHSA-5p39-cfhj-2xmp), 2026-07-07 | anyio <4.14.2 | 4.14.2 | 4.16.0 |
| [CVE-2026-45409](https://github.com/advisories/GHSA-65pc-fj4g-8rjx), 2026-05-12 | idna <3.15 | 3.15 | 3.20 |

These ranges exclude the named candidate versions for the six specific advisories; no reproduction or exploit test. AnyIO [security index](https://github.com/agronholm/anyio/security) lists an additional process supplementary-group issue GHSA-3w57-8xmc-8v26; detail retrieval failed, affected range unresolved here. h2 4.4.0 also introduced API behavior changes per [upstream changelog](https://github.com/python-hyper/h2/blob/master/CHANGELOG.rst); compatibility with Hypercorn must be tested rather than assumed. PyPI lists no publishing attestations for h11 0.16.0 or h2 4.4.1. No complete advisory scan or security clearance.

## Native dependency barrier
[pycrdt Cargo.toml](https://github.com/y-crdt/pycrdt/blob/0.14.13/Cargo.toml), blob ff4b3a7bbd1063b69c7f539bdd96c5728facf50d: declares five direct Rust dependencies, including yrs 0.28.0 with sync and pyo3 0.30.1; these are version requirements, not evidence of exact linked crate versions. Cargo.lock retrieval at that release tag returned 404. Cannot establish the native wheel's complete dependency/license/advisory inventory from that manifest. Need the exact build lock or artifact-specific SBOM, wheel provenance, and linked component inventory before adoption. Do not infer a native dependency-free stack from Python metadata.

## Interpretation and next step
Separate network/library failure from the intended injected outage. Record exact transport versions, process termination cause, and expected document on recovery; dependency-induced failures are preserved and not counted as intended outage evidence. Before candidate execution require real sandbox preflight and a reviewed pinned artifact inventory; no remote provisioning. Full native and browser closure and independent environment remain open. A loopback-only local fixture can reduce exposure but cannot substitute for isolation or security screening. No scientific baseline or licensing adoption, no new paper, no H1-H3 change, no experiment.

Correction (same iteration, after initial commit): the provisional count is 14 (four roots plus ten other named distributions), not 13. No change to version choices or evidence status.
