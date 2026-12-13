# P050 — Proceedings-copy and artifact audit

Date: 2026-12-13 JST. Milestone ID: 1 (open). Starting revision: `885aba6c95e01fe8bc4eb5a659f44f94024eb23e`. Additional spending: JPY 0. Known-item source remediation; zero new distinct works.

## 1. P050 SkyServe

Search strings: "SkyServe Serving AI Models across Regions and Clouds with Spot Instances EuroSys 2025 pdf Mao Berkeley final proceedings skyserve"; "SkyServe Mao EuroSys 2025 paper pdf artifact spot obtainability github sky serve 3689031.3717459". Accessed 2026-12-13. Selection follows the previous iteration and the residual first-100 source-depth queue. [DOI](https://doi.org/10.1145/3689031.3717459). [Berkeley report landing page](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2025/EECS-2025-227.html); [PDF](https://www2.eecs.berkeley.edu/Pubs/TechRpts/2025/Archive/EECS-2025-227.pdf); [DBLP](https://dblp.org/rec/conf/eurosys/MaoXWCGBYSS25).

The December 31, 2025 university archive contains a three-page front matter and a 17-page EuroSys proceedings-formatted paper (printed pp.159–175), with matching DOI, conference imprint, pagination and ACM artifact badges. Visually inspected PDF pages 4, 13, 14 and 20 (one-based), and parsed sections 4–5 and appendix. Upgrade the administrative depth to full_text_relevant_sections on this evidence; byte identity to the ACM-hosted file was not established. The wrapper abstract reports maxima; the embedded conference abstract reports averages. Do not treat them as distinct works or interchangeable estimands.

Section 5.1: four simultaneous-comparator AWS experiments, roughly 22 hours total, 133k requests, reported historical total expenditure USD 4.1k. Setups use Llama-2-70B/vLLM on eight A10G GPUs per replica and OPT-6.7B/SpotServe on four T4 GPUs per replica. The baseline region's launch obtainability separates 91–100% from 45–46% scenarios. Request deadlines 100 and 20 seconds respectively; preemption retry time is included. Real deployments here are within AWS; cross-provider trace experiments are different evidence.

Figure 9 (printed p.168), Llama-2-70B, volatile condition:

| System | Request failure rate | Cost relative to all-on-demand |
|---|---:|---:|
| SkyServe | 0.62% | 59% |
| AWS ASG | 36% | 78% |
| AWS Spot | 94% | 37% |
| MArk | 79% | 42% |

These are figure labels, not a new PDC measurement. Lower spend of AWS Spot/MArk partly reflects unserved demand; costs alone cannot rank equivalent service. The paper reports dynamic fallback contributes 26–31% of total cost (p.169). SkyServe combines regional diversity and dynamic on-demand backup; single-region comparators do not isolate those components. Four runs do not provide independent per-request replicates for a population inference. Section 4 describes abort and resend; it does not demonstrate durable arbitrary workflow state, exactly-once effects, or offline human work. A proposed PDC comparison should retain failed tasks and distinguish request completion from durable and authoritative work outcomes; no metric/threshold change or novelty finding.

## Artifact readiness (supporting material, not a paper)

[Author publication list](https://maoziming.github.io/publications/) and Appendix A link to [artifact](https://github.com/MaoZiming/spothedge_ae). GitHub contents listing of e2e/plot confirms spot-hedge-ae-raw-data.zip, size 20,000,535 bytes, Git blob SHA f984de9432a95137267760c695fc17f8ab7f69ce (not a file SHA-256), three figure scripts and plot helper. Root lists requirements.txt, data, eval, policies and workloads; no explicit LICENSE file visible in root listing. The paper's CC BY notice is not automatically a software/data license. Appendix A.1 describes local figure regeneration; A.2 requires cloud provisioning, forbidden for this program. Appendix and README use differing directory/figure labels; check actual scripts before any future run. No archive downloaded, no archive integrity verification, dependency/security or license clearance, no code executed. Local analysis could be considered only after these checks and actual sandbox preflight; author-data reanalysis is not independent reproduction or an application experiment. No new scientific claim, baseline or protocol adoption.
