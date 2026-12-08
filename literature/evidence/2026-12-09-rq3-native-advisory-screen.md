# RQ3 — Native dependency advisory screen

Date: 2026-12-09 JST. Milestone ID: 1 (open). Starting revision: cfae7c080c1d2f36248d3f7c77ddc59545e5d7bb. Additional spending: JPY 0. Routine static readiness review following [native wheel SBOM](2026-12-09-rq3-native-wheel-sbom.md); incidental RQ3 preparation while M1 is open, no milestone transition. No new scholarly papers, DOI or scientific experimental conditions applicable.

## Search, inputs and method

Input is the 42 exact crate/version pairs in the preceding evidence record, not the latest crate versions or a fresh wheel inspection. The recorded artifact is pycrdt 0.14.13 cp311-abi3 manylinux x86_64, wheel SHA-256 1a41d886d8e9e273f97028010daebaaffa04e630c2118b257bcc617cec3b9ac3. Retrieved the RustSec advisory-db main ref and recursive Git tree at [35cac1c5054654c38bccc4e77818412dd03f1f3d](https://github.com/RustSec/advisory-db/tree/35cac1c5054654c38bccc4e77818412dd03f1f3d) through the existing GitHub connection; tree returned 2,707 entries, truncated=false. Exact package-name filter over crates/<name>/*.md for the 42 names yielded 25 records across 12 names. Read all 25 fixed-commit records and manually compared stable version tuples to the patched/unaffected ranges; no cargo-audit or candidate execution. This is a bounded snapshot comparison, not a general semver implementation. Search queries for corroboration: "RustSec RUSTSEC-2026-0649 RUSTSEC-2026-0650 RUSTSEC-2026-0659 serde_json 1.0.157 December 2026"; "RustSec RUSTSEC-2026-0215 smallstr unmaintained"; "yrs 0.28.0 Cargo.toml serde_json smallstr dependency raw_value"; "SPDX license list Unicode-3.0 LLVM-exception Unlicense MIT". Access date 2026-12-09 JST.

## Results

| Crate and SBOM version | RustSec record IDs (prefix RUSTSEC-) | Version-range result |
|---|---|---|
| arc-swap 1.9.3 | 2020-0091 | patched range |
| crossbeam-utils 0.8.23 | 2022-0041 | patched range; also target-specific issue |
| dashmap 6.2.1 | 2022-0002 | patched range |
| event-listener 5.4.2 | 2026-0221 | patched range |
| futures-task 0.3.34 | 2020-0060, 2020-0061 | patched ranges |
| hashbrown 0.14.5 | 2024-0402 | unaffected range |
| lock_api 0.4.14 | 2020-0070 | patched range |
| once_cell 1.21.4 | 2019-0017 | patched range |
| pyo3 0.30.1 | 2020-0074, 2024-0378, 2024-0409, 2025-0020, 2026-0013, 2026-0176, 2026-0177 | patched ranges |
| serde_json 1.0.154 | 2026-0649, 2026-0650, 2026-0659 | three version matches, reachability unresolved |
| smallstr 0.3.1 | 2026-0215 | unmaintained informational warning, no patched version |
| smallvec 1.16.4 | 2018-0003, 2018-0018, 2019-0009, 2019-0012, 2021-0003 | patched ranges |

21 records exclude the inventoried version by patched/unaffected ranges; three vulnerability records match the version (two also verified on public advisory pages, one snapshot-only); one maintenance warning. 30 package names had no matching record in the pinned tree: async-lock, async-trait, cfg-if, event-listener-strategy, fastrand, heck, itoa, libc, memchr, parking, parking_lot_core, pin-project-lite, proc-macro2, pyo3-build-config, pyo3-ffi, pyo3-macros-backend, pyo3-macros, quote, rustversion, scopeguard, serde, serde_core, serde_derive, syn, target-lexicon, thiserror-impl, thiserror, unicode-ident, yrs, zmij. Absence of an entry is not evidence of safety. Reproduce by fetching the pinned tree and each matching file at the same ref, then comparing against the preserved SBOM version list. Exact path convention: crates/<crate>/RUSTSEC-<ID>.md.

### Newly identified version matches

- [RUSTSEC-2026-0649](https://rustsec.org/advisories/RUSTSEC-2026-0649.html): reported Dec 6, issued Dec 7, 2026; serde_json versions >=1.0.131 and below 1.0.157. RawValue deserialization from certain map/deserializer paths can accept invalid JSON fragments.
- [RUSTSEC-2026-0650](https://rustsec.org/advisories/RUSTSEC-2026-0650.html): reported Dec 6, issued Dec 7; >=1.0.29 and below 1.0.157. Stack exhaustion while parsing certain untrusted JSON with relevant RawValue support.
- [RUSTSEC-2026-0659 fixed snapshot](https://github.com/RustSec/advisory-db/blob/35cac1c5054654c38bccc4e77818412dd03f1f3d/crates/serde_json/RUSTSEC-2026-0659.md): dated Dec 6 in snapshot; >=1.0.105 and below 1.0.156, undefined behavior in direct typed map deserialization involving boolean keys and certain non-ASCII input. Public RustSec HTML was inaccessible during this review and its issuance status is not independently confirmed. Treat as snapshot evidence, not confirmed public-page publication.
- [RUSTSEC-2026-0215](https://rustsec.org/advisories/RUSTSEC-2026-0215): reported July 22, issued July 23, 2026; smallstr unmaintained, not a demonstrated vulnerability.

All three serde_json range matches are covered by a candidate update to >=1.0.157, subject to future resolution/build and audit. This is not an instruction to modify an upstream lockfile or proof of exposure. Actual feature activation, compiled linkage and untrusted input reachability for this wheel have not been determined. [RawValue documentation](https://docs.rs/serde_json/latest/serde_json/value/struct.RawValue.html) identifies its feature gate; [Yrs source](https://docs.rs/crate/yrs/latest/source/src/any.rs) returned 0.28.0 and shows JSON conversion, but does not establish these vulnerable paths. Exact-version manifest request on docs.rs was inaccessible. Do not infer exploitability or reproduce malicious inputs. Keep this binary on hold for experiment use; evaluate newer upstream artifacts or a locked source build only after governance and isolation requirements permit. An updated graph must be screened again. Do not silently substitute a baseline.

## License-text boundary

Reviewed SPDX reference texts for [MIT](https://spdx.org/licenses/MIT.html), [Apache-2.0](https://spdx.org/licenses/Apache-2.0.html), [Unlicense](https://spdx.org/licenses/Unlicense), [LLVM-exception](https://spdx.org/licenses/LLVM-exception.html), and [Unicode-3.0](https://spdx.org/licenses/Unicode-3.0.html). MIT requires retaining applicable copyright and permission notices; Apache-2.0 has license, modification and applicable NOTICE obligations; the LLVM exception is limited to stated circumstances, not a blanket removal of obligations; Unicode-3.0 has its own notice terms. Based on the previous SBOM, memchr declares Unlicense OR MIT, target-lexicon Apache-2.0 WITH LLVM-exception, unicode-ident (MIT OR Apache-2.0) AND Unicode-3.0. Preserve the distinction between OR choices, AND obligations and WITH exceptions. These are reference-text checks, not matching of every package's actual license files, legal clearance or license selection. No redistribution of binary or upstream source in this iteration.

## Limits and follow-up

Snapshot is only RustSec; no audit of OSV/GHSA coverage outside it, lock-only entries, native system libraries, Python/browser graph, or exploitability. No candidate installation or execution, no changes to protected paths or holdout access. Next: inspect a fixed upstream newer wheel or locked graph for corrected serde_json and determine feature reachability without execution; prepare fixture inventory and artifact-specific notices. No new scientific experiment, independent reproduction, validated hypothesis or novelty claim. No new paper; 167 screened distinct works remain indexed. Human decisions remain M1 exit, comparison protocol, license adoption and independent evaluation environment.
