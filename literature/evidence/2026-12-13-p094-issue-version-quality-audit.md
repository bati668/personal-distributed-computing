# P094 — Issue-version quality and measurement audit

Date: 2026-12-13 JST. Milestone ID: 1 (open). Starting revision: b3c940a850473cd710d5c7cf8b8d5e1d6e6cd401. Additional spending: JPY 0.

## Scope and provenance

Targeted follow-up, not systematic discovery. Initial queued P072 artifact access check: the existing Zenodo record https://zenodo.org/records/10567311 remains visible, but local HEAD request for unifico.tar.gz failed DNS (curl exit 6). No file obtained or checksum/license validated. Do not repeat the previous inventory as progress. Switched to P094, an existing unresolved first-100 record, because a new source route was surfaced.

Search queries: `"The Effects of Generative AI on High-Skilled Work" "10.1287/mnsc.2025.00535" replication data`; `"The Effects of Generative AI on High-Skilled Work" published pdf Cui 2026 field experiments`. Include the same DOI and identifiable journal issue text, exclude drafts, supplements and duplicate versions from work count.

P094: Cui et al., Management Science 72(11), 9408–9420, DOI https://doi.org/10.1287/mnsc.2025.00535. Publisher abstract https://pubsonline.informs.org/doi/10.1287/mnsc.2025.00535 confirms online publication 2026-02-27 and headline estimate. Newly located issue-formatted copy https://blueprintcdn.com/wp-content/uploads/2026/12/Gen-AI-Salz.pdf (third-party host, not publisher). PDF text and page images 0, 6, 7 (printed 9408, 9414, 9415) inspected, including Sections 4.2–4.4 and Tables 3–4. Journal issue, DOI, pagination and copyright visible; no byte comparison with publisher copy. Conservatively retain index classification until provenance is resolved. Prior [assignment/adoption audit](2026-12-10-p094-assignment-adoption-audit.md) relied on author draft and publisher appendix; the new source permits inspection of issue-formatted main-text quality results. No participant data or supplementary code obtained.

## Measurements and interpretation

Three 2022–2023 workplace experiments, 4,867 retained developers; individually and/or team-randomized access, heterogeneous durations and adoption. Selected reported weighted IV estimates (effects relative to the pre-treatment control mean; SE on the same scale):

| Outcome | Population | Estimate (%) | SE |
|---|---|---:|---:|
| Weekly PRs | Pooled | 26.08 | 10.30 |
| Build success rate | Accenture | -17.40 | 7.12 |
| Build success rate | Pooled available studies | -5.53 | 3.64 |
| PR approval rate | Microsoft | 9.88 | 3.28 |
| Hours from PR posting to merge | Microsoft | -7.02 | 25.27 |

The last estimate has a descriptive normal interval -56.55 to 42.51 percent (rounded estimate +/- 1.96 SE). Not an equivalence result or a reconstruction of the authors' inference. No PRs in a developer-week implies missing quality observations, per Table 4; approval does not measure every assigned task. The underlying proprietary code was unavailable to authors. The pooled PR estimate describes a local average treatment effect under IV assumptions, not a universal worker effect. Inclusion of the additional disrupted Accenture experiment under imputed adoption gives a pooled PR estimate of 21.34% (SE 9.92); do not treat the sensitivity estimate as an independent replication.

## Provisional research gap / comparison boundary

H1 needs to distinguish useful task completion, human-blocked time, end-to-end completion and quality/review cost. A PR count can rise without demonstrating lower network sensitivity, equivalent code correctness, or shorter time to merge. Preserve zero-output weeks and failed work rather than measuring quality only among produced artifacts. Treat organization/workload heterogeneity and adoption as competing explanations; compare equal task requirements and include correction burden. This is a methodological note, not a new hypothesis, numerical gate, baseline or protocol. Code completion in the original IDE is not autonomous offloading, AR use or a PC-ownership intervention.

New distinct works 0. No experiment, independent reproduction, formal proof or validation. No raw data or code executed.
