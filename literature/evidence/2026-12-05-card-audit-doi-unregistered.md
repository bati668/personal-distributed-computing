# Card-level relevance and source audit: DOI-unregistered stratum — 2026-12-05 JST

Starting revision: `1b8fd212b9893151d36d73b1918febe4e269da88`. Milestone ID: 1. Researcher-side bounded audit; not independent reproduction or a new full-method extraction.

## Method

Read all 104 indexed titles and the 15 individual paper cards without registered DOI. This is a targeted stratum, not a random sample. For each of the 15 cards, compare recorded identity, source and limitations with the program question and an accessible publisher/proceedings record (or original proceedings PDF for P033). No DOI absence is asserted globally. No paper is newly registered. The other 89 individual cards were not reread in this iteration.

Searches on 2026-12-05: `Plan 9 from Bell Labs 1995 computing systems journal DOI Pike`; `site:usenix.org "Experience with Disconnected Operation in a Mobile Computing Environment"`; `site:cidrdb.org "Life beyond Distributed Transactions" Helland 2007`; `site:usenix.org "SkyPilot: An Intercloud Broker for Sky Computing"`; `site:usenix.org "LegoOS: A Disseminated, Distributed OS"`. The remaining records were retrieved by exact indexed URLs, not a discovery search. Search-engine total hit counts unknown; this is identity verification, not new systematic sampling. Publisher abstracts and bibliographic entries were inspected; for P033 the original PDF's title page was inspected visually. Prior methodological details are from the existing cards, not freshly reproduced.

| ID | Primary record checked | Relevance and limitation from card | Identity disposition |
|---|---|---|---|
| P007 | [Computing Systems 8(3), 1995](https://www.usenix.org/publications/compsystems/computing-systems-1995-1) | Distributed personal namespace, shared computation; no ownership/adoption effect estimate | Retain |
| P014 | [1993 original listing](https://www.usenix.org/legacy/publications/library/proceedings/mobile93/satyanarayanan.html), [current listing](https://www.usenix.org/conference/usenix-mobile-location-independent-computing-symposium/experience-disconnected-operation) | Coda usage over about two years; relevant H3, historical conditions | Retain; title variant (current listing omits “Computing”) is same authors/event/work |
| P025 | [OSDI 2020](https://www.usenix.org/conference/osdi20/presentation/zhang-haoran) | Beldi durable recovery and transactions; cloud services, not offline handset | Retain |
| P026 | [OSDI 2023](https://www.usenix.org/conference/osdi23/presentation/ding) | Retry transparency; modeled state semantics, not general external effects | Retain; Flux toolkit is distinct from P052 Flux multi-surface computing |
| P029 | [OSDI 2016](https://www.usenix.org/conference/osdi16/technical-sessions/presentation/setty) | Olive recovery with shared storage; inaccessible authority outside scope | Retain |
| P033 | [CIDR 2007 original, p. 132](https://www.cidrdb.org/cidr2007/papers/cidr07p15.pdf) | Entity-local transactions and asynchronous messaging; conceptual position paper, no comparative experiment | Retain as contextual prior art; never count as empirical effect evidence |
| P046 | [OSDI 2020](https://www.usenix.org/conference/osdi20/presentation/ambati) | Variable harvested VM capacity and modeled prices; no user-level TCO | Retain |
| P047 | [ICAC 2013](https://www.usenix.org/conference/icac13/technical-sessions/presentation/wang_wei) | Online reserve/rent allocation; restricted cost model and historical trace | Retain; mathematical bounds not measured savings |
| P048 | [NSDI 2023](https://www.usenix.org/conference/nsdi23/presentation/yang-zongheng) | Multi-cloud brokering/checkpoint restart; specific training workload, not interactive continuity | Retain |
| P055 | [USENIX Security 2019](https://www.usenix.org/conference/usenixsecurity19/presentation/andersen) | Delegation and authorization without centralized trust; disconnected revocation remains constrained | Retain |
| P069 | [OSDI 2018](https://www.usenix.org/conference/osdi18/presentation/shan) | Disaggregated OS on emulated datacenter devices; not mobile WAN | Retain; [ATC 2019 presentation](https://www.usenix.org/conference/atc19/presentation/shan) explicitly links back to OSDI best paper, not a distinct work for this corpus |
| P085 | [NSDI 2025](https://www.usenix.org/conference/nsdi25/presentation/li-yang) | Cloud gaming input-display latency; game-specific pipeline | Retain |
| P087 | [USENIX ATC 2008](https://www.usenix.org/legacy/event/usenix08/tech/lange.html) | Client speculative display; small usability study, task completion not required | Retain |
| P089 | [OSDI 2026](https://www.usenix.org/conference/osdi26/presentation/li-tianyu) | Speculation in durable cloud execution; persistence-bound workload, no human workflow test | Retain |
| P097 | [USENIX Security 2023](https://www.usenix.org/conference/usenixsecurity23/presentation/kim-yoonsang) | AR sensor least privilege; selected prototype apps, not whole-system privacy proof | Retain |

## Result and limits

15/15 targeted cards have identifiable primary publication records and an intelligible relevance rationale. The 15 remain distinct works in the existing index; no confirmed identity defect requiring removal. P014 title variant and P069 alternate conference presentation are deduplication cautions, not extra papers. P033 is explicitly a position paper, not independent empirical evidence. No new DOI is asserted. The other 89 DOI-populated cards remain outside this tranche's card-level check; registration count 104 is not the number of independently verified experiments or a fresh verification of all 104 methods. Historical record evidence-depth labels (81 published relevant sections, 23 author manuscripts with publication metadata) are unchanged. The 100-work target is numerically met, but this audit does not certify the entire corpus or formally close Milestone 1. Next: examine DOI-populated cards in bounded groups, prioritizing scope-indirect evidence and suspect publication identities, then assess the existing exit criterion without inventing a stricter numerical threshold. Preserve all screening decisions and counterevidence.

No protected changes, experiments, hypothesis promotion, paid API, cloud provisioning or holdout access.
