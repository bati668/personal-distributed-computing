# Milestone 1 — P194: fatigue, response delay and RQ1

Date: 2026-12-12 JST. Starting revision: `7181a96039447049eba503a26a317d17615acdde`. Additional spending: JPY 0.

## Search and disposition

Queries: "10.1177/10711813261485919 communication latency cognitive fatigue"; "human AI collaboration communication latency cognitive fatigue response delay experiment human factors"; "HFES 2026 annual meeting proceedings peer reviewed submissions technical papers poster HFES". Publisher HTML (Introduction, Approach, Outcomes, Discussion, Conclusion) inspected; no PDF required. Official conference poster listing corroborates identity. HFES policy describes peer review of proposals. Index before addition: 193 entries, 153 populated DOIs, no normalized title or DOI match. Conference listing is not a second work. Adjacent hits on AI feedback timing and VR conversational latency are leads only, not counted or method-reviewed.

## 1. P194 — published preliminary study

[Original article](https://journals.sagepub.com/doi/full/10.1177/10711813261485919), DOI 10.1177/10711813261485919, 2026-09-04. 20 adults; repeated-measures 2 by 2 crossing induced fatigue with AI information-response delays of 250 and 1250 ms. Four distinct simulated aviation search missions per person over three study days including training; 16-minute working-memory task before fatigued sessions. Navigator provides requested information and automatic alerts. Authors used repeated-measures ANOVA and Poisson regression for selected counts.

Reported fatigue-by-delay interaction for seconds/km: F(1,19)=7.182, p<.05, partial eta squared .274; under high delay, fatigued mean 39.01 versus non-fatigued 32.01 seconds/km. Fatigue contrast not significant at low delay. Frustration interaction F(1,19)=5.208, p<.05, partial eta squared .215; non-fatigued low/high delay means 45.25/36.75. Other remaining outcomes reported non-significant. Small sample; sleep and caffeine uncontrolled. Raw participant data, complete cell summaries, multiplicity adjustment, condition-order balance and code/license not established by this reading. No PDC execution or reproduction.

## Descriptive interpretation (not a replicated result)

High-delay fatigue contrast: 7 seconds/km, about 21.9% more time per kilometer relative to the non-fatigued group mean in that same condition. This is not the marginal effect of network latency, not 21.9% lower overall productivity, and not a PDC effect estimate. Partial eta squared is model-conditional, not a percent change in performance. The low-delay non-significant contrast is not evidence of equivalence. Four missions per person are repeated observations, not 80 independent people. The experiment manipulates AI response latency, not a separately instrumented WAN RTT, and does not compare asynchronous interfaces or equal-quality knowledge work. The subjective frustration result also warns against equating satisfaction with measured performance.

## RQ1 implications

Consider timestamping local acknowledgement, transmission, queueing, model execution, delivery, review and task resumption separately. A delay may lie on the human critical path or overlap unrelated work. Capture both blocked time and subsequent reorientation/correction costs. Fatigue/time-on-task may modify the effect; record as an exploratory covariate or block, not a new acceptance criterion. Do not induce fatigue or recruit participants without approved protocol and applicable ethics review. See [provisional gap](../research_gaps/2026-12-12-rq1-critical-path-and-resumption.md). No causal claim about fatigue in PDC, no threshold, no comparator adoption.
