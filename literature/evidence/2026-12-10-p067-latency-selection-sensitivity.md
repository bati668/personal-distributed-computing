# P067 — latency fidelity and selection sensitivity

Date: 2026-12-10 JST. Milestone ID: 1 (open). Starting revision: `893022b14a56e3f164dfd547035e21ca78894817`. Routine methodological follow-up to the [existing P067 extraction](2026-12-04-cue-reliability-and-llm-latency.md) and [coverage audit](2026-12-06-rq-coverage-audit.md). Not a new paper, allegation of error, confirmatory analysis, or adopted protocol.

## Source and selection

Targeted public retrieval on 2026-12-10: '"The Impact of Response Latency and Task Type" Tan Messerschmidt 309 240 latency exclusions group 2026'; known DOI and author HTML; 'site:osf.io/367cw Tan latency task type dataset'. Include only the existing P067 work and its declared artifacts. [CHI 2026 publisher record](https://doi.org/10.1145/3772318.3790716), [author HTML v1](https://arxiv.org/html/2604.06183v1), sections 3.4, 3.5.1 and 4.2 inspected. The [author-listed OSF data](https://osf.io/367cw/) could not be opened by web retrieval; raw records, per-arm exclusion counts and dataset license not verified. The author-listed platform is https://github.com/AugmentMo/gpt-chatbot-emu; not downloaded or executed. No new paper identity; index unchanged.

## Method extraction and denominator accounting

The study assigns people to a 2 (task type) by 3 (target time-to-first-token) between-participant design, three tasks per participant with one aggregate post-task rating. Final group sizes pooled across task types: 79 at 2 s, 80 at 9 s, 81 at 20 s. The observed intervention is model-response onset delay, not WAN round-trip latency or asynchronous delegation.

Of 343 survey completers, 34 lacked valid logs due to the reported session-token handoff issue; the authors describe this as unrelated to assignment. Of 309 valid-log participants, 6 were removed for consent/attention/speeding reasons and 63 for median TTFT exceeding 120% of target. Thus 63/303 = 20.79% of the post-other-exclusion pool were removed by the fidelity rule (63/309 = 20.39% of valid logs); 240/309 = 77.67% retained overall from valid logs. The absolute median cutoffs are 2.4, 10.8, and 24 s, so the permitted additive overshoot is respectively 0.4, 1.8, and 4 s. This proportional rule has a stated perceptual rationale. It can nevertheless select different subpopulations when absolute runtime jitter matters; actual arm-specific exclusion rates are not established here.

## Conditional arithmetic illustration

Section 4.2 reports pooled usefulness ratings on a 1–7 scale, mean 6.19 at 2 s and 6.44 at 9 s. For illustration only, treat these rounded figures as ordinary unadjusted group means, with the reported retained group sizes. If k additional excluded people in the 9 s group had mean x and no change were made to the 2 s group, the illustrative 9 s mean would be (80*6.44+k*x)/(80+k). Its difference from 6.19 changes sign for x below 6.19-20/k. If the reported means are adjusted marginal estimates, this arithmetic is not their reconstruction.

| Hypothetical k | Assumed additional mean | Illustrative 9 s mean | Difference vs unchanged 2 s mean |
|---:|---:|---:|---:|
| 0 | n/a | 6.4400 | +0.2500 |
| 5 | 1 | 6.1200 | -0.0700 |
| 10 | 1 | 5.8356 | -0.3544 |

The k=5 illustration is deliberately extreme, not a plausible-rate estimate or an imputed dataset. It only illustrates that a small contrast can depend on unknown selection; the actual allocations, ratings, missingness and adjusted effect are unknown. No significance test, confidence interval, or causal correction is performed. The illustration cannot establish that the source conclusion changes. Local standard-library Decimal arithmetic executed:
```python
from decimal import Decimal as D
for k in (0,5,10):
    v=(80*D('6.44')+k)/(80+k)
    print(k,v,v-D('6.19'))
print(63/303,63/309,240/309)
```

## Relevance to PDC

For RQ1 retain assigned network/workflow condition separately from realized latency and fidelity. For RQ2/RQ3 keep failed recovery and noncompletion visible rather than dropping trials with timing overruns or missing traces. When ethically and technically possible, retain outcome data for all assigned trials and distinguish assignment-based estimates from explicitly labeled fidelity-conditioned estimates; document missingness, withdrawals and actual exposure by arm. For a later human-approved protocol, use objective equivalent-work correctness and human-blocked time, not perceived usefulness as its substitute. P067 supports attention to subjective latency perception, not an effect-size prior for a PDC WAN intervention. P034/P036/P037 remain endpoint-context evidence with their existing unresolved statistical caveats. This is a methodological recommendation, not a new evaluation gate or a published scientific claim.

No criteria, baselines, hypotheses or index changes. No PDC experiment, data reanalysis, independent reproduction, candidate execution or formal verification. Additional spending JPY 0.
