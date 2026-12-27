# P304 — ShuffleDog: Characterizing and Adapting User-Perceived Latency of Android Apps

- Authors: Gang Huang, Mengwei Xu, Felix Xiaozhu Lin, Yunxin Liu, Yun Ma, Saumay Pushp, Xuanzhe Liu.
- Venue: IEEE Transactions on Mobile Computing 16(10), 2913–2926, 2017.
- DOI: [10.1109/TMC.2017.2651823](https://doi.org/10.1109/TMC.2017.2651823)
- Access: journal-format author-hosted PDF, relevant methods/results/discussion and selected page images reviewed; metadata confirmed by DBLP and university publication list. Screened 2026-12-27.
- Relevance: RQ1 endpoint latency attribution; RQ3 local fallback resource costs. Prior art for scheduling foreground dependencies under competing background load, not a direct PDC comparison.
- Design: Nexus 6 Android 5.0.1, interactive applications, competing CPU/I/O/GPU workloads, modified versus default OS, 20 repeated measurements per condition summarized by median.
- Limitations: dated platform, app-specific metrics, no AI or AR workload, no manipulated network conditions, no independent reproduction, no verified public code license.
- Evidence: [source inspection and conditional PDC interpretation](../evidence/2026-12-27-p304-shuffledog-shared-resource-contention.md).
- Inclusion: one screened identity, not a claim of milestone closure or validated hypothesis.
