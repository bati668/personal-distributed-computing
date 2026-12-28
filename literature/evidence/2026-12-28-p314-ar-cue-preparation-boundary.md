# P314 — Preparation boundary in AR task resumption

Date: 2026-12-28 JST. Milestone ID: 1 (open). Starting revision: e35e6aaab3840a6fe1fd3eb51a19306e16bd9eb0. Additional spending JPY 0. Targeted primary-source review and descriptive arithmetic, not a scientific experiment.

## Search and identity (entry 1)

Queries: "CHI 2024 AR task resumption"; '"3613904.3642666" pdf Bahnsen'; '"Augmented Reality Cues" Bahnsen OSF data resumption'; '"Bahnsen" "resumption" "3.1.4" 2024 AR cue'. Purposive known-item follow-up from [prior P066 note](2026-12-28-p066-error-conditioned-resumption.md); no exhaustive retrieval denominator. Include for RQ1 as human-side resumption evidence; not a distributed-system comparison. P314 is absent from the pinned 313-entry index by DOI and normalized title (including Tangible/Physical variants); P066 has a distinct DOI and study. The 2026 cue lead remains uncounted.

Bahnsen, Tiemann, Plabst and Grundgeiger, CHI 2024, DOI 10.1145/3613904.3642666. Official [conference program](https://programs.sigchi.org/chi/2024/my-schedule/content/147918), [author institution](https://www.mcm.uni-wuerzburg.de/en/psyergo/aktuelles/meldungen/single/news/aloha-psyergo-chi24-honolulu/), [author-uploaded publication-format PDF](https://www.researchgate.net/profile/Tobias-Grundgeiger/publication/380522745_Augmented_Reality_Cues_Facilitate_Task_Resumption_after_Interruptions_in_Computer-Based_and_Physical_Tasks/links/67b0baa08311ce680c642097/Augmented-Reality-Cues-Facilitate-Task-Resumption-after-Interruptions-in-Computer-Based-and-Physical-Tasks.pdf) via ResearchGate. PDF title uses Tangible rather than Physical; DOI, authors and venue agree. Author upload displays CC BY 4.0; no software or data license inferred. ACM HTML/PDF and Mountain Scholar direct document retrieval failed; the ResearchGate author copy succeeded. Read Sections 3.1–3.3, 4.1–4.3, and relevant results; visually checked PDF pages 5, 7, 10 (1-based), Figure 2 and Tables 1–2. No publisher-byte equivalence claim. Reported preregistration DOIs 10.17605/OSF.IO/GBX2V and 10.17605/OSF.IO/KY9HZ were attempted but inaccessible. Raw data, code and supplements not retrieved or rerun.

## Method and results (source-reported)

Experiment 1: 83 analyzed (87 recruited), cue randomized between subjects (no cue 28, automatic 28, manual 27), interruption length within subjects (15/45 s). Each participant has 12 interruptions during a modular computer data-entry task; arithmetic distraction on tablet. Cue arms wear HoloLens; no-cue arm does not. Timing analysis retains 963/996 episodes after 2 software-bug and 31 incorrect-first-action exclusions; errors are analyzed separately. The participant is not the same unit as the repeated episode. Table 1 mean correct-only resumption times, milliseconds:

| Cue | 15 s | 45 s |
|---|---:|---:|
| None | 3976 | 4894 |
| Automatic | 3518 | 4173 |
| Manual | 3660 | 3832 |

Manual versus automatic Helmert contrast p=.333; absence of statistical significance is not equivalence. The source also examines the next interaction interval; cue/no-cue comparison p=.917, not a complete-workflow productivity measurement.

Experiment 2: 38 distinct participants; cue and interruption length within subjects (counterbalanced cue blocks); physical bead sorting, AR instructions, HoloLens hand tracking. Next-color cue deliberately unambiguous. Correct-only timing includes 1013/1064 episodes (4 boxes x 7 x 38); not 1064 independent users. Table 2 mean times in ms: 15 s, none 4173 vs automatic 2986; 45 s, none 5054 vs automatic 3037. Source reports cue benefit at both durations. Difference in designs and tasks precludes treating the larger effect as an isolated AR/task-complexity causal comparison. Error feedback and correct-cue construction also limit transfer to stale or uncertain distributed state.

## Measurement boundary

Figure 2 separates alert-to-interruption, interruption, and resumption phases. Manual marking via gesture precedes the interruption, outside the measured resumption latency. For each condition let I be alert-to-interruption duration, D interruption duration, R time from interruption end to correct first action. On successful sequential traces, alert-to-resumption time = I + D + R. With equal D, descriptive comparison of the reported R means at 45 s gives R_auto - R_manual = 4173 - 3832 = 341 ms. If the extra manual I exceeds 341 ms, the arithmetic comparison of total time reverses, assuming comparable successful populations and no other differences. At 15 s, manual R is already 142 ms longer. No mean I by arm is established here; 341 ms is an illustrative break-even value derived from point estimates, NOT an acceptance threshold, observed reversal, or significant effect. The source's reported p=.333 does not establish a manual advantage. Errors, missing outcomes, review and final task completion may further change a full-workflow comparison. Do not pool timing and error means into an unverified joint rate. The companion P066 record already treats correctness conditioning; this note specifically separates preparation before the timing boundary.

## Implication

An apparent reduction in resume time may move work earlier (manual context marking, automatic state capture, computation or storage prepositioning). H1 and H2 comparisons must account for useful completion, equal quality and actual preparation/overlap as already specified in RQ1/RQ2. Use matched device conditions and a strong ordinary context-restoration comparator before attributing benefit to AR or PDC. No WAN, AI, state migration, real application deployment, general PC-replacement or cost experiment. No new criterion or baseline. See [provisional gap](../research_gaps/2026-12-28-rq1-resumption-preparation-boundary.md).
