# RQ3 — Native wheel provenance and embedded SBOM

Date: 2026-12-09 JST. Milestone ID: 1 (open). Starting revision: 52525e51bb2dc0f59d35c381095a8b35e08b72ef. Additional spending: JPY 0. Static artifact inspection, not a scientific experiment or adoption. Follow-up to [dependency boundary](2026-12-09-rq3-dependency-advisory-boundary.md); incidental RQ3 readiness while M1 remains open, without moving milestones.

## Search and primary sources

Queries: "maturin sdist Cargo.lock included --locked cargo build wheel SBOM maturin documentation"; "PyPI digital attestations provenance publish attestation does not include build dependencies PEP 740"; exact pycrdt release, workflow and artifact identifiers. Accessed 2026-12-09. Include upstream source, published registry metadata, actual upstream build run and original archive; no scholarly work, DOI or scientific experimental conditions applicable.

- [Release registry](https://pypi.org/project/pycrdt/0.14.13/), released 2026-11-02, identifies publishing commit [8d653f61](https://github.com/y-crdt/pycrdt/tree/8d653f61ab90dc49b216768f1f880761cfcb5db7) and PyPI Publish attestation for the target wheel. [PyPI provenance documentation](https://docs.pypi.org/using-pypi/package-security/provenance/) distinguishes publish identity from build provenance. No independent cryptographic attestation verification here.
- [Fixed publish workflow](https://github.com/y-crdt/pycrdt/blob/8d653f61ab90dc49b216768f1f880761cfcb5db7/.github/workflows/publish.yml), blob 16adc0cbbe6ed2640c0aa3b7c6b5d71fe3c217c2: builds sdist, CPython abi3 and PyPy wheels separately; stable Rust, version-tagged actions, manylinux auto; no explicit --locked in these commands. [Fixed .gitignore](https://github.com/y-crdt/pycrdt/blob/8d653f61ab90dc49b216768f1f880761cfcb5db7/.gitignore) excludes Cargo.lock, which is not available in the Git tree. Root license MIT; transitive obligations are separate.
- [Upstream run 41433538942](https://github.com/y-crdt/pycrdt/actions/runs/41433538942), created 2026-11-02 11:02:18 UTC, head matches release commit, completed successfully. [Linux build job](https://github.com/y-crdt/pycrdt/actions/runs/41433538942/job/125237729964) reports success, including wheel tests; job logs show maturin 1.16.0 and rustc 1.99.1. [CPython 3.13 ABI test job](https://github.com/y-crdt/pycrdt/actions/runs/41433538942/job/125239012025) reports successful ABI audit, installation and test. These are upstream results, not tests executed by PDC; no Yjs network or full relay compatibility established. [Maturin SBOM documentation](https://www.maturin.rs/sbom) explains embedded CycloneDX files.

## Actual artifact inspection

Retrieved the existing public run artifact wheels-linux-x86_64, ID 13135247942, via the GitHub connector; transferred its ZIP to local container. No new workflow or cloud compute started. Read archives as data with Python 3.13.5 standard-library zipfile, tarfile, hashlib, tomllib, json, csv and base64; no archive member executed, imported, installed or extracted to an executable location. Host x86_64, glibc 2.41. This is static analysis, not a candidate run.

| Item | Observed SHA-256 | Evidence |
|---|---|---|
| Artifact ZIP, 2340746 bytes | 2c8e8b4fc2d498dbd671c8c1e4ca42a3d94a17d826c90024a3fec30cdab2f761 | matches GitHub artifact metadata |
| pycrdt-0.14.13-cp311-abi3-manylinux2014_x86_64.manylinux_2_17_x86_64.whl | 1a41d886d8e9e273f97028010daebaaffa04e630c2118b257bcc617cec3b9ac3 | matches PyPI |
| pycrdt-0.14.13.tar.gz | cbed47427bf9d6f9dd77763749354a7d991f55581d6b917f2823c03095d55988 | matches PyPI |
| sdist Cargo.lock | 151e762fcc5ead785c82e069f1b5ecce752a8ae56f5f82309691110da9a1a867 | 55 packages including root; 54 checksum fields |
| wheel pycrdt-0.14.13.dist-info/sboms/pycrdt.cyclonedx.json | 2dc54149a9292d4c259bc6180462bb127217c738dc8b29d1c8bdb820c9119e30 | CycloneDX 1.5, root pycrdt 0.14.13, cargo-cyclonedx 0.5.9 |

The 42 SBOM component (name, version) pairs are all in the 55-entry sdist lock; no SBOM-only pair. The 13 lock-only pairs are pycrdt 0.14.13 (root), bitflags 2.13.2, bumpalo 3.20.3, getrandom 0.4.3, js-sys 0.3.107, portable-atomic 1.15.0, r-efi 6.0.0, redox_syscall 0.5.18, wasm-bindgen 0.2.130, wasm-bindgen-macro 0.2.130, wasm-bindgen-macro-support 0.2.130, wasm-bindgen-shared 0.2.130, windows-link 0.2.1. Target/feature/build graph differences are plausible; exact reason for each exclusion not established. Do not equate SBOM membership with code linked into the shared object.

SBOM pairs:
arc-swap 1.9.3; async-lock 3.4.2; async-trait 0.1.92; cfg-if 1.0.5; crossbeam-utils 0.8.23; dashmap 6.2.1; event-listener-strategy 0.5.4; event-listener 5.4.2; fastrand 2.5.0; futures-task 0.3.34; hashbrown 0.14.5; heck 0.5.0; itoa 1.0.18; libc 0.2.191; lock_api 0.4.14; memchr 2.8.3; once_cell 1.21.4; parking 2.2.1; parking_lot_core 0.9.12; pin-project-lite 0.2.17; proc-macro2 1.0.107; pyo3-build-config 0.30.1; pyo3-ffi 0.30.1; pyo3-macros-backend 0.30.1; pyo3-macros 0.30.1; pyo3 0.30.1; quote 1.0.47; rustversion 1.0.23; scopeguard 1.2.0; serde 1.0.229; serde_core 1.0.229; serde_derive 1.0.229; serde_json 1.0.154; smallstr 0.3.1; smallvec 1.16.4; syn 3.0.9; target-lexicon 0.13.5; thiserror-impl 2.0.21; thiserror 2.0.21; unicode-ident 1.0.27; yrs 0.28.0; zmij 1.0.23.

Declared license expressions: 36 MIT/Apache-2.0 alternatives (30 MIT first, six Apache first), three MIT, one Unlicense OR MIT (memchr), one Apache-2.0 WITH LLVM-exception (target-lexicon), one (MIT OR Apache-2.0) AND Unicode-3.0 (unicode-ident). These are SBOM declarations, not license-text review or legal approval.

Wheel RECORD: 25 rows, 24 hashed rows all hash and length checks matched; no unlisted ZIP members, RECORD itself unhashed as expected. METADATA: version 0.14.13, Python >=3.11, AnyIO >=4.14.0,<5.0.0. WHEEL generator maturin 1.16.0, non-pure, cp311-abi3 manylinux2014 and manylinux_2_17 x86_64 tags. The embedded native graph is now identifiable for screening, resolving the previous missing-lock/SBOM obstacle for this exact artifact only.

## Boundaries and next step

No binary-level linkage inventory, reproducible source rebuild, independent signature verification, crate advisory screening, or full license review. The workflow uses moving version tags and stable toolchain; matching digests do not show bit-reproducible builds. Artifact expiry may affect future retrieval; PyPI release hashes provide alternative immutable identity. The ZIP was not added to the repository. To repeat, retrieve exact archive ID or PyPI distributions, verify hashes, open with standard-library archive readers, parse lock and SBOM, compare sets, check RECORD digest/size without executing contents. The next bounded step is screening this concrete 42-component graph and browser fixture inventory; do not execute without actual sandbox preflight, and do not treat upstream CI as independent PDC reproduction. No new papers; no H1-H3 changes; no experiment.
