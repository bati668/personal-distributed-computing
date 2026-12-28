# P314 — Preregistration access and ANOVA effect-size consistency

Date: 2026-12-28 JST. Milestone ID: 1 (open). Starting revision: 5dca08065a1b52a869f877e6c3df6cc373b0f66f. Additional spending JPY 0. Bounded source and arithmetic audit, not a replication, experimental result or allegation of misconduct.

## Source and access

P314: Bahnsen et al., CHI 2024, DOI [10.1145/3613904.3642666](https://doi.org/10.1145/3613904.3642666). Existing work; no new index entry. Follow-up to [previous extraction](2026-12-28-p314-ar-cue-preparation-boundary.md). Searches on 2026-12-28: "Bahnsen AR resumption OSF preregistration"; '"Bahnsen" "Augmented Reality Cues" data osf 2024'; '"GBX2V" "KY9HZ" Bahnsen'. Known-item search, not systematic retrieval. Author [publication-format PDF](https://www.researchgate.net/profile/Tobias-Grundgeiger/publication/380522745_Augmented_Reality_Cues_Facilitate_Task_Resumption_after_Interruptions_in_Computer-Based_and_Physical_Tasks/links/67b0baa08311ce680c642097/Augmented-Reality-Cues-Facilitate-Task-Resumption-after-Interruptions-in-Computer-Based-and-Physical-Tasks.pdf) and [official conference entry](https://programs.sigchi.org/chi/2024/my-schedule/content/147918) corroborate identity. Read Section 3.1.4 and 3.2; inspected PDF pages 6 and 7 (one-based) visually. Not verified against ACM-hosted bytes.

Paper states both experiments were preregistered ([experiment 1](https://doi.org/10.17605/OSF.IO/GBX2V), [experiment 2](https://doi.org/10.17605/OSF.IO/KY9HZ)). This run tried each DOI, OSF landing path, OSF registrations API and DataCite DOI API (eight URLs); retrieval failed in this environment. Search did not yield the actual registration or an identifiable raw dataset. No inference about privacy, deletion or whether a registration exists; no check of agreement between actual time-stamped plans and publication, data or code. The paper itself describes using untransformed data after a planned logarithmic transformation did not improve every distribution; the registration text was not inspected, so this is not an established preregistration deviation.

## Internal numerical consistency (experiment 1)

Mixed 3 cue groups x 2 interruption durations (15/45 s); 83 analyzed participants with repeated interruptions. For an ordinary ANOVA F ratio using the same effect and error sums of squares and degrees of freedom (d1,d2), partial eta squared = SS_effect/(SS_effect+SS_error) = F*d1/(F*d1+d2). Compare the explicitly labeled partial eta squared in Section 3.2 with this identity; compute from printed rounded F and dfs, no raw observations. Results:

| Effect | F | d1 | d2 | Printed partial eta squared | Derived from F (rounded to 3 decimals) |
|---|---:|---:|---:|---:|---:|
| Resumption time: cue | 4.249 | 2 | 80 | .058 | .096 |
| Resumption time: interruption length | 16.727 | 1 | 80 | .173 | .173 |
| Resumption time: interaction | 3.135 | 2 | 80 | .073 | .073 |
| Resumption errors: cue | 6.159 | 2 | 80 | .072 | .133 |
| Resumption errors: interruption length | 6.555 | 1 | 80 | .034 | .076 |

Two controls agree to printed precision; three rows do not. The differences cannot be explained by rounding F to three decimals under this identity. Other effect-size definitions, a different error term, transcription or reporting differences are possible explanations; no underlying cause or definitive corrected statistic established. Do not overwrite source numbers or use either version as an established effect-size estimate for PDC power calculations. This check does not invalidate the study or its directional findings, test its p-values, assess all reported statistics, or estimate a PDC effect. It does not substitute for raw data analysis. Report observed discrepancies neutrally; no major scientific claim.

## Implication for PDC

Use traceable effect definitions and matched error terms, preserve model outputs and raw observations, and check arithmetic consistency before transferring prior-work estimates into a prospective design. H1/RQ1 still requires equal-quality workflow comparisons and appropriately analyzed repeated participant/task observations. This note is a source-quality caveat rather than a new gap, hypothesis, comparator selection or numerical threshold. No change to criteria, promotion or experimental protocol.