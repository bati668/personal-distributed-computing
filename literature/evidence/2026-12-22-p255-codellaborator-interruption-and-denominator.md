# M1 — P255: intervention timing and interaction-count denominator

Date: 2026-12-22 JST. Milestone ID: 1 (open). Starting revision: `614541ee5d65bb133ba97f8c3c0a35cc4d3c1643`. Additional spending JPY 0. Primary-source screening and descriptive arithmetic only; no experimental execution.

## Search and selection

Queries run on this date:
- ACM CHI asynchronous AI agent human multitasking notification task resumption generative AI waiting latency user study background agent task switching
- AI programming agent asynchronous interaction human review time task switching user study agent coding 2025 2026 empirical controlled
- Assistance or Disruption Exploring and Evaluating the Design and Trade-offs of Proactive AI Programming Support Pu CHI 2025 DOI

Purposive targeted follow-up to P253/P254, not an exhaustive search. Select the peer-reviewed CHI paper because it measures the interruption cost and total task duration of proactive AI, a specific counterexplanation for RQ1. Other hits were not adjudicated or counted. At the starting revision the index contains 254 records; title, DOI and preprint identifier checks found no duplicate. Do not count preprint separately.

## Entry 1 — Assistance or Disruption? Exploring and Evaluating the Design and Trade-offs of Proactive AI Programming Support

Kevin Pu, Daniel Lazaro, Ian Arawjo, Haijun Xia, Ziang Xiao, Tovi Grossman, Yan Chen. CHI 2025, article 152, 21 pages. DOI 10.1145/3706598.3713357. Verified identity against the author-hosted proceedings-format PDF and DBLP. DOI resolver was inaccessible in this run; publisher-byte identity not verified. PDF sections 5–6 and 7.3 inspected, including page images for the methods and Figures 3–4 (zero-based pages 8–10); screenshot of page 16 failed, but its extracted limitations text was accessible.

Sources:
- https://doi.org/10.1145/3706598.3713357
- https://dblp.org/rec/conf/chi/PuLAXXG025.html
- https://kevinpjk.github.io/assets/pdf/codellaborator_chi_2025.pdf
- https://arxiv.org/abs/2502.18658

### Design and observations

18 upper-level CS students, within-subject three conditions with counterbalanced condition order, three small Python tasks assigned randomly to conditions; unit tests supplied, 30-minute task cap. GPT-4, temperature zero, common system prompt and model parameters; single-file editor. PromptOnly reacts to requests; CodeGhost acts proactively; Codellaborator adds visual presence and contextual threads. These are interface variants, not network or remote-desktop conditions. Of 54 task instances, 50 passed all tests and four timed out. Overall reported mean duration 16 min 46 s; no significant differences across conditions, tasks or order (section 6). Handling of timed-out durations in this mean is not established by the inspected passage. Non-significance does not prove equivalence.

Figure 4, counts in order effective engagement / disruptive / ignored:
- Code block completion: 36 / 17 / 54 (107).
- Program execution: 68 / 0 / 34 (102).
- Comment: 54 / 10 / 14 (78).
- Multi-line change: 38 / 1 / 13 (52).
- Idle: 9 / 14 / 10 (33).
- Selection: 7 / 6 / 13 (26).
Totals: 212 / 48 / 138 (398). Disruption is operationally defined by an unwanted intervention followed by dismissal or reversion after a context switch; ignored events are not proven costless. Idle-trigger disruption fraction 14/33=42.42%; program execution 0/102. These are descriptive, endogenous events clustered within people and tasks; neither a randomized comparison of trigger policies nor proof that execution-trigger interruption risk is zero. Effective engagement is not verified output quality.

Section 6.1 and Figure 3 report mean interpretation time per included interaction: PromptOnly 34.5 s, CodeGhost 19.8 s, Codellaborator 18.7 s. The figure labels interpretation counts 175, 364, 314 (sum 853); prose reports 857 episodes and ordinary one-way ANOVA F(2,856)=41.1 (which would imply N=859 under the usual complete-case independent-observation model). The count/df discrepancy is unresolved; no correction inferred. Participant-level clustering, varying intervention counts, and selection of episodes where both parties engaged matter. No raw data obtained. Per-event speed does not establish lower aggregate cost: at equal task count, mean-time ratios give illustrative break-even event count multipliers 34.5/19.8=1.74 and 34.5/18.7=1.84. This is algebra under a fixed mean assumption, not reconstruction of trial-level times. Do not multiply inconsistent published denominators into an asserted measured total.

### Limitations and relevance

The small student sample, single-file low-stakes tasks, nonpersistent interaction history and variable model responses constrain external validity (section 7.3). The study does not manipulate network latency, compare matched remote execution architectures or measure off-device persistence. Its episode-level analysis is not independent evidence for H1. Lack of significant task-time change alongside lower per-interaction interpretation time is a useful competing explanation: more interventions and attention switches can offset saved waiting or review time. For future matched comparisons, distinguish AI completion from user-visible notification and user review; preserve all task attempts and clustering by participant/task. An idle interface is not evidence that a user is free to be interrupted. No new acceptance threshold, comparator adoption, hypothesis modification, or H3 prerequisite. Code/data availability and dependency licensing not verified; no candidate selected.
