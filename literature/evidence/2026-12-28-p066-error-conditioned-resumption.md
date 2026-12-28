# P066 — Correct-only resumption latency versus timely correct resumption

Date: 2026-12-28 JST. Milestone ID: 1 (open). Starting revision: `db09879a1c8fdc488a627198aff6c8ed7dce120a`. Additional spending JPY 0. Documentary follow-up and algebra only, not a fresh full-method verification or a scientific experiment.

## Retrieval and evidence provenance

Search on 2026-12-28: "AR cue reliability interrupted task resumption"; '"AR Cue Reliability" "125" "resumption lag" Bahnsen'; '"AR Cue Reliability" "3192" erroneous trials Bahnsen'; '"AR Cue Reliability for Interrupted Task Resumption" "resumption lag" "125" site:dl.acm.org'; '"AR Cue Reliability" "3,192" Bahnsen'; '"AR Cue Reliability" Bahnsen "resumption lag" errors data'; '"AR-Cues Change Users" "3790673" full text pdf Würzburg'. Targeted known-item follow-up; not exhaustive, no full retrieval denominator.

- P066: Bahnsen, Dischinger and Grundgeiger, CHI 2025, DOI 10.1145/3706598.3713685. [Official conference abstract](https://programs.sigchi.org/chi/2025/my-schedule/content/188761) and [author institutional publication list](https://www.mcm.uni-wuerzburg.de/en/psyergo/team/pd-dr-habil-tobias-grundgeiger/publikationen/) confirmed the between-participant physical sorting experiment (120 recruited as reported in abstract, 100/86/64% cue availability or no cue) and differing speed/error strategies. Direct [ACM article](https://dl.acm.org/doi/10.1145/3706598.3713685) retrieval failed; no PDF or page images acquired. This iteration's source depth is abstract only.
- The earlier [P066 note](../papers/p066-ar-cue-reliability-2025.md) and [December 4 extraction](2026-12-04-cue-reliability-and-llm-latency.md) record 114 analyzed participants, 15/45-second interruptions, 3,192 interruption episodes and 125 erroneous episodes excluded from resumption-lag analysis but retained in the separate error outcome. These details are from the pinned project record, NOT freshly verified against full text today. Raw data, per-arm counts/times, exact other exclusions and analysis code not obtained.
- Related CHI 2026 DOI 10.1145/3772318.3790673 remains the previously [uncounted lead](2026-12-22-rq1-ar-cue-breakpoint-deferral-lead.md); author abstract reconfirmed, no new verified methods. CHI 2024 DOI 10.1145/3613904.3642666 is a previously deferred lead; not reviewed in depth here. No index update or new paper.

## Denominator and endpoint

The earlier extraction implies 125/3192 = 3.916% erroneous episodes and 3067/3192 = 96.084% remaining after those error exclusions alone (other exclusions, if any, remain unknown). This is pooled episode arithmetic, not a participant-level rate or an arm estimate. The 3192 episodes are repeated observations of 114 analyzed participants, not 3192 independent participants. No new inference or confidence interval.

For an illustrative first-attempt endpoint, define E as an incorrect resumption, T as time to the initial resumption action, and t as an arbitrary reporting time. For a common population of all eligible interruption episodes,

    J(t) = Pr(not E and T <= t)
         = (1 - Pr(E)) * Pr(T <= t | not E).

Correct-only resumption times are a valid conditional descriptive estimand, but a comparison of them need not agree with a comparison of timely correct resumption. Example only: arm A has hypothetical error rate .10 and conditional fraction .90 at t, giving J_A=.81; arm B has .02 and .85, giving J_B=.833. A ranks higher on the conditional fraction but lower on joint success. These are invented pedagogical parameters, not paper or PDC measurements; no time threshold is selected. Under a complete record and exact prior counts the pooled first-attempt correct ceiling would be .96084, not an eventual corrected-task ceiling. Missing times or attempts require explicit reporting, not treating them as known correct or assigning zero time. The actual arm ordering and J(t) are unknown; no claim that the paper's reported comparison reverses.

## Relevance and limits

For RQ1, distinguish first response, initial resumption, verified resumption and final quality-checked task completion. A faster first action conditional on correctness does not establish a reduction in overall time or user-blocked time when errors require reorientation and correction. Compare matched attempts with error/unknown outcomes and recovery time visible; retain participant clustering and cue presence/validity distinctions. For RQ2/RQ3, successful state retrieval does not by itself imply correct next action or durable completion. No additional requirement is imposed on the fixed H3 fixture; this is an interpretation of existing measurement concerns. The original [gap](../research_gaps/2026-12-04-cue-reliability-and-llm-latency-gaps.md) already treats stale versus missing cues; this note specifically addresses correctness conditioning of the time outcome. No novel mechanism, acceptance threshold, comparator, hypothesis revision, promotion, experiment, proof or independent reproduction.
