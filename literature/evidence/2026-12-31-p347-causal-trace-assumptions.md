# P347 — causal trace assumptions and PDC policy replay

Date: 2026-12-31 JST. Milestone ID: 1 (Open). Starting revision: 03dc4ec77cc3e00d1533662b70c590ea2bedfd05. Additional spending JPY 0. Documentary evidence only.

## Search and provenance

Queries: "CausalSim unbiased trace driven simulation"; "CausalSim NSDI 2023 DOI DBLP license". Followed the prior [P346 source audit](2026-12-31-p346-puffer-state-publication-source-audit.md). Primary proceedings: https://www.usenix.org/system/files/nsdi23-alomar.pdf; publisher https://www.usenix.org/conference/nsdi23/presentation/alomar; bibliographic cross-check https://dblp.org/rec/conf/nsdi/AlomarHNAAS23. The arXiv identifier https://arxiv.org/abs/2201.01811 refers to the same work. No conference DOI found in inspected metadata. Existing index had no matching title, project name or arXiv identifier; not an exhaustive semantic audit of all papers. Include as adjacent methodology and counterevidence to novelty of causal trace correction.

## Source extraction

Section 3.1, equations 1–2, p.1119: the intervention may change the measured trace, while the latent factors representing the unsimulated environment are assumed external to the interventions. Section 4.3 and Appendix A impose sufficient recovery conditions including small tensor rank and adequate measurements. The analytical recovery becomes brittle for approximate rank and is restricted to discrete actions; the practical neural method in section 5 trades off the theoretical guarantees. Randomized policy assignment provides distributional invariance only in the specified causal setup.

Section 6.4 and Appendix D: eight unequal-rate servers, each with a queue; latent job size and rates unknown to the load balancer. Synthetic training collection: 5,000 trajectories of 1,000 steps, assigned among 16 policies. The queue dynamics are supplied to both models; the experiment targets counterfactual processing-time estimation. Eight target policies, 120 source/target pairs. Figure 8 / p.1127 median absolute percentage error metric (median of per-pair MAPEs): processing time 24.4% vs 124.3%, latency 27.0% vs 467.8%, CausalSim vs SLSim. Do not treat pairs as independent samples or the ratios as actual scheduler speedups. The real Puffer ABR evaluation and deployment are different evidence; P346 and P347 share a research testbed, not independent PDC replications.

Section 7 contrasts Veritas, which requires a known emission model instead of randomized training trajectories; follow-up lead only. Section 8 identifies higher-dimensional latent factors and tighter theoretical conditions as future work.

## Provisional transfer limitation

PDC placement can alter subsequent battery state, thermal throttling, queue length and cache availability. These cannot automatically be treated as exogenous latents: a policy can change them. Candidate design distinction: external disturbance (e.g. scripted WAN loss) may be paired across policies if independent of their actions; endogenous states must evolve separately under each arm. Task correctness, durability, preparation, reconciliation and resource use remain separate outcomes. Randomization alone cannot rescue a model with an incorrectly specified action-to-state boundary or inter-arm resource interference.

Proposed falsification check, not a new gate: in an approved public bounded fixture, compare direct runs under two policies with replay predictions using the same externally specified failures and initial conditions. If a resource-state change caused by the policy is held fixed in replay, the predicted completion/cost may disagree with direct execution. Log disagreement and distinguish simulator error from evidence for H1/H3. No threshold, new comparator, policy implementation or scientific validation selected.

## Artifact status

Upstream repository root https://github.com/CausalSim/Unbiased-Trace-Driven-Simulation inspected via GitHub: abr-puffer, abr-synthetic, load-balancing, Readme.md and .gitignore; no root license file listed. This is not a complete license audit; reuse permission, data terms, dependencies and resource requirements remain unverified. No source copied, no training or candidate execution. No data download or PDC experiment. No adoption or changes to protected evaluation.
