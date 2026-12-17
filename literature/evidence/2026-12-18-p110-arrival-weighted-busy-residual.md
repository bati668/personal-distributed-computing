# P110 — Busy-episode duration versus arrival-weighted remaining time

Date: 2026-12-18 JST. Milestone ID: 1 (open). Starting revision: `06f9e9570c7ba1096e66d6622a7f3270b1918525`. Additional spending: JPY 0.

## Source and targeted selection

Queries: `"Balancing Awareness and Interruption" Horvitz Apacible Subramani notification deferral 2005 busy context duration`; `"Balancing Awareness and Interruption" notification deferral email four minutes busy time`. Accessed 2026-12-18: [proceedings-format PDF](https://www.interruptions.net/literature/Horvitz-UM05b.pdf), [author page](https://erichorvitz.com/bdef_studies.htm), [Microsoft Research metadata](https://www.microsoft.com/en-us/research/publication/balancing-awareness-interruption-investigation-notification-deferral-policies/?lang=fr-ca), [INIST metadata](https://pascal-francis.inist.fr/vibad/index.php?action=getRecordDetail&idt=17096552&lang=en). DOI 10.1007/11527886_59; resolver inaccessible this run. PDF sections 2.1–2.3 and page images 433–436 inspected. Same work as [P110](../papers/p110-bounded-deferral-2005.md), no new identity. This is a targeted follow-up, not a systematic discovery search; retrieval denominator unknown.

The [original review](2026-12-06-bounded-deferral.md) and [transport fixture](../research_gaps/2026-12-06-bounded-deferral-transport-fixture.md) already cover correlated availability and deadlines. The [P151 checkpoint review](2026-12-15-p151-release-interval-residual-wait.md) already derives the inspection-bias formula. This iteration applies that established reasoning to P110's reported busy-episode moments and explicitly separates its three studies. No new mathematical novelty or independent gap count.

## Source conditions and estimands

Section 2.1 uses five hours of recorded office activity labeled by two participants; mean episode lengths reported as 21 and 202 seconds, and mean remaining times under a random-arrival assumption as 11 and 101 seconds. The printed summaries alone do not identify the sampling weights or duration variance. Sampling an episode uniformly and then choosing a uniform position gives half the episode mean, whereas sampling a uniform busy-time instant gives length-biased sampling. Both are legitimate for different questions.

Section 2.2 is a different dataset: 113 office users, 4,803 rule-defined busy episodes during three business days, 10:00–16:00 while active at desktops. Reported episode mean 43.12 s, SD 51.79 s. Section 2.3 is a separate retrospective email case with two users during one business week. Its reported reduction in busy-time alerts under a four-minute cap is not a measured change in productivity, and does not identify a time-weighted residual distribution for the 113 users. The paper notes that measuring each episode from its beginning yields a per-episode upper bound; that does not imply that an unweighted episode mean bounds the time-weighted mean.

## Conditional arithmetic (not new measurements)

Let L_i denote complete positive busy-episode lengths. For a uniformly sampled time point over the concatenated busy person-time, conditional on its episode, the remaining time is uniform on [0,L_i]. The sampling weight is L_i/sum(L_j). Thus the mean remaining time is sum(L_i^2)/(2 sum(L_i)) = (mu^2 + sigma^2)/(2 mu), using population-denominator variance. Applying this formula to the rounded Section 2.2 moments gives:
- Uniform episode then uniform position: 43.12/2 = 21.56 s.
- Uniform busy person-time: (43.12^2 + 51.79^2)/(2*43.12) = 52.6616 s.
- Ratio 2.44256. If printed SD instead uses sample denominator, multiply its square by 4802/4803, giving 52.6551 s.

This is a conditional descriptive calculation from aggregate moments, not a re-estimation of participant behavior, a bound on actual AI-agent alerts, or reproduction of Section 2.1 or 2.3. It assumes complete observed intervals and constant arrival intensity per busy person-second; censoring, participant heterogeneity, task-dependent arrivals, and correlated alert generation can invalidate that mapping. The SD convention and raw traces are unverified. No quantiles or fraction exceeding a specific deadline can be recovered exactly from only these moments.

## Implication for RQ1

For the same task and review obligations, compare an ordinary durable notification scheduler with bounded deferral to the candidate. Keep actual request-arrival times and busy/free traces paired, and distinguish episode-weighted, person-time-weighted, and actual-request-weighted outcomes. Capture request eligibility, intentional deferral, transport availability, delivery, review, correction and task completion separately. A reduction in interruptions can be obtained without generative AI in the timing policy; an advantage disappearing under that comparator would challenge a PDC-specific scheduling contribution. These are measurement candidates, not adopted baselines, thresholds or protocol changes.

No participant logs, source code or software license verified. No experiment, formal proof, independent reproduction or major claim.
