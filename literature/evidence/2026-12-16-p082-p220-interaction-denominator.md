# P082/P220 — interaction eligibility and denominator accounting

Date: 2026-12-16 JST. Milestone ID: 1 (open). Starting revision: `ee9c4d281526e5cd47bbe888c4a063537de4ce8f`. Additional spending: JPY 0. Targeted source-method follow-up, not a new publication, experimental result, or protocol approval.

## Search and provenance

Queries on 2026-12-16: `"Evaluation of RTT as an estimation of interactivity time" Arellano TeCLA dataset missing samples`; `"Protocol-agnostic method for monitoring interactivity time" TeCLA cancelled mouse movement measurements`; `remote desktop latency measurement coordinated omission response time workload open closed loop Schroeder paper`. Followed existing [P082](../papers/p082-tecla-interactivity-2021.md) and [P220](../papers/p220-rtt-interactivity-enterprise-2023.md) source links rather than screening a new corpus. Reviewed [P082 publisher HTML](https://link.springer.com/article/10.1007/s11042-021-10708-3), sections 3.3–3.4, DOI 10.1007/s11042-021-10708-3 (2021-02-24), and [P220 institutional metadata](https://academica-e.unavarra.es/entities/publication/320a39f8-64c3-48ab-9afd-eb44231bb326/full), DOI 10.1109/ITNAC59571.2023.10368539, plus [accepted manuscript extracted text](https://academica-e.unavarra.es/bitstreams/094bb570-bb2b-4d91-ae7e-9c4a6afa3445/download#page=1), sections II–IV. Attempted PDF page image 3 (zero-based 2): URL inaccessible to screenshot service. Institutional landing record lists one PDF; no underlying interaction logs or exclusion ledger obtained. No publisher-byte comparison. Existing 220 indexed works, 175 distinct populated DOI strings; no additions or depth upgrades.

## Specific measurement distinction

P082 calibrates a screen subregion and stability interval. An office observation during one working week in February 2020 characterizes stable-display intervals; this is separate from the controlled/scripted calibration and deployments previously reviewed. Section 3.4 describes four mechanisms:
- Pointer movement between input and detected response can cancel the pending measurement.
- A subsequent input can supersede an interaction if the response is outside the captured region; the discarded event may be annotated with its successor.
- Several inputs may be associated with a single screen response (e.g., grouped thin-client inputs).
- Unprompted screen changes can flag measurements as unreliable until a sufficiently stable period.

These mechanisms concern measurement attribution, not necessarily service failure. A legitimate no-visual-change action and an actual timeout are different cases. P220 reports passive TeCLA observations at 11 offices for 47 users over six months, periodic RTT once per second, 424998 measured interactions (section III). It does not establish the exact P082 software/configuration, mapping of input events to measured responses, or counts by cancellation, grouping, reliability flag and timeout in the accessible method text. Thus its observation denominator cannot be treated as the denominator of all attempted user actions. The actual direction or magnitude of selection is unknown. This does not invalidate the paper's observations of recorded responses.

## Candidate diagnostic, not an adopted metric or experiment

For a future matched experiment, define an attempted unit in advance (semantic action or task, not arbitrary keypress). If one attempt has one deadline outcome, N attempted units, n observed binary outcomes and s observed successes, with all remaining outcomes unknown, then the full-cohort success proportion is bounded by s/N and (s+N-n)/N. These are algebraic identification bounds, not confidence intervals; they do not require a missing-at-random assumption. Known failures remain failures, not unknown outcomes. Grouped measurements must first be mapped to the same unit; otherwise the formula cannot be applied.

Illustrative hypothetical counts (not P082/P220 data, not a PDC execution):
- A: N=100, n=60, s=54; observed-only success 90%, full-cohort bounds 54–94%.
- B: N=100, n=100, s=80; observed-only success 80%, full-cohort success 80%.
The observed-only ordering A > B need not hold across compatible unknown outcomes. No actual deadline, sample size, comparison arm or acceptance threshold is selected. A missing observation is not automatically a timeout; if a task is known unfinished by the specified horizon, retain that separately.

For H1, retain attempted semantic IDs and parent input IDs, grouping/supersession reason, visual-response timestamp, observation validity, quality-checked completion, known failure/timeout and unknown measurement status. Separate UI acknowledgments from useful task results and human review. Report coverage by condition and task/user/session, alongside latency conditional on observable completion. An optimized interactive or matched asynchronous non-AI alternative remains a competing explanation. The existing [interaction gap](../research_gaps/2026-12-04-interaction-observation-gaps.md) already covers missing responses; [P067 selection follow-up](2026-12-10-p067-latency-selection-sensitivity.md) covers participant exclusions. This addendum specifically addresses input-to-response cardinality and field-study observation denominators; do not create a duplicate gap or claim novelty.

No source data reanalysis, measured PDC effect, statistical test, new scientific experiment, or independent reproduction. H1–H3 remain unvalidated. No protected-file changes or holdout reads.
