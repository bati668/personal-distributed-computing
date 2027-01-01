# P360 — OSPBench startup backlog versus sustained input

Date: 2027-01-02 JST. Milestone ID: 1 (open). Starting revision: 9ebc9015768a4eb2d8b0847ffdbea2ee4b0fb82b. Additional spending JPY 0. Literature review only.

## Search and inclusion

Queries: "OSPBench stream processing load benchmark"; "van Dongen Van den Poel OSPBench performance evaluation stream processing frameworks 2020 burst throughput paper"; "van Dongen Van den Poel influencing factors scalability distributed stream processing jobs OSPBench DOI pdf"; '"Evaluation of Stream Processing Frameworks" van Dongen Ghent PDF 2978480'. Targeted citation follow-up to [P359](2027-01-01-p359-output-latency-observation-bias.md), not an exhaustive search. Selected the original benchmark article for its explicit backlog and arrival schedule. DOI, title and authors match [institutional metadata](https://biblio.ugent.be/publication/8661077) and [publisher metadata](https://ieeexplore.ieee.org/abstract/document/9025240). The institutional PDF and supplement are restricted; inspected the [author-uploaded PDF](https://www.researchgate.net/profile/Giselle-Van-Dongen/publication/339731660_Evaluation_of_Stream_Processing_Frameworks/links/5fd27e7ea6fdcc697bf6f8d4/Evaluation-of-Stream-Processing-Frameworks.pdf), relevant Sections 3.3–3.5, 4 and 5.3, with page images at zero-based indices 4 and 10. The author copy is numbered 1–14 rather than journal pages; publisher-byte equivalence not established. DOI/title/author and OSPBench matches checked in the 359-work index; P359 is a distinct later paper. No complete semantic duplicate audit. The institutional record indicates copyright without an open paper license; code license and dependencies not audited. No adoption.

## Source observations (1)

Section 3.4.3: the producer accumulates about 1.8 million input events (350 MB) over five minutes at approximately 6,000 events/s before processing starts; once running, the producer rate is reduced to about 400/s for a ten-minute run. The study allocates five processing workers with 4 vCPU and 20 GB per worker across the compared frameworks. Section 3.5 reports five runs on different clusters and selection of a median-performance run; replicate-level dispersion is not established in this review. Section 5.3, Fig. 4, window-aggregation pipeline:

| Framework | First output, seconds from startup (reported) | Catch-up, seconds from startup (reported) |
|---|---:|---:|
| Flink | 16 | 81 |
| Kafka Streams | 16 | 99 |
| Structured Streaming | 44 | 53 |
| Spark Streaming | >60 | Most data processed at 76; elevated batches persist another 8 seconds |

Do not replace the last row with an exact catch-up endpoint. These are reported representative startup-run values, not independent replicate means or measured PDC results. The aggregate output count is not interchangeable with input events. The stable-load workload separately varies offered load at fixed capacity (Section 3.4.2), with source-specific stability/CPU/latency criteria, not PDC acceptance gates.

## RQ2 implication and limitations

Early useful output and backlog exhaustion can favor different execution strategies; the first-output endpoint is not by itself equivalent to verified useful continuation. This source controls the initial offered backlog and post-start arrival rate but does not independently sweep replacement capacity and continuing arrival rate in a failure trial. In particular, 400/s is intentionally low relative to the initial producer rate. Startup from earliest offsets is not a loss of a running host, a recovery of its checkpoint, or an external-effect correctness test. The result cannot establish how fast a newly borrowed PDC resource would resume a particular knowledge-work task. Report the offered load and capacity separately, and distinguish the first quality-checked result from stable recovery in any future approved protocol; no new thresholds or protocol changes.

Adjacent lead: van Dongen and Van den Poel, *Influencing Factors in the Scalability of Distributed Stream Processing Jobs*, DOI 10.1109/ACCESS.2021.3102645, [institutional record](https://biblio.ugent.be/publication/8724511), describes horizontal and vertical scaling. Metadata/abstract only this iteration, not indexed or counted. Next inspect its actual load/capacity design and distinguish steady-state scaling from fault recovery.

No scientific experiment, independent reproduction, formal proof, candidate execution, comparator adoption or hypothesis promotion.
