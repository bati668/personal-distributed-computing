# P151 — mean checkpoint frequency does not identify user-visible release delay

Date: 2026-12-15 JST. Milestone ID: 1 (open). Starting revision: `81faf1aeb5b2c8e6a39e59b9fa2110f6cf3ec769`. Additional spending: JPY 0.

## Search and source

Known-item query: "Remus high availability asynchronous virtual machine replication checkpoint interval network latency output buffering TCP ping 2008 Cully". Inspected USENIX proceedings HTML, §§2.2, 2.4, 3.1, 3.3–3.4: https://static.usenix.org/event/nsdi08/tech/full_papers/cully/cully_html/ . P151 (Cully et al., NSDI 2008), DOI remains unconfirmed. Same work as the indexed [card](../papers/p151-remus-2008.md); no new paper or version counted. The [December 8 review](2026-12-08-rq2-rq3-migration-output-commit.md) covers output commitment; the [December 14 review](2026-12-14-m1-relevance-adjudication-p151-p160.md) already extracts achieved frequencies and warns against treating their reciprocal as response latency. This iteration addresses the distinct residual-wait estimand, not another frequency extraction.

## Source boundary

In §3.3, SPECweb2005 e-commerce uses a 1 GB protected web VM, 640 MB application/client VMs, with web/backup hosts having 2 GB RAM. At a configured 40 checkpoints/s, achieved mean is 23.34/s (rounded reciprocal 43 ms). The source notes variable dirty-state transmission times and reports a separate buffering-disabled diagnostic; disabling output buffering is not equivalent protection. The reported mean rate does not provide an empirical distribution of per-output release delays. No per-event raw timings inspected; no claims about tail quantiles. Distinct from the kernel-build workload.

## Hand calculation: inspection bias

Consider an illustrative sequence of intervals L_i > 0 between release opportunities; assume an output arrival is uniformly distributed in continuous time across a complete set of intervals, independent of the release schedule, and is eligible at the next opportunity. Conditional on landing in interval i, remaining time is uniform on [0,L_i]. The time-weighted probability of landing there is L_i/sum(L_j), so mean residual wait is sum(L_i^2)/(2 sum(L_i)), not generally half the mean interval. Equivalently, for the empirical interval distribution, it is (mean(L)+variance(L)/mean(L))/2 using population-denominator variance.

Two hypothetical repeating schedules, each with mean interval 43 ms:
- Constant [43,43]: mean residual wait 21.50 ms.
- Alternating [10,76]: mean residual wait (100+5776)/(2*(10+76)) = 34.1628 ms.
Both have the same long-run opportunity rate (1000/43 ~= 23.26/s), but distinct expected waits. This is a hand-derived illustration, not reconstructed Remus data, simulation, or a novel queueing result.

In real checkpoint replication the next ACK may cover only earlier state; an output may not yet be eligible, traffic may be correlated with checkpoint activity, and additional transport/client processing can occur. Thus neither example nor the residual formula estimates actual Remus user delay without a specified mapping and verified assumptions.

## PDC interpretation

For RQ1/RQ2, separate output generation time, first checkpoint that covers that output, acknowledgment/eligibility time, actual release, and client-visible useful continuation. A low configured or achieved checkpoint interval cannot identify user-visible delay; equal mean rates can hide different waits. Capture matched event timestamps and actual interval/latency distributions under a later approved protocol. Include failures and pending work. Existing checkpoint pipelining and buffering are strong prior art; no new gap count, new criterion, baseline adoption, hypothesis modification or novelty claim. No application run or independent reproduction.
