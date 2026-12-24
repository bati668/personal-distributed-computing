# P273 — input feedback versus task completion

Date: 2026-12-24 JST. Milestone ID: 1 (open). Starting revision: `0cf20b57e1463c519a226f366c58867242e88ee8`. Additional spending JPY 0. Documentary source review, not a PDC experiment.

## 1. Source and selection

Searches on 2026-12-24: "remote desktop latency task completion"; "remote desktop user behavior task completion network delay Suznjevic Skorin Kapov Humar latency user study QoE"; "human computer interaction latency task completion error rate local remote desktop user study response delay typing pointing"; "\"Effects of Text Input Latency on Performance and Task Load\" DOI authors pdf"; "Casas remote desktop subjective quality 52 participants Citrix task duration QoE paper". The targeted inclusion is Schmid et al., MUM 2023, DOI 10.1145/3626705.3627784; [institutional metadata and explicit peer-review status](https://epub.uni-regensburg.de/55007/) and [publication-format PDF](https://epub.uni-regensburg.de/55007/1/text-input-latency.pdf). Inspected sections 3–5 and visually checked PDF pages 5–6 (printed pp. 103–104). Title/DOI absent in the pinned index; no matching paper-note filename. Other search hits not counted. Bounded purposive review, no exhaustive exclusion ledger or full semantic duplicate scan of all historical records.

## Method and observations (author-reported)

31 convenience-sampled participants; within-person, Latin-square ordering, local gedit with physical keyboard, software-added event delay. Nominal input-to-display conditions 20 and 200 ms; unmodified apparatus calibrated at mean 19.97 ms (SD 2.59; 75 electrical trigger/photosensor measurements, not 75 participants). German paragraphs, correction of 15 already-highlighted extra characters; mouse and replace-all prohibited. First repetition omitted; analysis aggregates within participant, paired tests. Section 4.1 reports two retained copy repetitions per condition, 4.2 four retained correction repetitions. Section 3.3 describes five repetitions for both tasks; relation to the pre/post control rounds is not fully reconciled here. Do not infer a raw trial count from the design paragraph.

| Outcome | 20 ms | 200 ms | Reported p |
|---|---:|---:|---:|
| Copy time per character (ms) | 290.9 | 302.7 | 0.086 |
| Correcting all 15 marked characters (s) | 38.9 | 46.5 | <0.001 |
| Correction pre/post control time (s; both without added delay) | 51.3 (pre) | 37.7 (post) | <0.001 |

## Interpretation and limits

From published rounded means, the correction penalty is 7.6 s (19.5% of low-delay mean); copy cost rises 4.1% descriptively. The no-added-delay correction control improved 13.6 s across the study, a larger absolute change than the 7.6 s condition contrast. This does not subtract from or invalidate the paired contrast: counterbalancing helps with order, while participant-level order, practice and carryover data would be needed to assess residual confounding. A significant result for one metric and a nonsignificant one for another is not a formal interaction test, nor does nonsignificance establish equivalence. The two metrics have different units and completion semantics. No raw participant data acquired or paired uncertainty recomputed. Multiple questionnaire endpoints are not independent corroborations.

PDC inference (untested): count the feedback-dependent steps rather than equating every keystroke or network RTT with blocked time. AI delegation may reduce some feedback loops but introduce review, navigation and repair; an interactive condition must use equivalent quality checks and realistic editing aids. This experiment removes error detection and does not measure WAN RTT, AI quality, unconstrained editing, free writing, or PC nonownership. Two latency levels cannot identify a general dose-response curve or a threshold. No architecture, baseline, numerical gate, or data license adopted. Related indexed work P009, P082, P088, P220; [previous matched-outcome crosswalk](2026-12-21-rq1-matched-latency-outcome-crosswalk.md). H1 remains proposed; no novelty or validation claim.
