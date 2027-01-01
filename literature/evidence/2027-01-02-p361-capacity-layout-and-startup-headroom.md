# P361 — Capacity layout and startup headroom

Date: 2027-01-02 JST. Milestone ID: 1 (open). Starting revision: 0b04b2173a55e2a77fda2869e073d51b82f3bc19. Additional spending JPY 0. Literature review only.

## Search and inclusion

Query: "Influencing Factors Scalability Distributed Stream Processing". Targeted citation follow-up to [P360](2027-01-02-p360-ospbench-startup-backlog.md), not an exhaustive search. [Institutional metadata](https://biblio.ugent.be/publication/8724511) and [journal-format PDF](https://backoffice.biblio.ugent.be/download/8724511/8724513) agree on DOI, authors, title and pages. Inspected Sections III-C, III-D, III-F, IV-A, IV-B and VI–VII; PDF page images zero-based 8, 9 and 11. The article is CC BY 4.0; no software licensing or dependency audit. Exact DOI and normalized title are absent from starting index, distinct from P359 and P360. No complete semantic duplicate audit.

## Source observations (1)

The authors varied offered input in steps for each resource configuration, evaluating sustainable throughput using queue/latency stability, mean CPU below 80%, and median latency below 10 s for enrichment or 60 s for aggregation (source-specific criteria, not PDC thresholds). Section III-C reports three runs per benchmark configuration and relaunching the DC/OS cluster between runs. Underlying infrastructure: six to nine AWS m5n.4xlarge instances, each 16 vCPU, 64 GiB; workers on separate hosts. Container allocations: horizontal 1/2/4/6 workers each 6 CPU, 30 GB; vertical six workers each 1/2/4/6 CPU and 5/10/20/30 GB. CPU and memory co-vary; network saturation deliberately excluded.

Selected Table 5 values for two layouts with equal allocated total 12 CPU / 60 GB (reported messages/s):

| Pipeline / framework | 2 workers × 6 CPU | 6 workers × 2 CPU |
|---|---:|---:|
| Enrichment / Flink | 310000 | 350000 |
| Enrichment / Kafka Streams | 80000 | 95000 |
| Enrichment / Spark Streaming | 370000 | 410000 |
| Enrichment / Structured Streaming | 160000 | 160000 |
| Aggregation / Flink | 80000 | 90000 |
| Aggregation / Spark Streaming | 330000 | 290000 |
| Aggregation / Structured Streaming | 310000 | 290000 |

Kafka Streams was excluded from aggregation comparison because of poor performance with large retained state. The values are approximate: Section IV-B reports offered-load step size roughly 10k or 20k depending on cluster size; do not interpret small differences as statistically significant. Replicate-level dispersion not extracted. Source Section IV-A3–4 reports near-saturation startup catch-up of almost 15 minutes for Spark Streaming and 25 minutes for Structured Streaming on enrichment, each at its own last sustainable run, not matched-load recovery times. Startup overhead and insufficient spare capacity can prevent catch-up; aggregation is instead constrained by memory management. No host loss or external-effect correctness trial.

## RQ2 implication and limitations

The destination's nominal vCPU count alone is not an adequate proxy for useful processing capacity; equal resource totals distributed differently can yield different throughput, and workload semantics and resource bottlenecks matter. A portable-state comparison that assigns identical nominal resources but different actual service rates may conflate migration cost with layout/parallelism. Future approved comparisons should disclose actual capacity, background arrivals, startup cost, layout, and equivalent task correctness. The paper does vary offered load at fixed layouts, but not CPU and memory independently or during a fault-triggered replacement. It does not establish recovery behavior on heterogeneous phones/edge/cloud or a novel PDC method. Existing resource-aware scheduling may suffice. No protocol, baseline, threshold or hypothesis changes.

No scientific experiment, proof, independent reproduction, code adoption or promotion. Next: inspect an elastic-state migration study that measures capacity during live reconfiguration, rather than steady-state throughput, subject to duplicate check.
