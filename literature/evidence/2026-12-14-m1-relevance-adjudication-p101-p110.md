# M1 relevance adjudication P101–P110 and device-substitution estimands

Date: 2026-12-14 JST. Milestone ID: 1 (open). Starting revision: 5e4d2be0f6ac08fb6c767c635cad66680213b0b5. Additional spending: JPY 0.

## Selection and provenance

Continuation of [P091–P100](2026-12-13-m1-relevance-adjudication-p091-p100.md), not a new discovery search. Ten existing cards and their eight historical source-review records inspected at the starting revision; fresh primary-source follow-up for P101 and P106 only. Queries on 2026-12-14: `"Mobile Device Type Substitution" Finley Soikkeli 5158 ownership smartphone usage matching`; `"The Chubby lock service" sequencer lock delay USENIX Burrows`. No exhaustive retrieval denominator inferred. All ten provisionally included for bounded program relevance, not direct hypothesis confirmation or a new eligibility rule. No index changes, no duplicate works added. Distinguish publisher metadata, manuscript access, and published-section access.

| ID | Identity / existing access | Reason for provisional inclusion and competing explanation | Limitation |
|---|---|---|---|
| P101 | [10.1145/3191740](https://doi.org/10.1145/3191740); author manuscript, fresh Tables 5–6 inspection | PC ownership and usage are distinct; device substitution may not preserve activity | Observational single-month panel; not work outcomes |
| P102 | [10.1177/14614448231209475](https://doi.org/10.1177/14614448231209475); published sections, historical review | Device modality may change decision quality independently of network latency | Two online experiments, 116 and 241 completers; not PDC |
| P103 | [10.1145/2037373.2037440](https://doi.org/10.1145/2037373.2037440); published-format sections, historical review | Input friction may dominate end-to-end task time | 30 analyzed workers, historical devices; no external keyboard/AR comparison |
| P104 | [10.1145/2742647.2742656](https://doi.org/10.1145/2742647.2742656); published sections, historical review | Speculative interaction offers non-generative-AI latency mitigation (RQ1) | Cloud gaming, not equivalent knowledge-work quality |
| P105 | [10.1145/3701717.3730541](https://doi.org/10.1145/3701717.3730541); accepted manuscript, historical review | Durable actor state decouples execution worker lifetime (RQ2/RQ3) | AWS Lambda/DynamoDB authority remains; no disconnected device. Journal extension counted once |
| P106 | [OSDI 2006](https://www.usenix.org/legacy/events/osdi06/tech/burrows.html); published HTML, fresh sections 2.4 and 2.8–2.9 | Receiver-enforced fencing and explicit uncertain-authority handling (RQ2/RQ3) | Data-center coordination; no verified DOI, not arbitrary external-effect atomicity |
| P107 | [10.1145/3772318.3790655](https://doi.org/10.1145/3772318.3790655); author manuscript, historical review | Confirmation schedules may improve task time independently of network latency (RQ1) | 48 people, scripted error conditions, nested repeated trials |
| P108 | [10.1145/3772318.3791673](https://doi.org/10.1145/3772318.3791673); author manuscript, historical review | Shared planning documents enable interleaved work (RQ1) | Lab n=16, field n=7; changed activity shares not equivalent-quality completion |
| P109 | [10.1145/3772318.3790775](https://doi.org/10.1145/3772318.3790775); author manuscript, historical review | Belief carryover and trust confound delegation (RQ1) | 240 participants, 7200 repeated trials; scripted task-domain/accuracy coupling |
| P110 | [10.1007/11527886_59](https://doi.org/10.1007/11527886_59); published-format sections, historical review | Bounded notification deferral is established prior art (RQ1) | Retrospective email calculation, two-person case; no AI productivity or offline-delivery trial |

Historical method provenance: [P101–102](2026-12-05-device-substitution-review.md), [P103](2026-12-05-workspace-cost-and-input.md), [P104](2026-12-05-outatime-screening-pilot.md), [P105](2026-12-05-histrio-authority-boundary.md), [P106](2026-12-05-fencing-receiver-boundary.md), [P107](2026-12-05-confirmation-scheduling-h1.md), [P108–109](2026-12-05-human-attention-coordination.md), [P110](2026-12-06-bounded-deferral.md).

## P101 fresh audit

[Aalto peer-reviewed metadata](https://research.aalto.fi/en/publications/mobile-device-type-substitution/) and [arXiv v1](https://arxiv.org/pdf/1803.09152) (20 pages; page images 9–12, one-based, checked). Final publisher byte equivalence not verified. US opt-in smartphone-active panel, November 2016, n=5158 before matching; coarsened exact matching and robust regression. Table 5 lists different matched samples M2/M3/M5, with Users column 178/1218/1234. The manuscript's discussion of M2 on p. 8:11 instead gives n=148; no raw data or explanation verified. Do not resolve by guessing. The estimates below come from Table 6, not the PDC hypotheses (the paper has its own H1–H5 numbering).

| Ownership exposure / measured outcome | Coefficient h/month | SE | Approximate 95% normal interval |
|---|---:|---:|---:|
| Tablet / PC use (M2) | -0.92 | 11.94 | [-24.32, 22.48] |
| PC / smartphone use (M3) | -13.02 | 3.26 | [-19.41, -6.63] |
| PC / summed device use (M5) | 57.43 | 4.62 | [48.37, 66.49] |

Intervals computed from reported rounded values as coefficient +/- 1.96 times SE, not exact source confidence intervals or re-estimated models. Tablet result is imprecise, not evidence of equivalence or proof of no substitution. M3 and M5 use different matches/covariates (Table 5 footnote b); their coefficients cannot be added or subtracted to identify transferred or newly created work. Summed device hours may include simultaneous use; no causal interpretation of removing a PC or productivity. Standard errors describe estimate uncertainty, not direct measurement of individual treatment-effect heterogeneity. No raw panel data or executable artifacts inspected, no license adoption.

## P106 fresh audit

[USENIX HTML](https://static.usenix.org/events/osdi06/tech/full_papers/burrows/burrows_html/) sections 2.4, 2.8–2.9: advisory fencing requires cooperation by the receiver. The client's conservative lease estimate can lapse before actual server expiry. Client cache is cleared and API calls wait during uncertainty; the default lease extension is 12 s and default grace period 45 s, not an offline availability guarantee. Safe and expired events distinguish resumption from lost authority. This is source design evidence, not newly measured timing. For PDC, local recoverable work and authority to perform an external action should remain distinct when a connection is lost. Existing [fencing review](2026-12-05-fencing-receiver-boundary.md) remains intact.

## Decision delta

The contiguous P001–P110 series now has provisional relevance judgments (110 distinct indexed works, not 110 uniformly source-verified works). The first 100 remain the original finite tranche; this supplemental tranche does not change the closure criterion or force closure. Current index: 202 rows; 162 distinct populated DOI strings; 161 full_text_relevant_sections labels and 41 manuscript-plus-metadata labels; first 100: 81/19. Uniform verified-relevant count remains unknown. Human decision on the [closure packet](2026-12-12-m1-closure-decision-packet.md) remains pending. No scientific experiment, reproduction, formal proof, criteria change, or major claim.
