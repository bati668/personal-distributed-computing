# P042 comparator and energy-boundary audit

Date: 2026-12-13 JST. Milestone ID: 1. Starting main: `a811a1a9f5a507a2448692fc7263b0eb34db8942`. Additional spending: JPY 0. Targeted literature remediation, not an experiment.

## Search and source identity

Queries: '"EcoFaaS" "471" 2024 pdf Stojkovic'; '"Power efficiency of thin clients" Vereecken 10.1002/ett.1431 pdf'. Existing works only, no new paper counted. P042: [existing card](../papers/p042-ecofaas-2024.md), [previous review](2026-12-03-lifecycle-and-shared-energy.md). DOI 10.1109/ISCA59077.2024.00042, ISCA 2024, pp. 471–486, verified against [institutional metadata](https://experts.illinois.edu/en/publications/ecofaas-rethinking-the-design-of-serverless-environments-for-ener/). [Author-hosted final manuscript](https://jovans2.github.io/files/EcoFaaS_ISCA2024_Final.pdf), 16 PDF pages numbered 1–16, relevant text and rendered PDF pages 1, 9, 10, 11 inspected. DOI resolver access failed; publisher pagination/copy not confirmed. Keep existing evidence-depth category. This is a targeted source check, not exhaustive screening.

P039: [journal metadata](https://biblio.ugent.be/publication/1140934), DOI 10.1002/ett.1431; DOI resolver failed. [Same-title workshop record](https://biblio.ugent.be/publication/1265766) lists same authors and year, different venue/pagination. Exact version relationship not established; do not count it as another work or substitute for the journal version. No P039 evidence-depth upgrade.

## P042: comparator-specific results

Section VII and Table I: MXFaaS on OpenWhisk (authors also report similar Knative results, not presented here), 5–20 servers, Haswell E5-2660 v3, 20 cores per server, 160 GB DRAM, Ubuntu 22.04.2; CPU Energy Meter covers packages and DRAM. Remote Azure Blob Storage; application deadline target is five times warm unloaded latency at maximum frequency. Seven single-function benchmarks and five multi-function benchmarks.

Section VIII-A / Figure 12 (PDF p. 10): Azure trace arrival patterns assigned to the 12 benchmarks; five servers for six hours. Reported energy savings relative to MXFaaS baseline: 33% for Baseline+PowerCtrl and 60% for EcoFaaS. Section VIII-B / Figure 13 (PDF p. 11): 20 servers, Poisson arrivals, approximately 25/50/70% CPU utilization. The following values are reported changes from the maximum-frequency baseline, not PDC measurements:

| Load | EcoFaaS energy change | EcoFaaS mean response-time change | Baseline+PowerCtrl energy change |
|---|---:|---:|---:|
| Low | -56% | +51% | -18% |
| Medium | -61% | +33% | -31% |
| High | -52% | +17% | -27% |

Section VIII-C, same page: tail latency is 5.0% lower than the maximum-frequency baseline, but 34.8% lower than Baseline+PowerCtrl (a Gemini-inspired comparator with perfect execution-time predictions). Mean latency is higher than the maximum-frequency baseline at every stated load; relative to Baseline+PowerCtrl it is lower by 13%, 19%, 18%. Do not conflate comparator families or mean and tail statistics. The abstract's 42% energy reduction and 34.8% tail reduction are summary claims, not universal improvements against all alternatives. No uncertainty or independent replication assessed here.

## Provisional interpretation

Power management can trade slack in response-time budgets for energy savings. A bounded PDC comparison should distinguish human-blocked interactive requests from deferred background requests and avoid imposing a single relaxed deadline on both. For RQ1, lower tail latency does not imply lower mean human wait; for the energy dimension, CPU/DRAM savings do not establish device/network/facility energy or lifecycle cost savings. Prewarming and external storage costs should be disclosed. These are literature-derived design cautions, not a revised hypothesis, a selected baseline, an acceptance threshold, or an established novelty claim. No external artifact adoption or execution.
