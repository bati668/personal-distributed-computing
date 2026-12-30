# P341 — Controller connectivity does not identify observation completeness

Date: 2026-12-31 JST. Starting revision: 352f426a5e743e33ece50b4a9257a3ccbc9c13b9. Milestone ID: 1. Related RQ1/RQ3, H1/H3.

## 1. Search and evidence depth

Queries: Missing measurements RIPE Atlas; "Missing measurements on RIPE Atlas" Shao DOI publication; "Missing measurements on RIPE Atlas" CoNEXT 2016 student workshop program; "1701.00938" site:datacite.org. Primary arXiv PDF text and page images 1–2 inspected; DBLP CoRR identity and secondary DOI metadata checked. DOI resolver failed. Workshop presentation indicated by author profile and institutional report search excerpt; no archival proceedings or peer-review confirmation. No additional version counted. Pinned index screened for title and identifier before append.

Primary: https://arxiv.org/pdf/1701.00938 ; metadata: https://arxiv.org/abs/1701.00938 ; https://dblp.org/rec/journals/corr/ShaoRDV17 ; https://www.researchgate.net/publication/312061265_Missing_measurements_on_RIPE_Atlas . See [P341](../papers/p341-shao-missing-measurements-ripe-atlas-2017.md).

## 2. Method and limits

The study matches measurement gaps to controller session events, classifying a segment by whether over half its missing slots overlap connected periods. Its edge analysis excludes 1,284 boundary segments, so the remaining 14,107 are a different denominator. The authors identify scheduling, load, device malfunction and local buffering as potential explanations, not established causal labels. The nominal denominator is 10,800 slots per probe over the month, subject to scheduling jitter; 4,260 eligible probes had no observed ping data (derived subtraction). A complete-case sample may underrepresent persistent failures. The 66.87% result concerns gap segments, not missing packets, gap durations, or the probability of an outage. 2016 hardware and a single ICMP destination cannot establish present-day cellular/application availability. No inferential interval or causal estimate is produced here.

## 3. PDC implication (provisional)

This source provides empirical prior evidence for the previously recorded [observation-channel censoring gap](../research_gaps/2026-12-31-observation-channel-censoring.md), not a novel discovery or validation of H1/H3. Before proposed public replay, retain eligibility and expected slot metadata, measurement arrival/extraction vintage, target and protocol, controller events, boundary censoring, and explicit unknown states. Do not replace missing intervals with known WAN outages or treat controller connectivity as application success. For paired comparisons, both policies should face the same disclosed observation assumptions; assess robustness to alternative completion of unknown intervals only in a later approved protocol. A count of gap segments cannot identify total unavailable time. The existing acceptance criteria remain unchanged.

No data acquisition, experiment, independent reproduction, formal proof, license adoption, or major publication in this iteration. Future work: screen the cited peer-reviewed Holterbach et al. IMC 2015 measurement-interference study for identity and prior registration; prioritize a trace with explicit reuse terms and observed denominator over further redundant gap notes.
