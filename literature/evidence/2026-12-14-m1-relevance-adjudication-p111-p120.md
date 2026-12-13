# M1 supplemental relevance adjudication P111–P120 — interruption semantics

Date: 2026-12-14 JST. Milestone ID: 1 (open). Starting revision: 69dfcef6805c5787ece87bcd0512b1f483ee9789. Additional spending: JPY 0.

Continuation of [P101–P110](2026-12-14-m1-relevance-adjudication-p101-p110.md); no new discovery census. Read ten indexed paper cards and six historical method-review records. Fresh source follow-up for P112 and P115 only. Queries: "Queueing systems with different types of server interruptions" Fiems Maertens Bruneel pdf; "Computing the Effects of Operator Attention Allocation" Crandall pdf interaction time. All ten provisionally included for bounded program relevance, not direct validation or uniformly verified relevance. No duplicate index entries, no change in depth labels.

| ID / DOI | Prior-art relevance and competing explanation | Access and limitation |
|---|---|---|
| P111 / 10.1109/TSMCA.2005.850587 | Supervisory fanout and neglect tolerance (RQ1); attention capacity already modeled | Historical published-format review; eight real-robot participants, domain-specific |
| P112 / 10.1109/TSMCA.2010.2084082 | Intervention changes operator service costs; subjective burden and score differ (RQ1) | Fresh published-format pp.394–395; small counterbalanced simulated task; no raw data |
| P113 / 10.1145/1240624.1240730 | Task context restoration and interruption costs (RQ1/RQ2) | Historical published-format review; 27 employees, observational window-based proxies |
| P114 / 10.1145/1124772.1124805 | Activity roaming and application-specific state (RQ2) | Historical published-format review; 16 CS graduate students, no completion timing, file roaming unfinished |
| P115 / 10.1016/j.ejor.2007.05.010 | Resume/restart and fixed versus redrawn demand affect interruption cost (RQ1–RQ3) | Fresh manuscript equations and Fig.1, journal version not verified; analytical rather than empirical |
| P116 / 10.1145/1534903.1534907 | Shared-terminal activity restoration (RQ2/RQ3) | Historical published-format review; mock-ward qualitative evaluation, six clinicians in later workshops |
| P117 / 10.1145/1040830.1040855 | Task associations and context restoration predate AI (RQ2) | Historical published-format review; no real-work user study at publication |
| P118 / 10.1007/978-0-387-35607-5_2 | Abstract task descriptors across heterogeneous environments (RQ2) | Historical manuscript review; prototype, no controlled overhead measurement |
| P119 / 10.1109/TSMCC.2006.871588 | Resource-aware task adaptation with switching cost (RQ2/RQ3) | Historical published-format review; synthetic preferences and single laptop case |
| P120 / 10.1109/SASO.2007.35 | Forecast-aware placement; gains depend on prediction quality (RQ2/RQ3) | Historical manuscript review; synthetic utility, no direct user study |

Historical evidence: [P111–112](2026-12-06-shared-operator-attention.md), [P113](2026-12-06-review-context-and-interruptions.md), [P114–115](2026-12-06-activity-roaming-interrupted-service.md), [P116–118](2026-12-06-aura-abc-tasktracer.md), [P119](2026-12-06-aura-adaptation-evaluation.md), [P120](2026-12-06-anticipatory-and-isr-method-audit.md).

## P115: analytical specialization, not an experiment

[Manuscript mirror](https://static.aminer.org/pdf/PDF/000/213/484/system_contents_versus_system_delay_for_discrete_time_queueing_systems.pdf), 10 pages, visual checks pp.2–4 and 7 (one-based). [Ghent institutional metadata](https://biblio.ugent.be/publication/624791) confirms authors, journal, volume, pages and DOI; institutional PDF is restricted, no license listed, title has a spelling error in metadata. Mirror filename unrelated but internal title and authors match. No version equivalence or redistribution right established. Existing Fig.1 compares fixed availability 80%, gamma demand mean 20 and SD 40, exponential outages, differing outage scales and nondisruptive probabilities. The following is a separate illustrative substitution into Eqs.2 and 4, not a reproduction of Fig.1 or a measured PDC result.

Use exponential active service demand X with mean 10 minutes, all interruptions disruptive, Poisson interruption rate r per active minute, independent exponential outage duration with mean 1/(4r) minutes, no idle/waiting queue or external effects. The nominal alternating-resource availability is always 0.8 (not a measured success rate). With transform S(z)=1/(1+10z), Eq.2 (redraw demand on restart) yields E[T]=12.5 minutes; Eq.4 (retain the originally drawn demand but discard progress on restart) yields E[T]=12.5/(1-10r) for 0<r<0.1. At r>=0.1 the positive exponential moment of X diverges; the fixed-demand expectation is infinite. This does not mean every individual job never finishes. Arithmetic:

| r per active minute | Mean outage min | Redrawn mean min | Fixed-demand restart mean min |
|---:|---:|---:|---:|
| 0.02 | 12.5 | 12.5 | 15.625 |
| 0.05 | 5 | 12.5 | 25 |
| 0.09 | 2.7778 | 12.5 | 125 |
| 0.10 | 2.5 | 12.5 | infinite |

Same nominal availability, different interruption frequency and restart semantics. Redrawing work demand is not intrinsically invalid (e.g. stochastic independent execution of a fixed task could justify it), but cannot be silently substituted for persistent task difficulty. In future comparisons distinguish task-level difficulty, attempt-level stochastic runtime and restored progress; match task identity and output quality; retain failed attempts and interrupted elapsed time. See existing [resume/restart gap](../research_gaps/2026-12-06-resume-versus-restart-context.md), which already identifies resampling and fixed-task controls. This example only illustrates sensitivity; no new gap or threshold claimed. Actual interruptions, recovery costs and demand distributions are unmeasured; no simulation, code execution, queue-delay prediction, or proof of PDC effectiveness.

## P112: subjective burden versus performance

[Author-hosted IEEE-format PDF](https://faculty.cs.byu.edu/~crandall/papers/Crandall_tsma2011.pdf), pp.394–395 visually checked. Study 2 uses 12 participants across Manual, Guided, Auto conditions. Source reports no significant score difference (F(2,33)=0.50, p=0.609), but lower subjective workload in Auto, omnibus ordered-logit chi-square(2)=6.98, p=0.0305. Eight of twelve preferred Guided, eight of twelve ranked Auto last. The workload measure was ordinal self-report (1–5), not objective completion quality. Repeated participant structure and model adjustment cannot be independently checked without raw data; do not interpret non-significance as equivalence, or lower subjective workload as increased productivity. PDC should distinguish perceived effort, compliance, and quality-checked outcomes; this is established prior art, not H1 evidence from a PDC experiment.

## Decision delta

P001–P120 contiguous provisional relevance decisions now documented. Index remains 202 entries, 162 distinct populated DOI strings, 161 full_text_relevant_sections and 41 manuscript-plus-metadata labels; first 100 81/19. Uniformly verified-relevant count unknown. No index or policy changes. [M1 closure decision](2026-12-12-m1-closure-decision-packet.md) remains with the human. No scientific experiment, formal proof, independent reproduction, new comparator adoption or major publication.
