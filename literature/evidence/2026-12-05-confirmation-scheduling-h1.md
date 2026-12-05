# Confirmation scheduling and H1 — 2026-12-05 JST

Milestone ID: 1. Starting revision: `1b7e2be602497919701d106bb25b19e359bfa10e`. Targeted sensitivity search, not exhaustive. Queries: "asynchronous AI agents human multitasking delegation waiting notification experiment CHI 2026 study task switching human AI agents productivity"; "human AI parallel agents multitasking workflow study asynchronous delegation waiting CHI 2025 2026 human attention"; "When Should Users Check Modeling Confirmation Frequency Multi Step Agentic AI Tasks arxiv Zhou 48 participants"; "METR measuring impact early 2025 AI experienced open source developer productivity randomized 19 percent review time arxiv DOI". Include distinct published relevant works with accessible method/results; defer other hits and unverified publication status. Checked 106 starting index entries by normalized title and DOI; one new distinct work, P107. No search denominator or exhaustive exclusion list.

## 1. P107 — When Should Users Check? Modeling Confirmation Frequency in Multi-Step Agentic AI Tasks

Zhou et al., CHI 2026, article 1649, DOI 10.1145/3772318.3790655, published 2026-04-13. Publisher-indexed sections 5–7 and appendix extracts, author lab metadata and arXiv HTML v3 sections 5–7 and appendices C/D inspected. Direct publisher DOI and v4 HTML opens failed; v2/v3 available, and publisher-indexed results corroborate the main estimate. Count all versions once. Evidence depth: preprint_full_text_relevant_sections_published_metadata.

Formative study n=8, timing pilot n=10, main within-person comparison n=48. Each main participant had paired confirmation conditions in shopping, image editing and game tasks, plus a counterbalanced error-free trial. Agent steps, timing and injected error locations were controlled rather than generated live. Tasks had 8/12/16 steps, nominal success probabilities .875/.91/.93 respectively, redo times 20/10/10 s. Model selects confirmation points by expected time, accounting for diagnosis and redo. It treats downstream states after an error as incorrect and human-verified state as correct.

Reported aggregate mean completion times 264.70 s final-only vs 228.86 s scheduled intermediate (13.54% shorter; paired test t(143)=5.52, p<.001). The 144 pairs are nested in 48 people; do not interpret them as 144 independent participants or recompute significance without data. Author manuscript reports descriptive early/mid/late error effects about -29%/-2%/+4.5%; 39/48 preferred intermediate. Appendix D contrasts probability-based schedules using 5,000 simulated repetitions per schedule under the assumed model. These are source results, not PDC experiments. No randomized WAN RTT, no mobile disconnection or host departure, no real external-effect acceptance; fixed simulated errors and small young sample limit generalization. Human verification and reversibility assumptions matter. No artifact acquisition, license verification or execution. 

- https://doi.org/10.1145/3772318.3790655
- https://tail.cc.gatech.edu/publications/zhou-chi-2026/
- https://arxiv.org/abs/2510.05307
- https://arxiv.org/html/2510.05307v3

## 2. Follow-up on existing deferred METR lead (no count)

Prior [screening](2026-12-05-metr-counterevidence-screening.md) already records the trial and 2026 follow-up. New extraction: in the v2 manuscript Appendix C.1.4/C.2.9, the 44 valid AI-permitted issue recordings suggest ~9% of time reviewing/cleaning AI output vs ~4% waiting for generation. Descriptive labeled subset, shorter recordings prioritized (G.8), not causal decompositions. Section 2.3 uses reported implementation time including work after PR review; this is not calendar time or all reviewer labor. The 2026 update explicitly flags concurrent task work as a measurement problem. No fresh peer-reviewed venue verified for METR; remain deferred rather than counted. No reanalysis.

- https://arxiv.org/html/2507.09089v2 (DOI 10.48550/arXiv.2507.09089)
- https://metr.org/blog/2026-02-24-uplift-update/

Other leads Cocoa (10.1145/3772318.3791673) and multi-task belief updating (10.1145/3772318.3790775) seen in publisher search; defer detailed screening. [Provisional gap](../research_gaps/2026-12-05-confirmation-critical-path.md).
