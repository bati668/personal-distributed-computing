# P021 — Shared-channel capacity and the limits of opportunistic compute scaling

Date: 2026-12-15 JST. Milestone ID: 1 (open). Starting revision: `d5fb0741d4b998154b69aedf2edb590982174a62`. Additional spending: JPY 0. Evidence class: targeted primary-source reinspection and conditional arithmetic, not an executed PDC experiment.

## Provenance and bounded question

Known-item query: "FemtoClouds Habak Ammar Harras Zegura 2015 scheduling network task input output transfer estimate execution remaining stay time PDF". Include the indexed IEEE CLOUD 2015 work only; exclude alternate copies and secondary summaries from the count. [DOI](https://doi.org/10.1109/CLOUD.2015.12), [university-hosted proceedings-format PDF](https://cse.buffalo.edu/faculty/tkosar/cse710_spring20/habak-cloud15.pdf), inspected 2026-12-15: introduction, Sections III.A–B and IV.A–B, Tables III–IV, Figures 3 and 5; rendered PDF pages 4–7 (one-based) checked. DOI printed in the paper; publisher-byte identity not checked. [P021 card](../papers/p021-femtoclouds-2015.md), [initial review](2026-12-03-offline-state-and-phone-resources.md), [prior throughput/receipt review](2026-12-10-p021-throughput-vs-recoverable-completion.md), and [adjudication](2026-12-12-m1-relevance-adjudication-p021-p030.md) already cover throughput versus recoverable task completion and churn. Today's distinct question is whether additional donated processors can overcome shared communication capacity for the published task mix. No new paper or depth upgrade.

## Method and counterevidence

Section III.A serializes input and result transfers on a shared wireless medium, with device-specific link capacity and departure constraints. Section III.B prioritizes computation per transferred byte. Section IV uses Poisson task and user arrivals; Table III gives 20 Mbps average available device bandwidth. Figure 3 shows useful compute throughput saturating as device presence/arrival increases and network utilization becomes high; Figure 5 varies chess input size with mean compute requirement and result size fixed. These are published simulations, not new measurements; a separate three-device Android prototype is reported in IV.C. The shared-channel bottleneck is explicitly known prior art.

## Conditional offered-load calculation

Use the nominal Table IV rates and sizes as a constructed four-class mixture; decimal MB and Mbps are assumed. Each task transfers its entire input and output once over one channel. No caching, compression, retries, control overhead, multicast, or data-local computation; all links have a fixed effective 20 Mbps in this illustrative model (the paper instead reports an average device bandwidth). These are assumptions for arithmetic, not a reconstruction of the simulator's random draws.

| Class | Offered tasks/s | Input + output MB/task | Offered MB/s | Offered MFLOP/s |
|---|---:|---:|---:|---:|
| Chess | 1 | 2.2 | 2.2 | 10 |
| Video game | 2 | 2.2 | 4.4 | 60 |
| Video processing | 1 | 4.125 | 4.125 | 60 |
| Compute intensive | 0.5 | 8.5 | 4.25 | 50 |
| Total | 4.5 | — | 14.975 | 180 |

For a fixed effective serial channel rate B (MB/s), any feasible sustained completed rates x_i must satisfy sum_i x_i (I_i + R_i) <= B, in the long-run with no free prepositioned work. With B=20/8=2.5 MB/s, the nominal full offered mix requires 119.8 Mbps, or 5.99 times the assumed channel capacity. If completion rates retain the exact offered proportions (x_i=f lambda_i), then f <= 2.5/14.975 = 0.166945 approximately (16.7%); proportion-preserving useful computation is at most 30.05 MFLOP/s. This is an idealized necessary bound, not an achieved result, universal completion bound, prediction for Figure 3, or new scientific threshold. Selective scheduling may change the composition, and variable link rates, workload distributions, cached inputs, extra channels, compression, overhead and retries invalidate or modify this calculation. Source-reported averages alone cannot establish a deterministic fixed link bound. No raw trace, artifact license, or fresh prototype reproduction checked.

## PDC implications

For a venue with many borrowed processors, count the data transfer path and the surviving result destination, not simply the number of devices or aggregate FLOPS. The original paper already anticipates communication saturation, so generic compute pooling or bandwidth-aware assignment is not novelty. A later matched comparison could disclose input residency, offered and completed mix, transfer and retry bytes, link sharing and recoverable user-visible outcomes. An apparent improvement caused only by dropping costly task classes or preloading uncharged state is not evidence of equivalent work. Existing local-first/cached execution and ordinary scheduling may suffice. Do not alter H1–H3, the fixed-version public fixture, evaluation criteria, baselines or licensing. No hypothesis promotion, formal proof, independent reproduction or executed scientific experiment.
