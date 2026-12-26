# RQ1 — Parallel AI supervision and the review boundary

Date: 2026-12-27 01:33 JST (iteration start). Milestone ID: 1 (open). Starting revision: `2c6c5219f3eeb2bcbe281701f59701be10a55822`. Additional spending JPY 0.

## Search and inclusion

Targeted queries: "human AI asynchronous parallel work"; "ParallelPilot human AI parallel agents study ACM"; "human AI parallel asynchronous programming agents user study task completion ParallelPilot"; "Kolab benchmarking human agent collaboration long horizon workflows arxiv"; "ParallelPilot Long Shi Mozannar DOI publication peer reviewed 2026"; "10.1145/3706598.3714017 conversational agents on your behalf multitasking study". Access 2026-12-27 JST. Prioritize published empirical studies; retain directly relevant unpublished primary evidence separately. Not an exhaustive search or a new review protocol.

Existing P065 (title and DOI matched); [prior extraction](2026-12-04-delegation-and-resumption.md) already records arithmetic outcomes. New supplemental lead: Long, Shi, Mozannar, Murad and Hosn, *ParallelPilot: Supporting Coordination and Monitoring in Parallel AI Coding*, arXiv:2609.33113v1, 2026-09-27. [Primary HTML](https://arxiv.org/html/2609.33113v1), [institutional listing](https://www.microsoft.com/en-us/research/publication/parallelpilot-supporting-coordination-and-monitoring-in-parallel-ai-coding/), [author page](https://iamtaolong.github.io/project_pages/parallelpilot.html) identifies submission status. Published DOI and peer-reviewed acceptance not established; do not count as a new indexed work, consistent with the earlier P065 supplemental screening rule. Index at start contains neither the title nor arXiv ID. Other search leads deferred, not counted. No whole-repository semantic duplicate audit; directory retrieval failed.

## ParallelPilot (supplemental; uncounted)

Sections 5.2, 6.3–6.5, 7.1 and 9: 16 developers in counterbalanced within-person comparison, two projects with six tickets each and a 20-minute coding limit per condition; baseline allows concurrent Copilot sessions, worktrees and notes. Workstation includes laptop and two external displays. Tool bundles planning, conflict-aware isolation, logs and status/attention cues; additional model calls and onboarding differ by arm.

| Source-reported measure | Baseline | ParallelPilot |
|---|---:|---:|
| Mean completed tickets | 4.19 | 5.69 |
| Mean throughput (tickets/min) | 0.272 | 0.445 |
| All six tickets finished (participants) | 8/16 | 14/16 |
| Mean time on task (min) | 16.33 | 13.76 |
| Perceived tracking effort (1–7) | 4.63 | 2.75 |

Source reports paired BH-adjusted q=.007 for throughput, q=.028 for completion; perceived control not significantly improved. Lightweight completion checks referenced code and recordings, but review, PR management and merging were excluded. No systematic verification accuracy, final integrated output equivalence or independent replication established. The faster dual-completer subset is selected on post-treatment outcomes; not a full-cohort completion-time estimate. 16 paired participants, not 96 independent observations. Fixed ticket cap, short blocks and additional tool automation constrain inference. No WAN RTT intervention, remote-desktop comparator, energy measurement, or mobile-display evaluation.

## P065 reinspection and crosswalk

Cheng, Shirado and Kasahara, CHI 2025, DOI [10.1145/3706598.3714017](https://doi.org/10.1145/3706598.3714017), [published-format author PDF](https://ycheng14799.github.io/files/publications/cheng2025surrogates.pdf), §§5.5–6.4, 7.1, 8.3; inspected page images 7, 8, 12 (one-based). 18 dyads/36 participants, arithmetic performance pertains to the 18 local users. Three autonomy conditions repeated within dyad; structured fictional-character conversation. Incremental extraction: in shared autonomy the agent supplied about 40% of the combined user/agent words, but 11 users reported a need to monitor closely. Partner perceived conversation quality did not differ significantly (p=.23); this is not a noninferiority/equivalence test, and conversation decision correctness was not scored. The study used prerecorded response candidates, GPT-4/4o and speech services; no claim of unrestricted generative delegation or zero-cost reproduction. The prior result (33%/36% fewer correct answers without/shared autonomy relative to full) is not new evidence in the index.

## PDC interpretation, not a protocol change

Both studies motivate measuring supervision and end-to-end acceptance rather than equating delegated work with freed attention. Distinguish elapsed time to accepted output, human active review/correction/re-engagement time, useful overlap and unfinished or rejected tasks. A future matched-quality RQ1 comparison must vary network RTT and keep automation and required review obligations comparable; compare latency-related penalties, not just absolute throughput. An arithmetic example of a possible counterexample: if a workflow saves 4 min of waiting but adds 5 min of review/reorientation on the critical path, elapsed time increases 1 min with other components fixed. This is illustrative bookkeeping, not measurement, a formal proof, or a scientific result. ParallelPilot compares two already parallel tool setups, not asynchronous versus VDI. P065 demonstrates an attention-cost mechanism in a different task. Neither identifies the causal latency effect required by H1. No comparator selected, no protocol/threshold changes, no novelty claim or H1 status change.

Next: inspect peer-reviewed evidence on review-inclusive agent output quality and latency-controlled interaction, with the same inclusion and accounting distinctions. No code execution, independent reproduction, holdout access, installation, paid API or cloud provisioning.
