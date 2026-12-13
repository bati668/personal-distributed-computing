# P035/P036 — AR work, actual protocol and publication-version audit

Date: 2026-12-13 JST. Milestone ID: 1 (open). Starting main: `854f71e271605000c3722e226f2f76fde8f5392a`. Additional spending: JPY 0.

## Search and inclusion

Targeted known-item retrieval, not a new systematic search. Queries: `"Augmented Reality Productivity In-the-Wild" "9195" pdf Cheng final IEEE`; `"Do we still need physical monitors" "759" IEEE Pavanatto pdf`; `"Augmented Reality Productivity In-the-Wild" Cheng dataset diary sessions published 2025`. Include publisher-formatted or institutional/author records matching the two indexed work identities. Exclude duplicate preprints and project pages from counts. Prior records: [P035](2026-12-03-endpoints-and-xr.md), [P036](2026-12-03-spatial-performance-and-energy.md), [first-100 audit](2026-12-13-m1-first-100-traceability-audit.md).

## Entry 1 — P035: Cheng et al., TVCG 2025

DOI: https://doi.org/10.1109/TVCG.2025.3592962. Retrieved searchable PDF text of a publisher-formatted copy hosted by the first author, with final journal pagination 9195–9212, matching DOI and publication metadata, IEEE imprint and dated Xplore download footer. Relevant Sections III-D, IV-F, VI and VII-C inspected. Direct unanchored PDF open and page-image requests for zero-based pages 0, 4 and 10 failed; no binary checksum or direct publisher byte equivalence established. This is published relevant-section text access, not a visual page inspection or independent reproduction. Upgrade the index label to full_text_relevant_sections, with this precise limitation preserved.

Method correction: Section III-D specifies a minimum 30-minute session on ten of fourteen days, optional incentivized extra sessions, and 143 submitted diaries (14 participants; one contributed nine due to an experimenter error); reported mean session duration 42 min (SD 16), total 103 hours. Abstract/introduction summarize approximately 40-minute daily sessions. The preprint v1 methods and onboarding appendix already specify 30 minutes; the earlier evidence record's minimum 40-minute description was an extraction error, not a proven protocol change. Preserve earlier evidence and append this correction.

Hybrid usage, Section IV-F (p. 9205): 98/143 diaries report another physical display (68.5% descriptive); phones 83/143 (58.0%, all 14 participants), computers 28/143 (19.6%, nine participants). Categories overlap. Five participants reported using physical laptops for unsupported or missing applications/information; examples include code editing and 3D graphics. These are self-reported session counts from repeated observations within participants, not independent trials, not an estimate of mandatory PC dependency, and not a causal comparison. No matched tasks or PC prohibition. The device includes a dedicated compute/keyboard base, so it does not instantiate the proposed phone-plus-borrowed-compute architecture. Short incentivized usage and one specific implementation limit generalization; device vendor supported the study.

Design implication, not a new hypothesis or criterion: distinguish display substitution, application compatibility and elimination of a dedicated compute host. In a later approved evaluation, record voluntary secondary-device use separately from inability to finish an equivalent task without a dedicated PC. Count unsupported tasks rather than dropping them from the workload. No new performance or novelty claim.

Sources:
- https://ycheng14799.github.io/files/publications/cheng2025arinthewild.pdf#page=1 (indexed publisher-format text)
- https://pubmed.ncbi.nlm.nih.gov/40711904/
- https://arxiv.org/html/2502.14241v1 (methods and onboarding appendix)
- https://augmented-perception.org/publications/2025-ar_in_the_wild.html

## Entry 2 — P036: Pavanatto et al., IEEE VR 2021

DOI: https://doi.org/10.1109/VR50410.2021.00103. Virginia Tech publication summary and author publication page confirm identity; the latter explicitly labels the available PDF preprint. IEEE document page presented a JavaScript verification gate; stamp PDF retrieval failed. No new full-method inspection or index upgrade for P036. Retain earlier note and its limits; no resolution of its previously flagged ANOVA reporting issue.

Sources:
- https://sanghani.cs.vt.edu/research/publications/2021/do-we-still-need-physical-monitors-an-evaluation-of-the-usability-of-ar-virtual-monitors-for-productivity-work.html
- https://leonardopavanatto.com/publications/
- https://ieeexplore.ieee.org/document/9417776 (verification gate)
- https://ieeexplore.ieee.org/stamp/stamp.jsp?tp=&arnumber=9417776 (inaccessible)

## Limits

Zero new distinct works; one source-depth label upgrade based on publisher-formatted text. No PDC experiment, proof, independent reproduction or milestone transition. No raw participant data acquired or published. No new criterion, baseline or licensing decision.
