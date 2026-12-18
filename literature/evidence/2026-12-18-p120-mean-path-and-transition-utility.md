# P120 — Expected-resource path versus expected transition utility

Date: 2026-12-18 JST. Milestone ID: 1 (open). Starting revision: `0a595465a519062ea3ff41c22c8a973fc6320fb1`. Additional spending: JPY 0.

## Targeted search and identity

Query: "Poladian Garlan Shaw Leveraging Resource Prediction for Anticipatory Dynamic Configuration 2007 switching cost prediction error SASO". Include the already indexed primary work for a specific unresolved approximation question; do not count another manuscript or listing. [CMU publication database](https://acme.able.cs.cmu.edu/pubs/show/?keyword=dynamic-configuration) confirms IEEE SASO 2007, pp. 214–223, July 8–11, DOI [10.1109/SASO.2007.35](https://doi.org/10.1109/SASO.2007.35). DOI redirect unavailable in this pass. [Ten-page author-hosted proceedings manuscript](https://acme.able.cs.cmu.edu/pubs/uploads/pdf/predictive_configuration_16_marked.pdf) retrieved; visually inspected PDF pages 4, 7, 8, 9 (one-based); page 5 image failed, but text available. Publisher-byte equivalence, code, profiles, raw trials and software license not verified. No depth-label upgrade. Prior [paper card](../papers/p120-aura-anticipatory-2007.md), [method audit](2026-12-06-anticipatory-and-isr-method-audit.md), [forecast gap](../research_gaps/2026-12-06-forecast-error-and-suspend-cost.md), and [P187 forecast-bound audit](2026-12-11-p187-forecast-bound-vs-realized-error.md) establish related but distinct questions.

## Specific method boundary

Sections 4.1 and 4.2.2: the switching term is indexed by consecutive supplier assignments; the full-search method branches over forecast resource scenarios, whereas the practical limited-depth method uses a deterministic expected resource path for the remaining horizon. Section 5 uses a laptop, two resource dimensions (CPU and bandwidth), six profiled applications, synthetic preferences, 25 periods, and four policies compared under matched conditions in 1,000-trial experiments. The prediction spread parameter ranges from 1% to 33% of the mean. The reported relative incremental-utility gain is not a task-speed ratio. Table 1 reports one decision's timing, not realized migration cost or durable completion. Section 6.3 notes sensitivity to preferences and switching penalties and omission of resources such as battery. The earlier audit records the unexplained eight supplier assignments despite three alternatives per service; no attempt to silently correct this.

## Analytical counterexample to substituting a mean resource path

Question: can replacing the stochastic tail by its mean reverse a decision when successful completion requires crossing a capacity threshold? Consider a deliberately reduced one-window tail with an irreversible prior choice, not a run or reconstruction of Aura. A safe option returns six utility units irrespective of the uncertain resource (uses a separate resource); a risky option requires 100 capacity units, returns ten if capacity is at least 100 and zero otherwise, and pays one unit of preparation/switching cost in either outcome. Assume identical semantics when successful, a fixed decision before realization, no later recourse, no other costs. Compare two possible capacity laws with identical mean 100: deterministic 100, or 0 and 200 with equal probability.

| Tail law | Mean capacity | Safe net utility | Risky utility evaluated at mean | Risky expected net utility |
|---|---:|---:|---:|---:|
| Deterministic | 100 | 6 | 9 | 9 |
| Two-point | 100 | 6 | 9 | 4 |

For the two-point case the risky action has expected net utility 0.5*10 + 0.5*0 - 1 = 4. A mean-path proxy selects risky in both laws, while expected utility selects safe in the second; the expected utility shortfall relative to safe is two units. In general if p is the probability of meeting the threshold, the risky expected utility is 10p - 1; it beats safe only for p > 0.7. This is a hand-derived decision illustration; no fitted probabilities, execution, formal verification, or measured PDC gain. It does not imply that P120's actual limited-depth algorithm makes this particular decision, since its information, time granularity, ability to reconfigure and utility functions differ. With recourse, the decision and payoffs must be modeled again. The synthetic threshold example is not a new scientific acceptance threshold.

## Provisional comparison implication

The existing forecast gap already calls for matched information and realized switching costs. Refine that question by checking the probability of crossing a deadline/working-set threshold, not just point prediction error; compare mean-path approximation against scenario-aware and reactive/no-switch comparators with the same action timing, preparation/custody costs, and permitted recourse. For H2/RQ2 and H3/RQ3, distinguish utility, semantically correct continuation and durable/authoritative results. The rationale for added complexity weakens if existing forecast-aware placement plus ordinary checkpoints achieves equivalent outcomes. No new baseline, policy, threshold, major claim, hypothesis promotion or experiment. Existing gap remains provisional; no separate paper registration.
