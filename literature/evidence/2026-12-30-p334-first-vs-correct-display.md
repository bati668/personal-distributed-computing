# P334 — First response versus correct response in speculative remote display

Date: 2026-12-30 JST. Milestone ID: 1 (open). Start: 6d0d12382d6f675be195a6b886c6a6ac67db71a6. JPY 0.

## Search and screening
Queries: `remote desktop latency hiding speculation`; `Vankeirsbilck network latency hiding thin client systems server centric speculative display updating DOI`. Targeted search, not a comprehensive retrieval denominator. Include identifiable published primary research relevant to RQ1 with accessible methods/results. Deduplicate against all 333 indexed titles (normalized) and populated DOI strings; P087 (Lange et al., 2008) is already indexed, not counted again. No matching title, DOI or author match for P334. Related conference versions and metadata pages are not separately counted. No full semantic audit.

## 1. P334 — source and method
[Institutional metadata](https://biblio.ugent.be/publication/5736697) gives JNCA 41, 228–239 (2014) and DOI 10.1016/j.jnca.2013.12.003. [Open author manuscript](https://backoffice.biblio.ugent.be/download/5736697/5736713) dated June 9, 2013; inspected abstract, introduction, related work, Sections 7.1–7.3.3 and 8, Figures 6–10; PDF pages 10, 11, 12 and 14 visually checked (1-based). Publisher version not inspected.

Server profiles display transitions and distributes a model/cache to the viewer; local anticipation does not execute the actual remote application action, and a server correction may follow. Authors used TigerVNC 1.2.0, one machine with both endpoints, Linux tc on localhost, no bandwidth cap, 1280×720 resolution, XMacro replay of 16 gedit menu/dialog actions. Example session: 100 randomly selected actions, 216 input events. Configured one-way latency 0 or 50 ms (minimum network RTT 0 or 100 ms). The manuscript reports these event-level fractions (not independent user samples):

| Outcome | Configured one-way delay | Traditional | Speculative |
|---|---:|---:|---:|
| First response under 40 ms | 0 ms | 64.81% | 83.79% |
| Correct screen under 40 ms | 0 ms | 9.76% | 51.63% |
| First response under 150 ms | 50 ms | 84.26% | 90.74% |
| Correct screen under 150 ms | 50 ms | 26.51% | 53.49% |

Source: Sections 7.3.2–7.3.3 and Figures 7–9. At 50 ms one-way delay the speculative first-response fraction below 40 ms is 79.62%, but first responses need not be correct. A fixed 40 ms server update batching delay is common to both variants. No human productivity or quality-matched document completion measured. The authors leave subjective QoE for future research and note potential confusion while incorrect screen contents persist. Section 7.3.3 and conclusion give different post-learning accuracy values (70.69% and 70.96%); the event denominator/conditioning and discrepancy remain unresolved without raw data. Do not treat either as a verified estimate here.

## RQ1 implication (provisional)
The registered P087 already establishes non-generative client-side prediction as prior art; P334 adds server-centric modeling and separate correct-display timing. P333 shows sensitivity to protocol. A fast first visible update is not a proof of correct display or correct durable task result. For a future approved comparison, distinguish first feedback, correct presentation, authoritative application outcome and quality-checked task completion (including review/corrections). A non-AI optimized remote comparator may remove some perceived latency; compare equal task semantics, training/cache state and local resources. Challenge H1 if the latency penalty advantage disappears after those controls. This is a measurement consideration, not a new criterion, comparator selection or novelty claim. No experiment, raw-data analysis, proof, reproduction or license adoption.
