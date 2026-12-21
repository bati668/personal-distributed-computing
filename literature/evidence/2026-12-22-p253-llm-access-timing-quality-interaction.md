# P253 — LLM access timing, deadline and quality interaction

Date: 2026-12-22 JST. Milestone ID: 1 (open). Starting revision: `d015f2d0b1299d17c9f1861d3de24cd644c9ae6f`. JPY 0. Targeted M1 screening, not exhaustive.

## Search and inclusion
Public queries: "RIFL implementing linearizability at large scale exactly once RPC client lease expiration retry migration completion records paper 2015"; "RAMCloud RIFL client lease expiration retry completion record garbage collection migration exactly once RPC source code"; "human AI asynchronous workflow coding agents wait time human review empirical study agent parallel tasks software engineering 2025 2026 user study"; "asynchronous human AI interaction latency user study LLM agents parallel task waiting time HCI 2025 2026 CHI"; "Zhi Kumar Lee Investigating the Effects of LLM Use on Critical Thinking Under Time Constraints access timing time availability CHI 2026 pdf 393"; exact DOI plus dblp ACM. RIFL is P028; lease and client ambiguity already covered. P067, P107, P242 already indexed. Other hits deferred. Selected P253 for the specific RQ1 quality confound. Checked all 252 index entries by normalized title and DOI; no duplicate. No exhaustive retrieval denominator.

## Entry 1 — source and methods
Zhi, Kumar, Lee, CHI 2026, DOI 10.1145/3772318.3791796. Author [arXiv v1 HTML](https://arxiv.org/html/2603.08849v1), March 9, 2026, sections 3.1–3.5, 4.2, 6.4 and Tables 3–4 examined. [DBLP](https://dblp.org/rec/conf/chi/ZhiKL26), HCIrXiv and author project page corroborate identity. ACM landing and arXiv PDF opens failed; PDF images and publisher text not inspected. Count versions once.

Between-subject 4 x 2 randomized design: first-third, full-period, final-third or no chatbot access; deadlines 10 or 30 minutes. 400 Prolific recruits, 393 retained after excluding refreshes. Cell n early/continuous/late/no: 39/50/50/51 (10 min), 51/52/48/52 (30 min). Civic argumentation task with seven provided documents; GPT-4o chatbot with documents, no internet. Essay and post-task recall, evaluation and comprehension. LLM grading checked by one author on a stratified 100-participant subset; reported argument-level mean kappa .76. ANCOVA adjusted for four participant variables; Tukey post-hoc comparisons; authors report preregistration. Preregistration file, scoring prompts, raw data and licenses not independently audited.

## Reported estimates and descriptive contrast
Tables 3–4 adjusted essay means (SE), not PDC observations:

| Deadline | Early | Continuous | Late | No LLM |
|---|---:|---:|---:|---:|
| 10 min | 3.80 (.47) | 3.49 (.41) | 1.86 (.41) | 2.75 (.41) |
| 30 min | 4.51 (.41) | 4.71 (.41) | 5.77 (.42) | 5.76 (.41) |

Reported interaction F(3,381)=6.39, p<.001. At 10 min early vs late p<.01, continuous vs late p<.05; 30-min essay ordering is a descriptive trend, no significant pairwise essay contrast reported in Table 4. Descriptive difference of early-minus-late contrasts: (3.80-1.86)-(4.51-5.77)=3.20 score points. Not a new statistical test or interval. At 30 min, continuous vs no-LLM recall 2.03 vs 2.99 (reported p<.05). Results metric-specific.

## Limitations and RQ1 relevance
Fixed deadlines do not measure time to an equal-quality completed task; early/late exposure windows scale with deadline (roughly 3.3 vs 10 min). Access availability is not measured usage or WAN latency. Crowdworkers, one scenario, one model; no agent autonomy, remote desktop, mobile/AR, fault or hardware comparison. Do not infer universal harm or significant 30-min essay contrasts. Apparent H1 speed benefit may reflect changed task quality or access policy. [Provisional gap](../research_gaps/2026-12-22-rq1-access-timing-and-quality-moderation.md). No new threshold, comparator, adoption or experiment.

- https://doi.org/10.1145/3772318.3791796
- https://dblp.org/rec/conf/chi/ZhiKL26
- https://hcirxiv.org/2026.chi.1483/
- https://arxiv.org/abs/2603.08849
- https://arxiv.org/html/2603.08849v1
- https://criticalthinking-ai.app/
