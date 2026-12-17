# P101 — household sensitivity and device-clock boundary

Date: 2026-12-17 JST. Milestone ID: 1 (open). Starting revision: `33ddc7e6d2875e210a34b52c28d46dc0bd40faee`. Additional spending: JPY 0.

## Identity, retrieval and selection

Finley and Soikkeli, Mobile Device Type Substitution, ACM IMWUT 2(1), article 8, March 2018, DOI [10.1145/3191740](https://doi.org/10.1145/3191740). Known-item query: "Finley Soikkeli Mobile Device Type Substitution 2018 coarsened exact matching simultaneous use panel total hours work devices 10.1145/3191740". [Aalto peer-reviewed metadata](https://research.aalto.fi/en/publications/mobile-device-type-substitution/) and [arXiv v1 PDF](https://arxiv.org/pdf/1803.09152) accessed; ACM DOI page inaccessible. Sections 2.2, 3.4–3.5, 4.1.1–4.1.3, 5.1 and Tables 5–6, 10–13 inspected; eight PDF page images (3, 7, 8, 9, 10, 12, 19, 20) inspected, one-based. No publisher-byte equivalence verified or depth upgrade. Same work as [P101](../papers/p101-mobile-device-substitution-2018.md); no new inclusion. Targeted follow-up, not an exhaustive search.

The [December 5 review](2026-12-05-device-substitution-review.md), [December 9 economic record](2026-12-09-pc-nonownership-benefit-attribution.md) and [December 14 adjudication](2026-12-14-m1-relevance-adjudication-p101-p110.md) already establish the ownership/usage distinction, different matching groups and non-additivity, and uncertainty around the tablet/PC estimate. This follow-up specifically examines the household restriction and whether aggregate device-hours identify human time.

## Household sensitivity: significance change is not a contrast test

The source analyzed a November 2016 opt-in US panel of 5,158 smartphone-active users, using coarsened exact matching and robust regression. Table 5 and Appendix Table 10 report different matched samples. Restricting to one-person households is intended to reduce possible shared-device measurement contamination, but also changes the sample and precision.

| Ownership exposure, total logged device hours/month | Match | Coefficient | SE | Approximate normal 95% interval |
|---|---|---:|---:|---|
| Tablet, full eligible group | M4 | 19.58 | 6.62 | [6.60,32.56] |
| Tablet, one-person households | M7 | 18.75 | 19.96 | [-20.37,57.87] |
| PC, full eligible group | M5 | 57.43 | 4.62 | [48.37,66.49] |
| PC, one-person households | M8 | 52.21 | 10.39 | [31.85,72.57] |

Inputs are Table 6 and Table 11; intervals are arithmetic approximations from rounded b +/- 1.96 SE, not original exact intervals or refitted models. The tablet point estimate changes by -0.83 hours/month while its SE becomes roughly 3.02 times larger. Losing statistical significance does not itself establish that the groups differ or that household sharing caused the full-group result. The PC association remains positive in the restricted analysis, but residual confounding and differing samples remain. No cross-estimate covariance, matched raw data, or formal contrast test available in this review; no causal statement or evidence of equivalence. The restriction also does not solve simultaneous use by one person.

## Logged device time versus unique elapsed time

Section 2.2 counts overlapping device sessions and omits screen-off use. Even a single-person household can have concurrent device sessions. For logged intervals A_i in a fixed observation window of duration T, let D=sum_i |A_i| and U=|union_i A_i|, aggregating each device's intervals by union first. Then max_i |A_i| <= U <= min(T,D); for two devices U=D-|A_1 intersect A_2|. Example (invented, not measured): two devices each log 60 minutes in a 120-minute window. D=120 minutes under both complete overlap and no overlap; U is 60 or 120 minutes respectively. Neither U nor D proves that a human was attentive or productive. Figure 2 also shows logged PC times above the 720-hour November window; no inference about any individual's actual attention can be made from this graph.

PDC implication: separately measure human-blocked time, unique observed session time, overlapping session time and resource-active time; associate required task outcomes with their task IDs rather than summing device logs. For an asynchronous workflow, a remote job may run while a person works elsewhere; device-hours alone cannot identify human time savings. These are interpretive measurement candidates under the existing RQ1 and vision, not new criteria, approved protocol, or evidence that PDC outperforms existing tools. No new hypothesis, experiment, independent reproduction, or major claim.

Limitations: raw panel data and final publisher full text not retrieved; occupational device monitoring rare, macOS excluded, one observation month, potential missing screen-off and unattended-screen time; no ownership removal assignment or matched knowledge-work outputs. No software or license adoption.
