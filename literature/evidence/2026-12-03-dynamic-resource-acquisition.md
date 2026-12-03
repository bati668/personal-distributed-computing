# Dynamic resource acquisition and capacity prediction — 2026-12-03

Milestone ID: 1. Starting revision: `e54785988fb3346bf73bb533935df1c5162cdc02`. Access date: 2026-12-03. This is a targeted literature screening pass, not a systematic-review completion or PDC experiment.

## Search and inclusion

Queries: `Resource Central understanding and predicting workloads for improved resource management in large cloud platforms SOSP 2017 Microsoft`; `Autopilot workload autoscaling at Google EuroSys 2020 paper resource slack`; `Harvest VMs cloud computing unused capacity OSDI 2020 Microsoft harvest virtual machines`; `cloud computing reserved on demand instances cost online algorithms rent buy cloud instance reservation paper cloud economics`.

Included four distinct peer-reviewed works with accessible proceedings text, direct relevance to demand uncertainty, capacity allocation, or acquisition pricing, and no match in the 43-work index. Inspected pertinent method/result sections and page images, not complete proofs or artifact executions. Excluded slide decks and duplicate versions. No DOI located in the two USENIX publisher records; canonical conference URLs identify them. No exhaustive search or contemporary tariff verification.

## 1. Resource Central: Understanding and Predicting Workloads for Improved Resource Management in Large Cloud Platforms (SOSP 2017)

Sources: [1](https://doi.org/10.1145/3132747.3132772), [2](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/10/Resource-Central-SOSP17.pdf). DOI: 10.1145/3132747.3132772.

Method: Section 6.2 uses a month of trace-driven scheduling for 336,000 VM arrivals on 880 servers; CPU overcommit is restricted to non-production VMs, with 125% allocation and 100% predicted utilization limits in the default setting.

Author-reported result: The prediction-aware soft rule reports zero scheduling failures, compared with 0.25% for no overcommit. It still records 77 server readings above physical CPU capacity; naive overcommit yields six times as many.

Limitations: The modified scheduler was simulated, not deployed at the time; aggregated five-minute maxima are pessimistic proxies for contention. The workload and provider knowledge do not represent personal cross-provider demand.

PDC interpretation: Predictive capacity admission already exists; do not claim it as PDC novelty.

## 2. Autopilot: workload autoscaling at Google (EuroSys 2020)

Sources: [1](https://research.google/pubs/autopilot-workload-autoscaling-at-google-scale/), [2](https://john.e-wilkes.com/papers/2020-EuroSys-Autopilot.pdf). DOI: 10.1145/3342195.3387524.

Method: Sections 4.1–4.3 analyze production job-days, primarily high-priority services active throughout a month; some special SLOs and custom recommenders are excluded. The paper compares manual soft/hard limits, sliding-window recommendations and ML.

Author-reported result: Mean relative slack is 46% with manual soft limits and 23% with ML recommendations. A separate before/after cohort of 500 migrated jobs has mean slack of 75% before and 20% in the subsequent month.

Limitations: Job samples differ in footprint, migration is not randomized, and slack is defined from requested limits and usage, not the bill or energy. Results do not establish interactive-session startup latency or mobile demand performance.

PDC interpretation: Resource adjustment and uncertainty margins are established; a PDC comparison should not use only a static allocation strawman.

## 3. Providing SLOs for Resource-Harvesting VMs in Cloud Platforms (OSDI 2020)

Sources: [1](https://www.usenix.org/conference/osdi20/presentation/ambati), [2](https://files.usenix.org/s3fs-public/cdn/osdi20-paper-ambati.pdf). DOI: not located.

Method: Sections 7.4–7.5 study elastic CPU capacity on Azure, including a 100-VM Hadoop canary running TeraGen/TeraSort for over one week; cost estimates across 25 clusters assume 5.5 minutes recovery per eviction and discounted extra cores.

Author-reported result: The estimated cost per useful core-hour is 91% lower than regular VMs on average at extra-core price ratio 0.5 relative to evictable minimum cores; 34–47% below standard evictable VMs. These are modeled costs, not a current retail price.

Limitations: SLOs are population-level predictions rather than per-VM guarantees. CPU-only harvesting, fixed memory and workload parallelism constrain benefit; interactive quality, cross-provider failures and credential portability are not tested.

PDC interpretation: Cheap borrowed capacity may disappear precisely when it is needed; recovery and deadlines must be costed.

## 4. To Reserve or Not to Reserve: Optimal Online Multi-Instance Acquisition in IaaS Clouds (ICAC 2013)

Sources: [1](https://www.usenix.org/conference/icac13/technical-sessions/presentation/wang_wei), [2](https://files.usenix.org/s3fs-public/cdn/icac13_wang.pdf). DOI: not located.

Method: Competitive analysis of online reservation plus on-demand acquisition under fixed reservation periods, homogeneous instances and hourly demand. Section VII reconstructs demand curves from 29 days of May 2011 Google traces (933 users, over 11,000 machines).

Author-reported result: Under its model the paper proves deterministic competitive ratio 2-alpha and randomized ratio e/(e-1+alpha), where alpha is the reservation discount fraction; these are worst-case bounds against a future-knowing offline optimum, not measured personal savings.

Limitations: Google internal workloads proxy IaaS demand; historical tariff assumptions, homogeneous capacity and acquisition-only cost omit latency, migration, security and user-owned hardware. Proof not independently checked.

PDC interpretation: Online procurement without exact future demand is established prior art; reserve/rent decisions alone are not a novel PDC contribution.

## Synthesis

Provider-side utilization improvement, customer-side acquisition cost optimization, and user-visible completed work are different outcomes. An inexpensive core-hour is not necessarily an inexpensive completed task. A candidate scheduler must account for deadlines, recovery, data staging, trust and any fallback costs. These are candidate measurement dimensions, not new acceptance thresholds. H1–H3 remain unvalidated; no experiment or reproduction performed. See [provisional gaps](../research_gaps/2026-12-03-dynamic-resource-acquisition-gaps.md).
