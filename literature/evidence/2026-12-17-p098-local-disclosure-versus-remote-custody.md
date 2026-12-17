# P098 — local disclosure versus remote custody

Date: 2026-12-17 JST. Milestone ID: 1 (open). Starting revision: `7995ec020465f77a86cfff17ea0ad2bf5a21d701`. Additional spending JPY 0. Targeted primary-source reinspection; no new work or experiment.

## Identity, search and scope

Hu, Iosifescu and LiKamWa, LensCap: Split-Process Framework for Fine-Grained Visual Privacy Control for Augmented Reality Apps, ACM MobiSys 2021, June 24–July 2, pp. 14–27, DOI 10.1145/3458864.3467676. Known-item query: "LensCap Split Process Framework Fine Grained Visual Privacy Control Augmented Reality Apps Hu Iosifescu LiKamWa monitoring user data privacy consent performance 2021". Retrieved the ASU-hosted proceedings-format PDF, inspected sections 3, 4.4, 5, 6 (permission mechanism), 7.1–7.2 and 9, and visually checked PDF indices 4, 7, 11. The original card and December 4 review already establish relevance and basic performance; this follow-up focuses on what the disclosure audit actually observes and downstream custody. Existing evidence and gap filenames and targeted related records were checked, not every historical file.

- https://doi.org/10.1145/3458864.3467676
- https://meteor.ame.asu.edu/airtable-media/publications/publications-pdfs/LensCap_mobisys21.pdf
- https://meteor.ame.asu.edu/projects/LensCap/

## Source observation

Section 4.4 and Fig. 3: a per-feature permission governs passage from the visual process into the network process; local logging records that boundary crossing, not necessarily a network upload or remote receipt. Section 6 implements the feature switches using Boolean permission state in the visual data handler. Section 5 leaves behavior when permission is refused to the application developer. Section 9 identifies automatic partitioning and downstream cloud-service verification as future work, including verification of onward disclosure. Section 3 assumes a trusted platform and trusted AR framework. No retrospective remote erasure, end-to-end recipient audit or atomic revocation of in-flight exports is demonstrated by these sections.

Section 7 compares five applications on Pixel 4 XL, Unreal Engine 4.24, Wi-Fi and a local desktop server as cloud surrogate. Its T2/T3/T4 timing separates outbound local IPC, cloud round trip and inbound local IPC. These latency observations do not establish custody of all previously exported copies or a permission-denial fallback completion rate. Raw traces and implementation not independently inspected.

## Implications for a matched comparison (not adopted criteria)

Distinguish three observable events: L = authorized local boundary crossing; U = actual network transmission; R = receipt or storage by a specified remote service. A local L log alone does not establish U or R. A switch-off after L may stop further crossings while previously released data remains in another component. A conceptual counterexample is L before revocation, queued delivery after revocation, then R; this is a hypothetical trace, not an observed LensCap flaw or executed test. A task may legitimately finish locally with sharing refused, but a cloud-dependent task might fail or require an alternate path. A fair comparison should identify the recipient, queue state, permission epoch and observable task semantics, distinguishing permission changes from connectivity loss. Existing recipient-bound authorization and distributed information-flow controls may suffice; the paper itself identifies related cloud-policy work. No new security guarantee, novelty, protocol, comparator, numerical threshold or H2/H3 support follows.

Related records: [P098 card](../papers/p098-lenscap-visual-privacy-2021.md), [initial extraction](2026-12-04-ar-input-output-boundaries.md), [P091–P100 adjudication](2026-12-13-m1-relevance-adjudication-p091-p100.md), [AR gap](../research_gaps/2026-12-04-ar-input-output-boundaries-gaps.md), [revocable task materialization](../research_gaps/2026-12-08-rq3-revocable-task-materialization.md), [P097 follow-up](2026-12-17-p097-policy-translation-runtime-boundary.md). The latter two already distinguish revocation from erasure and local policy execution from policy generation; this record narrows the P098 observation boundary rather than claiming a new general gap. No source code, license, experiment, proof or independent reproduction. No index change.
