# Policy-dependent human review capacity — provisional H1 control

2026-12-06 JST; Milestone ID: 1; start `d0869f199c80fca91beef0426486902df112a9fc`. [Evidence](../evidence/2026-12-06-shared-operator-attention.md); [H1](../../hypotheses/proposed/H1.md); [previous exact controls](2026-12-06-pcp-two-task-exact-control.md).

Prior art P111 estimates supervisory capacity from neglect and interaction durations. P112 shows a scheduling policy can itself change interaction time, making fixed-service predictions unreliable. This is adverse evidence for claims that simply scaling agents or optimizing fixed-cost question order necessarily improves productivity; it is not a disconfirmation of H1.

## Restricted analytical control (not executed)

Assume a single human, nonoverlapping review service, three persistent agents each issuing one required review per minute, all reviews necessary and correct, no dropped work. Over a long stationary horizon, mean available human service is 45 seconds/minute. Mean review service is 12 seconds with context already available, and 16 seconds if context reconstruction adds four seconds to every review. These are chosen illustrative inputs, not values measured by P111/P112.

| Case | Demand (seconds/minute) | Capacity | Demand/capacity |
|---|---:|---:|---:|
| Context ready | 36 | 45 | 0.8 |
| Reconstruct context | 48 | 45 | 16/15 |

Conservation of service work: in the second case demand exceeds capacity by 3 service-seconds/minute on average. With the stated fixed long-run rates and no dropped reviews, unfinished required work cannot stay bounded. In the first case there is 9 seconds/minute of average slack, but this alone does not guarantee deadline compliance, bounded expected delays, or feasibility under correlated outages. Context reconstruction can change service demand; time spent disconnected is not necessarily available to process queued requests. Do not double count time when context preparation is asynchronous.

## Candidate competing explanations / falsification

Compare a conventional durable review queue with context packets and a user-selectable order against an experimental portable version-bound context mechanism, holding review obligations and correct output fixed. Separate human service, context retrieval/reading, switching, transport and stale-review rework. Compare fixed service costs as a negative control against policy-dependent costs; do not assume that arbitrary interface changes preserve service distributions. If conventional context packaging and durable delivery eliminate the difference, or the candidate adds net overhead, this would undermine the candidate's claimed additional benefit. This does not select a baseline, new hypothesis, or criterion. Human study and actual device/network data would be required to estimate service times; do not import robot seconds into PDC. H1 also requires a comparable remote-desktop workload and network sensitivity analysis.

Next: inspect correlated-service/interruptible-server literature and protocol design for version-bound question and answer context, with strong existing comparators. PCP search-enabled source timing remains unresolved. No experimental execution, formal tool proof or promotion.