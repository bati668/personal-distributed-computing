# Two-task availability control — provisional analytical fixture

2026-12-06 JST; Milestone ID: 1; start `da4f93fcead1b6d8840993077f781e5a0bda14d3`. [Source review](../evidence/2026-12-06-pcp-persistent-availability.md); [H1](../../hypotheses/proposed/H1.md). This is a hand derivation for a public development fixture, not an executed experiment, a reproduction of the published 864-instance grid, or an adopted baseline.

## Restricted model and exact values

Two tasks start incomplete, no independent work and no useful search. A correct human answer completes one task at the end of its service period. At most one answer and one submission per period; a newly submitted question can be served immediately. No withdrawals, all messages delivered, zero rework. Both tasks must complete; initial questions unsubmitted. Positive holding weights w1=2, w2=1 in abstract cost per incomplete period, including the service period. Submission fee 0.1 and answer fee 0.5 per task (as in the PCP synthetic grid). Fee total 1.2 regardless of order. Start at a stationary observation, before seeing first-period availability. Submit the intended first question immediately; ensure the second is pending by the period after the first answer (one submission per period suffices). Serve whenever possible. Holding costs make deliberately skipping a service opportunity nonbeneficial in this restriction.

Let T1, T2 be the one-based first and second available service periods. Under independent availability with a=1/2, E[T1]=2, E[T2]=4 (geometric waiting). Under a symmetric stationary two-state Markov chain with probability r=0.9 of staying in the current availability state, marginal availability remains 1/2. Starting unavailable, the number of additional periods until availability has mean 1/(1-r)=10. Thus E[T1]=1+(1/2)/(1-r)=6. Conditional on a service at T1, the next service is one period later with probability r, otherwise one plus a geometric waiting time with mean 1/(1-r). Hence E[T2-T1]=r+(1-r)*(1+1/(1-r))=2 and E[T2]=8. General symmetric case for 0<=r<1; the independent case is r=1/2. Availability is exogenous, unaffected by scheduling.

| Availability | E[T1] | E[T2] | Serve weight 2 then 1 (holding / total) | Serve weight 1 then 2 (holding / total) |
|---|---:|---:|---:|---:|
| IID 0.5 | 2 | 4 | 8 / 9.2 | 10 / 11.2 |
| Markov r=0.9 | 6 | 8 | 20 / 21.2 | 22 / 23.2 |

An exchange of the two labels changes holding cost by (w1-w2)(T2-T1), positive on every realized path. Highest weight first is optimal in this restricted model for either availability process; no new scheduling advantage is shown by changing the model. Mean wait/cost differences arise solely from the assumed availability law. A solver that reproduces these values has passed a small necessary check, not the paper's full model or H1.

## A second restricted check with a single optional search

For one already-pending, blocked task during an observed unavailable period, assume exactly one optional search now, with independent success probability q=0.3, no further search even after failure, holding cost w=1, answer fee eta=0.5 and search cost c=1.5. Both actions incur current holding cost; a successful search completes the task at period end. Compare search now versus waiting solely for the next human service. Sunk submission fee cancels. The incremental expected saving before search cost is q*(eta+w*E[D]), with D the number of additional periods until availability given current unavailability. This is a restricted analogue of the source's Eq. (3), not a derivation of its full optimal policy under correlated availability.

IID a=0.5: E[D]=2, gross saving 0.75, net saving -0.75; wait. Markov r=0.9: E[D]=10, gross saving 3.15, net saving 1.65; search. This hand example exhibits an action reversal under identical marginal availability but different conditional waiting laws. Search success and all human responses are assumed correct; no real LLM, transfer, or network measurements. These abstract costs are not yen or acceptance thresholds.

## Next comparison and limits

Implement a small exact solver only under the authorized execution constraints; preserve exact source-model timing separately from the Markov extension. Verify both hand controls and a search-enabled source fixture before comparing singleton and pairwise policies. Investigate correlated-service scheduling and durable version-bound response delivery before any novelty claim. When a version changes after a question is issued, distinguish delivery from semantic validity; neither example models this. Existing Markov scheduling and a conventional durable queue remain strong competing explanations. H1 needs equivalent-quality remote-desktop and asynchronous-AI task comparisons, not just abstract expected holding costs. No hypothesis changed, no experiment executed, no independent evaluation or proof claimed.