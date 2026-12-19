# P182 — MyWebstrates conference-era source provenance

Date: 2026-12-20 JST. Milestone ID: 1 (open). Starting revision: 77e8ef7ed37bcb8aedd09c957d716a915e63b4c2. Additional spending JPY 0. Targeted existing-work evidence follow-up, not a new paper, adoption, experiment, or protocol change.

## Search and identity

Fresh searches: "MyWebstrates Webstrates as Local-first Software UIST 2024 artifact GitHub release commit DOI 10.1145/3654777.3676445 source code 2024"; "Webstrates MyWebstrates 2024 artifact github automerge package UIST release". Include author-linked source history around the documented conference date; exclude forks, duplicate versions and unrelated work. [Institutional record](https://pure.au.dk/portal/en/publications/mywebstrates-webstrates-as-local-first-software/) confirms peer-reviewed UIST 2024 contribution (October 13–16), DOI 10.1145/3654777.3676445; [author repository](https://github.com/Webstrates/MyWebstrates) confirms identity. No new paper/full-method review; historical P182 source review records demonstrations rather than controlled host-loss experiments, with no identified trial count, uncertainty or raw performance measurements. See [prior source review](2026-12-10-p182-local-first-browser-custody.md) and [current-artifact review](2026-12-20-p182-mywebstrates-artifact-pinning.md).

## Newly retrieved historical evidence

GitHub main history queries with until=2024-10-13T00:00:00Z and until=2024-10-16T23:59:59Z (UTC, not the conference's local clock) returned respectively eb9fd1e9e5d45d2ed8672c0268a98ab6f548a09d (2024-10-11 20:13:55 UTC) and 68b785119be6b5af0961711dc23f829ade13cfb5 (2024-10-15 11:49:49 UTC) as first entries. The latter message records a poster-link README update. These are identifiable conference-era main snapshots, not proof of the exact binaries or revision used in the published demonstrations. Releases query returned an empty array; tags query was rejected by connector, so tag absence is not established. No exhaustive archive search.

The [October 15 package manifest](https://github.com/Webstrates/MyWebstrates/blob/68b785119be6b5af0961711dc23f829ade13cfb5/package.json), blob 8d09b46ecf3e94061daf331ef93f1ba92730033c, differs materially from the current-source manifest previously inspected at 6eb4c8144a5517622904b9ae1adb8b73eb48f941:

| Dependency | Oct 15 2024 declaration | Previously inspected current declaration |
|---|---|---|
| Automerge | ^2.2.2 | ^3.2.2 |
| Automerge Repo | ^2.0.0-alpha.11 | ^2.5.1 |
| Vite | ^4.4.9 | ^7.3.1 |
| Vitest | ^1.1.1 | ^4.0.17 |

Historical Git dependency jsonml-tools is not commit-pinned. The three queried root lockfile paths (package-lock.json, yarn.lock, pnpm-lock.yaml) returned 404 at the October 15 revision; .gitignore explicitly ignores /yarn.lock. Root LICENSE is MIT, same blob 5478cec21aae13fd4072f5752f485926eca77ec1 as the current-source review. No installed version, full dependency graph, transitive licensing/advisory clearance or reproducible bundle established.

The [October 11 commit](https://github.com/Webstrates/MyWebstrates/commit/eb9fd1e9e5d45d2ed8672c0268a98ab6f548a09d) is explicitly titled as an offline frontpage fix. Retrieved patch changes only service-worker.js: cache identifier v254 to v654, adds automerge_wasm_bg2.wasm to precache list, and handles root-origin slash by returning cached /index.html. This is direct historical evidence that routing and runtime asset availability were implementation concerns even around publication. It is not an independently reproduced failure or fix, nor evidence that all document dependencies are cached. The historical commit does not establish publication-experiment provenance.

## Research consequence

For RQ3 comparator provenance, distinguish conference-era source reconstruction from evaluation of a modern fixed implementation; do not mix source or dependency versions within the already proposed fixed-version H3 fixture. Retain the existing task semantics and M0–M2; root-route/asset behavior is an apparatus concern, not an extra trial cell or acceptance gate. No comparator selected. If ordinary local-first meets equivalent recoverable continuation at comparable cost, novelty remains challenged. No scientific experiment, independent reproduction, formal proof, or novel claim. No new literature identity or index update. Full build/dependency/asset provenance and exact paper-era execution environment remain unknown.
