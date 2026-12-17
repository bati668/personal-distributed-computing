# P109 — Within-person versus pooled belief carryover

Date: 2026-12-18 JST. Milestone ID: 1 (open). Start: `743c115182c0ed18b020563c569b066357a10577`. Additional spending JPY 0.

## Selection and sources
Known-item searches: `Biswas Erlei Gadiraju Belief Updating and Delegation Multi-Task Human AI Interaction 2026 2602.01986 CHI mixed model accuracy domain counterbalanced`; `10.1145/3772318.3790775 Belief Updating Delegation pdf Biswas`. Targeted follow-up, not exhaustive search. Existing [P109 card](../papers/p109-belief-delegation-2026.md), [initial review](2026-12-05-human-attention-coordination.md), [adjudication](2026-12-14-m1-relevance-adjudication-p101-p110.md), and [attention gap](../research_gaps/2026-12-05-human-attention-transport.md) already record trust and order as possible confounds; the new contribution here is the explicit model sensitivity.
Biswas, Erlei and Gadiraju, CHI 2026 (April 13–17), DOI https://doi.org/10.1145/3772318.3790775. TU Delft [peer-reviewed metadata](https://research.tudelft.nl/en/publications/belief-updating-and-delegation-in-multi-task-human-ai-interaction/) and [repository record](https://repository.tudelft.nl/record/uuid:25fe789a-ff01-4df2-9ccb-1625f3ae63eb) identify final publication. [Institutional PDF](https://repository.tudelft.nl/file/File_bc1fb57a-6d72-424e-b727-c52ac7e80128), 24 PDF pages including repository material; inspected sections 4.1, 5.1 and appendix tables 6–11; page images at zero-based indices 9 and 18 checked. [Author HTML](https://arxiv.org/html/2602.01986v1) also accessible. No publisher-file byte comparison. No new identity or index relabeling.

## Method sensitivity
240 participants, 30 repeated trials each across three domains with domain-linked scripted accuracy, six counterbalanced orders; 480 transitions (two per participant). The paper's H1 is not PDC H1. Outcome is next-task initial belief about AI accuracy, not task completion or network latency.

| Model | Coefficient | SE | Approximate normal 95% interval |
|---|---:|---:|---:|
| Pooled OLS, clustered SE, Table 6 | 0.432 | 0.045 | [0.344, 0.520] |
| Participant random intercept, Table 2 | 0.296 | 0.043 | [0.212, 0.380] |
| Participant fixed effects / demeaned OLS, Table 9 | 0.041 | 0.050 | [-0.057, 0.139] |

Intervals = beta +/- 1.96 SE from rounded reported values; not exact source intervals or model refits. For a ten-point predictor contrast, multiply each by ten. Table 9 reports p=.414. The within-person estimate is compatible with zero; this does not establish equivalence, absence of carryover, or a significant difference between estimates (covariance unavailable). Pooled and random-intercept associations can combine between- and within-person variation; the fixed-effect specification removes stable participant-level differences but has only two transitions per participant and may be sensitive to measurement error, time-varying confounding and limited variation. Counterbalancing task order is not random assignment of previous posterior belief. No raw observations or code retrieved. No causal interpretation.

A possible future matched RQ1 comparison should distinguish participant-level and within-person variation in reliance, counterbalance interface/latency order, preserve task quality/review duties, and report carryover and period effects. A proposed analysis could separate participant-mean and person-centered belief predictors, while avoiding adjustment for post-treatment mediators when estimating total interface effects. This is a design consideration, not a selected model, protocol or criterion. Existing trust controls and ordinary asynchronous messaging remain plausible alternatives; novelty unestablished.

## Related uncounted lead
Same authors, [The Belief Update Gate](https://arxiv.org/abs/2608.20828), Aug 21 2026, arXiv:2608.20828. Abstract reports reanalysis of a dataset with 240 participants and 7200 trials, distinguishing unchanged reports from changes conditional on movement. Full HTML retrieval failed; peer review, exact dataset identity, analysis and license not verified. Do not count as independent observations or add to index; further inspection would be needed. No external code run, new scientific experiment, formal proof or independent replication.
