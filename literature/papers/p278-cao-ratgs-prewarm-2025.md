# P278 — Resource-Aware Dynamic Scheduling for Tasks With Deadline Constraints on Edge Computing Systems

Wenbiao Cao, Xiaoyong Tang, Tan Deng, Ronghui Cao, Keqin Li. IEEE Transactions on Cloud Computing 13(4), 1119–1133 (2025). DOI [10.1109/TCC.2025.3603782](https://doi.org/10.1109/TCC.2025.3603782). Published 2025-08-28. Reviewed 2026-12-25 JST. [Publication-format copy](https://cs.newpaltz.edu/~lik/publications/Wenbiao-Cao-IEEE-TCC-2025); [screening record](../evidence/2026-12-25-p278-ratgs-prewarm-boundary.md).

- Method: resource-aware grouping, greedy placement and adjustment across heterogeneous edge nodes.
- Evidence: physical testbed plus modified Alibaba trace simulations; relevant sections II–IV inspected, including equations and figure/table page images. Authors' testbed improvement in deadline completion rate is reported as 13.5–50.1% across comparators (not independently reproduced; not interpreted here as percentage points).
- Limits: pre-warmed services, independent task modules, immediate cloud execution assumption and negligible result transmission time in the model; request identity across retries and raw per-job outcomes not verified. Trace timestamps transformed; not unmodified production replay.
- Relevance: RQ2 adjacent resource placement comparator; does not show portable execution state or recovery after host loss. Preparation costs and semantic equivalence remain open. No baseline adoption, reproduction, or novelty claim. License for implementation/data reuse unverified.
