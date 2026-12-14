# P096 — Review turnaround, active effort, and replication-artifact readiness

Date: 2026-12-15 JST. Milestone ID: 1 (open). Starting revision: `7fce0818cf7e7197269affa31bf5b70fd1b2dc78`. Additional spending JPY 0.

## Targeted follow-up

Existing P096 (ESEM 2026 emerging-results track), DOI https://doi.org/10.4230/LIPIcs.ESEM.2026.67. Prior [screening](2026-12-04-agent-work-and-ar-permissions.md) already records the observational comparison and non-significant review DiD results. This follow-up targets the distinction between elapsed turnaround and human active review effort, plus availability of the source replication artifact. Queries on 2026-12-15: `"Does Working with AI Agents Change How Developers Code, Test, and Review?" Hamza review selection merged pull requests`; `"20442228" replication package Hamza`. Publisher PDF sections 3, 4.3, 5, data availability; visually inspected printed pages 67:4 and 67:8. Same indexed work, no new paper.

Sources:
- https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.67
- https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.67/LIPIcs.ESEM.2026.67.pdf
- https://zenodo.org/records/20442228 (indexed record text only; direct retrieval unsuccessful).

## Measurement and identification

Observational study of 669 developer–repository pairs in 103 agent-active repositories versus 228 pairs in 148 controls. Section 3 selects sustained agent activity (at least 90 days), developers with at least five merged PRs in each period, and reviewers active in both periods; excludes review turnaround above 720 hours. These filters can omit unsuccessful work, reviewer exits, and lengthy reviews. Table 1 lists 532 qualifying reviewers on the treatment side; control reviewer count not reported there. Treatment observation window is described as seven months before/after, while the same table lists median before/after 349/344 days; the relationship between those fields is not resolved here.

Section 4.3 reports median turnaround falling from 20.43 to 16.75 hours within the treatment group. Table 4's comparison of developer-level changes reports treatment delta -1.59 h, control delta -0.05 h, contrast -1.54 h (BH-adjusted p=0.090). These are different summaries; subtracting the two displayed group medians does not reproduce the comparative contrast. Non-significance neither demonstrates equivalence nor proves absence of agent effects. First observable agent PR is a repository-level proxy, not randomized treatment; control pseudo-adoption dates are median PR dates rather than calendar-matched intervention dates. Section 5 explicitly distinguishes review behavior proxies from review quality. No active review time, device, or RTT intervention.

## Illustrative non-identification (not empirical reconstruction)

For a single illustrative review, assume elapsed turnaround T=A+W, with non-overlapping human active time A and all other elapsed time W, both nonnegative. Take T0=20.43 h and T1=16.75 h solely as hypothetical durations. A0=0.5 h, A1=1 h, W0=19.93 h, W1=15.75 h yields faster turnaround but twice the active effort. Alternatively A0=1 h, A1=0.5 h, W0=19.43 h, W1=16.25 h yields exactly the same turnaround durations with half the active effort. Thus the sign of active-effort change is not identified by elapsed durations alone. This is arithmetic for two hypothetical observations, not a decomposition of the paper's medians, raw data analysis, a PDC experiment, or a new formal proof. Overlapping reviewers or tasks require a more careful person-time definition.

PDC implication: for the existing H1 and [review-surface gap](../research_gaps/2026-12-12-rq1-review-surface-and-delegation.md), observe active human labor separately from wall-clock review latency and retain unsuccessful/unfinished assigned tasks; equalize required output quality and AI availability. The existing comparative design is a useful warning against attributing changes over time to PDC alone. No evaluation criterion or protocol change.

## Artifact availability and limits

The published paper links replication-package DOI https://doi.org/10.5281/zenodo.20442228. Indexed Zenodo metadata identifies ai-complacency-study.zip (437.6 MB) with reported MD5 51ed9a445c45e1f96d294a882288a57d, and describes processed data, scripts and supplemental tables. Direct DOI/record access failed in this run; ZIP not downloaded, checksum not independently verified, license and runtime dependencies not established. Paper CC BY 4.0 does not establish the separate artifact's license. Candidate artifact for later zero-cost source reproduction only, not an adopted comparator, independent reproduction, or additional literature count. Do not execute its scripts until the actual sandbox preflight passes. No promotion or new gap.
