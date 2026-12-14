# P203 — session grouping versus semantic task continuity

Date: 2026-12-14 JST. Milestone ID: 1 (open). Starting revision: `25040a387b3cdc8baa546f74c48e32a0db2c1ee0`. Additional spending: JPY 0. Targeted supplemental screening; no experiment, independent reproduction, or milestone closure.

## 1. P203 — Multidevice Mobile Sessions: A First Look

Search queries (2026-12-14): `"Mobile Device Type Substitution" Finley Soikkeli published pdf 3191740 Aalto`; `"Mobile Device Type Substitution" "8:11" Finley Soikkeli pdf 148 178`; `"Multidevice mobile sessions: A first look" Finley Soikkeli DOI Pervasive Mobile Computing`. P203 surfaced as a neighboring work during the targeted P101 search. Select it because it supplies a concrete temporal grouping methodology, rather than increasing citation count for its own sake. No exhaustive result denominator. P101 is already indexed and is not counted again. Compare exact DOI, normalized title and arXiv identity against all 202 index rows; no match for P203. One work only, not separate arXiv and journal records.

Identity: Benjamin Finley and Tapio Soikkeli, Pervasive and Mobile Computing 39, 267–283 (2017), DOI 10.1016/j.pmcj.2016.11.001. Aalto confirms peer-reviewed publication, online 2016-11-29 and issue date 2017-08-31. The accessible 20-page arXiv v1 manuscript is dated 2017-08-01 internally and deposited 2018-09-11. DOI resolver full-text retrieval failed; no publisher-byte equivalence. Inspected manuscript sections 3, 4.1–4.3, 5.1 and 6–7; visually checked manuscript PDF pages 6, 8, 9 (one-based), including Tables 2–3.

Methods: February 2015 US opt-in device-monitoring panel, 65 users with both smartphone and tablet; supplementary 496 without tablets. Active dual-device inclusion requires first-to-last usage span of at least 23 days for each device. Foreground app intervals are joined on each device and then across devices using interval relations; overlapping and nearby sequential intervals are grouped, using a 60-second maximum gap in both stages. PC monitoring existed but was explicitly excluded because foreground/screen-on measures did not directly represent PC activity.

Table 3 (dataset-level, not per-person independent observations):

| Category | Grouped session count | Median length (s) | Share of grouped sessions | Share of interaction time |
|---|---:|---:|---:|---:|
| Smartphone only | 63930 | 56 | 84.9% | 40.0% |
| Tablet only | 6871 | 114 | 9.1% | 9.2% |
| Multidevice | 4517 | 1147 | 6.0% | 50.9% |

Shares are source-rounded. The 50.9% is a session-category time share, not simultaneous human attention, semantic task handoff, or PC-free completed work. The same paper reports device logging anomalies around certain short app durations. Opt-in selection, one month, historical devices, no verified raw data, no task outcome labels; no causal PC disposal estimate. Table 3 lists 12708 total tablet usage sessions and 6871 pure tablet sessions, implying (12708−6871)/12708 = 45.93% mixed tablet single-device sessions under those labels, whereas nearby prose says 93%. Denominator or textual discrepancy unresolved; do not use the prose figure as corroboration or silently correct the source. The grouped-session counts and shares above are direct table transcriptions, not re-estimated data.

Sources: [1](https://doi.org/10.1016/j.pmcj.2016.11.001), [2](https://research.aalto.fi/en/publications/multidevice-mobile-sessions-a-first-look/), [3](https://arxiv.org/pdf/1809.03920). [Paper card](../papers/p203-finley-multidevice-mobile-sessions-2017.md).

## 2. Illustrative measurement counterexample (not empirical)

Two traces have identical foreground intervals: phone 0–30 s and tablet 40–70 s. The 10-second gap falls within the source's 60-second grouping rule. In A, the user reads a task input on the phone and continues the same task on the tablet. In B, the user reads unrelated content on the phone and opens a different task on the tablet. Identical observed device/time intervals, different semantic continuity. Even identical app names would not disambiguate content or intent. Temporal grouping alone therefore cannot identify same-task continuation without further assumptions or labels. This is a constructed counterexample, not a proof-tool execution, experiment, or new scientific theorem. Existing task identifiers, application provenance, and workflow event logs may already address it.

For PDC, candidate observations may distinguish foreground/device time, human-active intervals, same-task lineage and quality-checked completion. For H1, overlapping review and execution must not be added as if disjoint user time; for H2/H3, same-task lineage must not be inferred from device transitions alone. No protocol, threshold, or comparator selected. See [provisional gap](../research_gaps/2026-12-14-session-versus-task-identity.md) and prior [device substitution gap](../research_gaps/2026-12-05-device-substitution-gaps.md). No claims promoted.
