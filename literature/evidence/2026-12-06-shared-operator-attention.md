# Shared operator attention: neglect tolerance and endogenous service costs

Date: 2026-12-06 JST. Milestone ID: 1. Starting revision: `d0869f199c80fca91beef0426486902df112a9fc`.
Purpose: test whether limited human attention and switching-aware scheduling already exist as prior art for H1. This is targeted screening, not an exhaustive systematic search or PDC reproduction.

Queries (web search, 2026-12-06 JST):
- multi robot human attention scheduling operator interaction neglect time fan out Crandall 2005 human robot teams scheduling operator availability
- multi robot shared autonomy scheduling single human operator stochastic attention queue research human robot interaction scheduling Markov
- Computing the Effects of Operator Attention Allocation in Human Control of Multiple Robots Crandall Cummings DOI

Inclusion: peer-reviewed, direct relevance to one human supervising concurrent semi-autonomous tasks, accessible relevant full-text methods/results, identifiable work. Deduplicate against the 110-entry starting index by DOI and normalized title and count alternate copies once. Two new works meet these criteria. Other leads (IJCAI 2022 SO-SAS, 2012 operator attention scheduling) not counted; full methods not inspected. Search does not settle correlated availability scheduling coverage.

## 1. P111 — Crandall et al. (2005)
IEEE TSMC-A 35(4), 438–449. DOI 10.1109/TSMCA.2005.850587. Publisher metadata and author-hosted IEEE PDF accessed; Sections III–IV and VI–VII, p. 440 and p. 445 visual page checks.
- Model: for independent homogeneous tasks with neglect duration NT and interaction duration IT, ideal fanout is 1+NT/IT (integer feasible count cannot exceed this bound). For heterogeneous tasks, Eq. (1) checks whether each NT covers the other robots' interaction durations in the specified schedule. This is an idealized feasibility model, not a universal bound for arbitrary correlated or overlapping tasks.
- Method: secondary-task measurements estimate performance degradation during neglect and restoration during interaction. The real-robot comparison (Fig. 8, p.445) used eight college students with prior similar interface experience, two world-complexity categories, and Tetris as secondary task. P2P attained higher performance but degraded faster when unattended than scripted control in the real environment. Simulation ordering did not fully transfer; imprecise localization was a contributing factor.
- Limits: robot navigation performance, particular operators and environment; no AI knowledge-work quality, intermittent network or portable device state measurements. No raw data/software/license verification or reproduction.
Sources: https://doi.org/10.1109/TSMCA.2005.850587
https://ieeexplore.ieee.org/abstract/document/1453692
https://faculty.cs.byu.edu/~crandall/papers/CGON_SMCa_05.pdf

## 2. P112 — Crandall et al. (2011)
IEEE TSMC-A 41(3), 385–397 (issue 2011; online publication 2010). DOI 10.1109/TSMCA.2010.2084082. Author-hosted IEEE PDF and TU Delft bibliographic metadata (peer-reviewed). Sections II, III, IV, VI–VII; visual checks pp.391,393–394,396.
- RESCU study 1: 16 participants, counterbalanced within-subject team sizes 2/4/6/8. Average effectiveness highest around 4–6 robots under the paper's score; this is not a universal fanout number.
- Study 2: 12 participants, eight simulated robots, counterbalanced Manual/Guided/Auto modes. Guided offers recommendations with operator discretion; Auto constrains selection but can disable recommendations. Authors report no significant score difference across three modes (reported F(2,33)=0.50, p=0.609); this is not an equivalence test. Auto interaction time averaged 1.6 s longer than Manual and 1.0 s longer than Guided; 8/12 preferred Guided. A computer upgrade changed visual search from 20 to 15 s, requiring model recalibration; additional adjustment using observed Auto service time was retrospective rather than independent prediction.
- Limits: small, domain-specific simulated task; reported statistical analysis not independently reanalyzed (including appropriateness for repeated measures); raw traces, implementation and license not verified. No transfer to actual AI agents, AR/phone interfaces, intermittent connectivity or task-quality-matched remote desktops asserted.
Sources: https://doi.org/10.1109/TSMCA.2010.2084082
https://faculty.cs.byu.edu/~crandall/papers/Crandall_tsma2011.pdf
https://research.tudelft.nl/en/publications/computing-the-effects-of-operator-attention-allocation-in-human-c/

Implication: attention capacity and switching costs, even policy-dependent human interaction costs, are established problems. Do not claim novelty for these alone. The interaction between durable/version-bound review context, device/resource switching, and latency sensitivity remains a provisional question. See [gap](../research_gaps/2026-12-06-policy-dependent-review-capacity.md).