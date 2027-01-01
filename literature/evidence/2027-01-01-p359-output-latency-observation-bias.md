# P359 — Output-conditioned latency during partial failure

Date: 2027-01-01 JST. Milestone ID: 1 (open). Starting revision: d6477f1dac8e90d4392b96be4548df1ee4a24ebb. Additional spending JPY 0. Literature screening and methodological extraction only.

## Search and inclusion

Queries: "stream processing recovery catchup throughput"; '"A Performance Analysis of Fault Recovery in Stream Processing Frameworks" DOI recovery throughput load'. Targeted follow-up to P358, not a systematic retrieval/exclusion ledger. Prioritize a peer-reviewed comparative failure study over vendor documentation. DOI and title agree in the [Ghent University publication record](https://biblio.ugent.be/publication/8724505) and [published-format PDF](https://backoffice.biblio.ugent.be/download/8724505/8724508), published 2021-06-28. No matching DOI, title, author string or OSPBench in 358 indexed works; no matching paper/evidence filenames in the inspected directories. No complete semantic duplicate audit. Read relevant portions of Sections IV, VI, VIII, X; inspected PDF page images at indices 5, 6, 9, 11, 12, 14 (printed pp. 93750, 93751, 93754, 93756, 93757, 93759). Authors provide a code lead at https://github.com/Klarrio/open-stream-processing-benchmark; artifact revision, license, raw traces and runnable dependencies not checked. Paper CC BY 4.0.

## Primary evidence (1)

Section IV and Table 2: fixed stateful traffic join/aggregation pipeline, nominal 18,000 incoming events/s; Section VI describes the input/output rate ratio as 3.16. All four framework configurations allocate five workers/instances, each 4 CPU, 20 GB memory and 20 GB disk. The underlying cloud machines have 16 vCPUs and 64 GiB; do not confuse host size with container allocation. Kafka and HDFS infrastructure remains available. Versions: Flink 1.11.1, Kafka Streams 2.6.0, Spark Streaming and Structured Streaming 3.0.0. Worker failure deliberately stops one worker, followed by immediate restart/rejoin. Figure 4 reports throughput, output latency and worker CPU. State size is below 20 MB (Section X). Independent repetitions, exact failure timing relative to checkpoint, and separate variation of replacement-worker capacity and external arrival rate are not established by this review.

Table 4, worker failure, published summary (seconds):

| Framework | Output downtime | Recovery time | Peak p99 output latency |
|---|---:|---:|---:|
| Flink | 50 | 53 | 53 |
| Kafka Streams | 2 | 21 | 19 |
| Spark Streaming | 6 | 30 | 8.5 |
| Structured Streaming | 4 | 20 | 10.5 |

Table 4 combines framework-level results; do not assign the values to independent replicate means or every delivery-semantics arm. Section VI.A separately describes about eight seconds of Flink state rebuilding/backlog processing after job start; these approximate endpoints do not transparently reconcile with the 50/53-second table pair. Preserve both descriptions; do not infer exact catch-up times for Flink from subtraction or add them as distinct measured intervals. The authors report a one-second peak of 164,000 outputs, equivalent to about 520,000 inputs, not a sustainable service rate. Do not treat input replay throughput as external arrival rate or compare input counts directly with aggregation outputs. Spark's tested sinks do not offer the same end-to-end exactly-once guarantee as appropriately configured Flink/Kafka sinks. No equal-semantics superiority claim.

## RQ2 implication and limits

Section VI.A explicitly explains that latency in the early Kafka Streams failure trace remains low because it is measured only on emitted events; temporarily stopped partitions contribute no samples until they resume. This is a selection/observation issue separate from the prior P358 backlog model. In PDC, measuring only completed tasks can similarly hide unavailable tasks or users on a failed borrowed host. An exploratory observation design would retain a stable denominator of all submitted tasks, report pending/failed/verified completed outcomes separately, and record partition or user-level progress alongside latency of completions. Treat incomplete observation windows explicitly; do not impute zero delay or treat every pending task as a failure. Output freshness, correctness, and time to useful continuation remain distinct. This does not amend the fixed H3 fixture or introduce an acceptance threshold.

The experiment compares framework designs at a fixed resource configuration; it does not identify the causal effect of independent replacement capacity and arrival-rate changes. Partial outage and continued broker/storage access differ from complete borrowed-source disappearance. A one-second peak is insufficient to estimate sustainable catch-up capacity. A later targeted literature review can inspect OSPBench's earlier peak-throughput workload and determine whether its exogenous input and capacity controls can be combined with failure experiments, without claiming they were combined in this paper. Existing partial rebalancing, replication and progress monitoring may suffice; no PDC novelty or H2 support established. No scientific execution or independent reproduction.
