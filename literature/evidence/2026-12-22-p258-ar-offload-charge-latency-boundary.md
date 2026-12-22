# P258 — Smartphone charge and capture-to-pose boundary in edge AR

Date: 2026-12-22 JST. Milestone ID: 1 (open). Starting revision: `563b911757c4e426d5ee7d3baf1767724edde6c0`. Evidence class: targeted literature screening and descriptive arithmetic, not a PDC experiment.

## Search and identity
Queries (2026-12-22): "mobile augmented reality split rendering smartphone energy power measurement edge remote rendering motion to photon latency paper"; "augmented reality split rendering mobile device power consumption edge cloud local rendering evaluation paper 2024 2025"; "mobile augmented reality edge offloading rendering energy measurement smartphone EdgeXAR paper"; exact-title energy/PDF query. Selected this journal article for its within-device local/remote charge contrast and disclosed codec bottleneck. Other hits were not method-screened or counted. No exhaustive search denominator claimed.

### 1. An Edge Cloud Based Coordination Platform for Multi-user AR Applications
Balázs Sonkoly, Bálint György Nagy, János Dóka, Zsófia Kecskés-Solymosi, János Czentye, Bence Formanek, Dávid Jocha, Balázs Péter Gerő; JNSM 32:40, 1 April 2024; DOI [10.1007/s10922-024-09809-9](https://doi.org/10.1007/s10922-024-09809-9).
[Publisher HTML](https://link.springer.com/article/10.1007/s10922-024-09809-9); [publisher PDF](https://link.springer.com/content/pdf/10.1007/s10922-024-09809-9.pdf); [institutional mirror record](https://real.mtak.hu/206364/). Inspected sections 1, 5, 6.1–6.3 and 7, tables 1–2; checked PDF page images 14, 16 and 19 (printed one-based numbers). PDF article CC BY 4.0; not a license clearance for the code or data. HTML table detail endpoints failed; PDF supplied the exact table values. Section 1 identifies a 2023 conference precursor; count the family once. Pinned index had neither DOI nor normalized title nor Sonkoly/coordination-platform entry. No separate entry for conference precursor or mirror.

## Method and reported observations
The prototype relocates localization/mapping rather than entire graphics rendering. Two phones (iPhone 12 Pro, Huawei P30 Pro) use Wi-Fi; reported mean RTT is 26 ms to Frankfurt AWS and 2 ms to local edge. The latency comparison includes distinct video resolutions (1280x720 vs 1280x960), nominal 30 FPS and 3.5 Mbps target. Capture-to-pose is not display motion-to-photon. Selected configurations use LSD-SLAM or ROVIOLI; timing includes codec, streaming, processing and platform overhead. Accuracy uses robot-controlled trajectories; human-motion reference is local ARKit/ARCore rather than independent physical truth. Section 6.2 reports divergence on the complex robotic path.

Table 2, 15-minute runs, charge in mAh (not joules):
| Device | Local | Remote | Relative reduction (derived) |
|---|---:|---:|---:|
| iPhone 12 Pro | 223 | 159 | 28.70% |
| Huawei P30 Pro | 252 | 248 | 1.59% |

Derived calculation: (local-remote)/local. No uncertainty or significance claim: section 6.3 does not specify replication count, uncertainty, voltage trace, meter details or matched accuracy in these charge rows. No system-wide energy measurement inferred. Authors attribute the smaller Android benefit to unoptimized CPU-side rendering; causal isolation is not demonstrated.

Section 6.1 reports encoding times about 7.27 and 72 ms (iOS and Android respectively), with Android three-frame batching and distinct resolutions. Device/OS/codec effects are confounded. The iOS edge LSD-SLAM capture-to-pose average is described as around 50 ms, not a bound or AR display delay. Testbed minimized interference and constrained client count, so no mobile WAN generalization.

## Provisional inference and competing explanation
For a matched workload, endpoint energy savings require avoided local computation to outweigh extra encoding, radio, decoding, local correction and related costs (all measured at a common energy boundary). Endpoint savings alone do not imply lower total energy across glasses, phone, edge and network. Equivalent output/pose quality is needed; remote tracking accuracy, codec and resolution differences can explain observed contrasts. This is an endpoint resource accounting observation, not a new acceptance threshold, adopted design, or validated gap. No new prerequisite to the fixed H3 fixture, and no H1–H3 verification.

No execution, data download, or license adoption. Raw per-run power/voltage traces, full artifact revision, and dependency/data licensing were not established. Next targeted question: find measurements that include both endpoint and infrastructure energy under matched visual quality, without counting already indexed works. No need to repeat this source review absent new evidence.
