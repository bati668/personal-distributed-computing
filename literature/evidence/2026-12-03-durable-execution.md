# Durable execution and retry semantics — 2026-12-03

Milestone ID: 1. Starting revision: `f3373703efb328fbee01853eedce3d606a05c7ee`. Search date: 2026-12-03. Bounded continuation of the prior execution-recovery leads; three new peer-reviewed works, with relevant sections of the published papers inspected. No PDC implementation, experiment, or proof in this pass.

## Search and selection

Public web searches (targeted, not exhaustive):
- Beldi fault tolerant stateful serverless workflows OSDI 2020 USENIX exactly once evaluation
- Flux fault tolerant serverless workflows execution recovery state migration replay paper USENIX
- durable execution serverless workflows Beldi Netherite Durable Functions USENIX evaluation exactly once
- Netherite efficient execution serverless workflows VLDB 2022 DOI pdf
- "Automated Verification of Idempotence for Stateful Serverless Applications" DOI Ding
- "Fault-tolerant and transactional stateful serverless workflows" DOI Zhang
- "The Duality of" "Carry" "Find" Satyanarayanan 2026 IEEE pdf
- "Does Accurate Real-Time AI Need Edge Offload?" Dong Xu 2025

Include primary proceedings with relevant recovery/consistency mechanisms and disclosed measurement conditions. Deduplicate against the existing 24 canonical titles and DOI/aliases. Exclude another version of the same work, sources without sufficient access for this pass, and non-primary summaries. The 2025 extended Netherite journal article and 2021 preprint are not added separately. This targeted search is not a systematic database census.

## Entry 1 — Beldi (P025)

Sources: [USENIX proceedings](https://www.usenix.org/conference/osdi20/presentation/zhang-haoran), [published PDF](https://files.usenix.org/s3fs-public/cdn/osdi20-zhang_haoran.pdf), [artifact README](https://github.com/eniac/Beldi). Proceedings BibTeX supplies title, authors, ISBN and page range, not a DOI. Extended version arXiv:2010.06706 is the same work for counting. Inspected abstract and sections 7.1–7.4, including printed p.1198 Figure 13.

Method: a Go runtime uses durable per-operation records, coordinated retries and database-backed state to support fault-tolerant compositions. Case studies adapt three DeathStarBench services. Authors ran Lambda with 1 GB memory per invocation, strongly consistent reads on DynamoDB, one-minute collector scheduling and a 1,000-concurrency account limit. Primitive latency was measured at 1 request/s for ten minutes; the reported operation latency was roughly 2–4 times the unprotected implementation. That comparator lacks equivalent transactional/recovery semantics, so a speed comparison alone is misleading.

PDC relevance: portable continuation must account for persistent operation records and dependency reachability, not simply serialize memory. No offline handset/borrowed-host experiment is supplied. Cloud reproduction would require prohibited provisioning here; artifact not run. Published source result, not a PDC result.

## Entry 2 — Flux (P026)

Sources: [USENIX proceedings](https://www.usenix.org/conference/osdi23/presentation/ding), [published PDF](https://www.usenix.org/system/files/osdi23-ding.pdf). DOI not listed in proceedings BibTeX. Inspected introduction, sections 7.1–7.2 and relevant 7.4 excerpts; visually checked printed p.896.

Method: symbolic analysis targets transparency of retries and identifies which operations need durable records. The authors report 27 applications/79 functions, new defects in 12 applications, eight confirmed by maintainers. Verification timing used Ubuntu 18.04 on an i7-8700 with 15 GB RAM; performance used cloud services with Beldi/Boki transaction features disabled to compare idempotence alone. Reported best-case improvements reach 6x lower latency and 10x throughput relative to logging every operation, not universal gains.

Limits: modeled NoSQL operations, Java analysis implementation and incomplete handling of certain unbounded loops; performance examples manually translated to Go. The guarantee is not proof of arbitrary irreversible third-party actions. PDC relevance: selective log size is an existing optimization family; a PDC contribution would need different assumptions or new evidence. No verifier or benchmark run here.

## Entry 3 — Netherite (P027)

Sources: [published PVLDB paper](https://www.vldb.org/pvldb/vol15/p1591-burckhardt.pdf), [DOI](https://doi.org/10.14778/3529337.3529344), [artifact revision](https://github.com/microsoft/durabletask-netherite/tree/vldb-oct-2021). DOI 10.14778/3529337.3529344 verified against printed p.1591. Inspected sections 3.3, 5.4-related recovery discussion and 6.1–6.3; visually checked p.1600 Figures 9–10.

Method: partitioned state, incremental logs, checkpoints and pipelined persistence. Authors compared four workloads against the original Durable Functions engine on matching Azure Premium configurations, 1/4/8/12 hosts and 12 partitions; throughput means over five runs. WordCount reached up to 18.6x throughput versus original DF. Storage operation counts fell by 4.4–71.6x depending on workload. Section 3.3.3 distinguishes internally committed state from calls outside the engine, which may repeat. Cross-partition pipelining was disabled in the reported system because coordinated rollback complicates recovery. Comparisons to opaque alternative cloud offerings did not control machine provisioning.

PDC relevance: batching and persistent logs are prior art for lower continuation cost, but cloud storage traffic is not cross-device handoff cost. No proof of general external-effect exactly-once, WAN-disconnected mobile recovery or economic PC substitution. No cloud artifact executed.

## Deferred leads

The author bibliography confirms [Carry/Find](https://www.cs.cmu.edu/~satya/satyapubs.html) (IEEE Pervasive Computing 25(2), 2026; DOI lead 10.1109/mprv.2026.3676231), but DOI resolver did not supply original text. The SEC 2025 edge-offload paper, DOI 10.1145/3769102.3770616, has an [institutional abstract](https://hub.hku.hk/handle/10722/373003) and an [author PDF link](https://jingao-xu.info/assets/pdf/papers/sec25_edgeoffload.pdf) that failed retrieval. Defer both without increasing the index. No full-method or quantitative claim from these leads.

## Interpretation

See [candidate gap assessment](../research_gaps/2026-12-03-durable-execution-gaps.md). The three papers constrain H2/H3 novelty and comparison design but do not validate or reject them. Count: 24 -> 27 screened distinct works, not 27 fully verified studies. All cited numbers are source-reported. No added cost.
