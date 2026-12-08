# RQ3 — Native feature and remediation boundary

Date: 2026-12-09 JST. Milestone ID: 1 (open). Starting revision: 90249dcb1b4576bb9d832cb180aa00f2bc9ccd5b. Additional spending: JPY 0. Incidental RQ3 readiness, not a milestone transition, scientific experiment, or comparator adoption. Follow-up to [native advisory screen](2026-12-09-rq3-native-advisory-screen.md) and [wheel inventory](2026-12-09-rq3-native-wheel-sbom.md).

## Search and evidence depth

Queries: "pycrdt PyPI latest release December 2026 pycrdt 0.14.13 serde_json 1.0.157"; "RustSec serde_json 1.0.157 RawValue advisories December 2026"; "yrs 0.28.0 serde_json Cargo.toml raw_value pycrdt source Any from_json"; "site:doc.rust-lang.org cargo features feature unification cargo tree -e features reverse dependency". Access 2026-12-09 JST. Reviewed first-party registry, release listings (five entries per repository), exact-tag manifests and selected source functions, and official Cargo documentation. No scholarly work, DOI, or experimental conditions applicable. No new artifact downloaded or candidate run.

## Release availability and remediation

[PyPI](https://pypi.org/project/pycrdt/) (page retrieved this iteration) and [pycrdt GitHub releases](https://github.com/y-crdt/pycrdt/releases) both identify 0.14.13, published 2026-11-02, as the latest release in the inspected records. No newer upstream pycrdt distribution containing the December fix was identified. This is a bounded search of release channels, not proof no unpublished patch or other artifact exists. [Yrs releases](https://github.com/y-crdt/y-crdt/releases) show v0.28.2 dated 2026-11-19, also before the fix. [serde_json v1.0.157](https://github.com/serde-rs/json/releases/tag/v1.0.157) published 2026-12-07 03:10:21 UTC; the two public [0649](https://rustsec.org/advisories/RUSTSEC-2026-0649.html) and [0650](https://rustsec.org/advisories/RUSTSEC-2026-0650.html) records both identify >=1.0.157 as patched. The third advisory from the prior pinned snapshot remains snapshot-only here; no new public corroboration.

| Source inspected | Declaration relevant to serde_json |
|---|---|
| [pycrdt release commit Cargo.toml](https://github.com/y-crdt/pycrdt/blob/8d653f61ab90dc49b216768f1f880761cfcb5db7/Cargo.toml) | serde_json = "1.0.154"; yrs = "0.28.0" with sync |
| [Yrs v0.28.0 manifest](https://github.com/y-crdt/y-crdt/blob/v0.28.0/yrs/Cargo.toml) | serde_json = "1.0"; Yrs defaults empty |
| [Yrs v0.28.2 manifest](https://github.com/y-crdt/y-crdt/blob/v0.28.2/yrs/Cargo.toml) | same serde_json declaration; no explicit raw_value |
| [serde_json v1.0.154 manifest](https://github.com/serde-rs/json/blob/v1.0.154/Cargo.toml) and [v1.0.157 manifest](https://github.com/serde-rs/json/blob/v1.0.157/Cargo.toml) | default = std; raw_value is optional; normal dependency declarations and rust-version 1.71 unchanged in these manifests |

Under ordinary Cargo caret semantics, 1.0.157 is within both directly observed version requirements, so a source rebuild with a deliberately resolved locked graph is a plausible remediation candidate without a manifest constraint change. This is not a resolved graph, successful build, or permission to substitute a baseline. Existing wheel remains 1.0.154 by the prior artifact inspection. Updating Python dependencies alone cannot patch that embedded Rust component.

## Feature and source-level reachability

Neither inspected direct manifest requests raw_value explicitly, and serde_json defaults do not activate it. In [v1.0.154 value/de.rs](https://github.com/serde-rs/json/blob/v1.0.154/src/value/de.rs#L131-L135), the RawValue-specific recursive conversion is feature-gated. [Cargo feature unification](https://doc.rust-lang.org/cargo/reference/features.html#feature-unification) means that absence in two manifests is not proof of the effective feature set of the released wheel.

Selected call sites were inspected, not a whole-program reachability proof:
- [pycrdt type_conversions.rs](https://github.com/y-crdt/pycrdt/blob/8d653f61ab90dc49b216768f1f880761cfcb5db7/src/type_conversions.rs#L354-L357) converts a serde_json Value into Yrs Any through serialized text.
- [Yrs Any](https://github.com/y-crdt/y-crdt/blob/v0.28.0/yrs/src/any.rs#L204-L205) parses JSON via serde_json::from_str; the return type is Any, not evidence of a call to the specific advisory's affected Value path.
- [pycrdt sticky_index.rs](https://github.com/y-crdt/pycrdt/blob/8d653f61ab90dc49b216768f1f880761cfcb5db7/src/sticky_index.rs#L30) deserializes a typed sticky-index value. [doc.rs](https://github.com/y-crdt/pycrdt/blob/8d653f61ab90dc49b216768f1f880761cfcb5db7/src/doc.rs#L207-L212) decodes binary updates and applies them; this alone does not establish a JSON parsing path from an incoming update.

Conclusion: declared feature evidence narrows the question but actual release compile flags, complete normal/build feature graph, native linkage and untrusted-input reachability remain unknown. No exploitability or non-exploitability conclusion; no malicious test input generated or executed. Keep the wheel on hold. A future authorized build should preserve the exact source, toolchain, target, lock, resolved feature report (Cargo tree with inverse serde_json feature view), build logs, wheel hash/SBOM and notices; compare the rebuilt graph to the original and rescreen it. [Cargo tree](https://doc.rust-lang.org/cargo/commands/cargo-tree.html) is an inspection aid, not a guaranteed exact compilation record. No Cargo invocation, build, install or new CI job was performed.

## Next bounded work

The immediate research bottleneck is now the experimental protocol and local isolation, not repeatedly searching for the same patch. Prepare a public, non-holdout fixture inventory and correctness oracle (separate local edit, durable recovery, external acceptance), resource accounting and cold/warm reconnect controls; defer further dependency monitoring until an artifact or approved build environment changes. No new scientific experiment, validated hypothesis, independent reproduction, or novelty claim. No new paper; cumulative 167 screened distinct works. Human decisions: M1 exit, comparator/protocol and license adoption, independent evaluation environment.
