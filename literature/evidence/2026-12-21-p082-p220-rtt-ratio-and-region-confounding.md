# P082/P220 — RTT normalization and region-dependent quality confounding

Date: 2026-12-21 JST. Milestone ID: 1 (open). Starting revision: `92eb222b61a58cc809b8f1c8f6524c1a2cb104a2`. Additional spending JPY 0. Targeted source review and algebraic illustration, not an experiment.

## Search and selection

Known-item queries: `"Protocol-agnostic method for monitoring interactivity time in remote desktop services" TeCLA timeout false positives input grouping calibration`; `"Evaluation of RTT as an estimation of interactivity time" Arellano RTT sampling timeouts interactivity 2023`. Both works are already indexed: P082 DOI 10.1007/s11042-021-10708-3 (2021) and P220 DOI 10.1109/ITNAC59571.2023.10368539 (2023). No new work, no depth upgrade. Read P082 publisher HTML sections 4–5.2 and P220 institutional metadata and accepted-manuscript extracted text sections IV–VI, especially Figure 8 discussion. Screenshot requests for P220 PDF pages 4 and 5 (zero-based 3 and 4) failed due to inaccessible URL; no visual verification of its figures. No raw observations obtained. Prior [RTT review](2026-12-16-p220-rtt-proxy-method-review.md), [denominator](2026-12-16-p082-p220-interaction-denominator.md), [artifact review](2026-12-16-p082-tecla-artifact-availability.md), and [dual-agent clock review](2026-12-16-rq1-teclae-dual-agent-access-and-clock-boundary.md) already cover correlation, missingness, overhead and clock alignment; this follow-up addresses a different issue (ratio interpretation and quality confounding).

## P082: region comparison and sign discrepancy

[Publisher HTML](https://link.springer.com/article/10.1007/s11042-021-10708-3), §5.2, reports 2019 WorkSpaces measurements with Windows 10, 1 vCPU, 2 GB RAM, 10 GB disk, client 2.5.6.1183, campus thin client with 60 Hz display. Input and target visual response were scripted. Extracted textual values, milliseconds:

| Region | Mean RTT | Approximate upper bound covering 80% of interactivity samples |
|---|---:|---:|
| Ireland | 65 | 350 |
| Northern Virginia | 119 | 370 |
| Oregon | 181 | 459 |
| Sydney | 381 | 638 |

The paper's prose states Northern Virginia's mean RTT is 54 ms lower than Ireland's, whereas the listed values give 119 - 65 = +54 ms. The neighboring explanation expects worse response for the US location, consistent with the arithmetic direction rather than that sentence. No author correction checked; this is a textual sign discrepancy, not a claim about raw data or misconduct. The Irish response summary is from a week (Figure 16), whereas the regional comparison refers to a day (Figure 17); the table combines those separately reported summaries and must not be used to infer a controlled slope or a paired effect. Figure images not independently digitized.

For Northern Virginia, the authors report around 0.180 Mb/s downstream versus 0.220 Mb/s elsewhere and qualitatively worse image quality. The relative throughput difference from those rounded values is about -18%. They propose compression and hardware as explanations. These are not controlled causal findings, nor evidence that the region's task quality was equivalent. Compression, server resources and protocol choices can change visual quality and responsiveness independently of RTT. No source trace or original TeCLA executable acquired; license and runtime feasibility remain unverified (see prior artifact review).

## P220: normalized-response interpretation

[Institutional metadata](https://academica-e.unavarra.es/entities/publication/320a39f8-64c3-48ab-9afd-eb44231bb326), [accepted manuscript](https://academica-e.unavarra.es/bitstreams/094bb570-bb2b-4d91-ae7e-9c4a6afa3445/download#page=3). Six-month observational study, 47 users, 11 offices, 424,998 measured interactions, not a count of independent users or all attempted actions. Figure 8 discussion describes normalized interactivity time T/R, where R is sampled RTT. The authors report a concentration near 5 RTTs for the 30–50 ms band. The declining ratio as RTT increases is not by itself evidence that the marginal response penalty increases, decreases, or changes regime.

Algebraic diagnostic only: suppose T = R + C with constant non-network delay C = 150 ms and R > 0. Then T/R = 1 + C/R, and its derivative is -C/R^2, whereas dT/dR = 1 at every RTT. Illustrative values (not paper data):
- R=20 ms: T=170 ms, T/R=8.5.
- R=100 ms: T=250 ms, T/R=2.5.
- R=200 ms: T=350 ms, T/R=1.75.

The ratio falls despite a constant marginal penalty. If C instead varies independently of R with finite variance, then Var(T/R | R=r) = Var(C)/r^2; narrowing of a normalized distribution at higher RTT can arise from scaling alone. This is a conditional identity under the toy assumptions, not a fitted model, proof of the actual data-generating process, or claim that P220's broader conclusions are invalid. Its observational correlations and quality limitations remain as previously recorded. An independently sampled RTT also need not equal the request's actual network contribution.

## Implication for RQ1

In a later approved matched study, estimate differences in user-blocked and quality-checked task completion times across imposed RTT levels, rather than interpreting ratios or correlations as causal latency sensitivity. Report visual fidelity/usability, task correctness, server/codec/client settings and failures; equivalent quality matters for remote desktop as well as AI output. An optimized interactive system or non-AI asynchronous submission may account for apparent benefit. Distinguish a reduction in absolute response time, marginal latency sensitivity, and ratio to RTT. These are diagnostic considerations within [existing gap](../research_gaps/2026-12-04-interaction-observation-gaps.md), not a new metric requirement, approved protocol, selected baseline or novelty claim. No PDC experiment, source-data reanalysis, formal verification, independent reproduction, hypothesis promotion or H3 prerequisite.
