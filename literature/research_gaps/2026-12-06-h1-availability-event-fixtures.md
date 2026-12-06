# Public human-availability accounting fixtures — 2026-12-06 JST

Milestone ID: 1. Starting revision: `6c5b2a31a4ea7a52f6dc904f6a0db8b4ee8b6986`. Follow-up to [Figure 5 audit](../evidence/2026-12-06-p107-figure5-repair-semantics.md) and [earlier analytic fixtures](2026-12-06-h1-recurrence-fixtures.md). No code, execution or scientific threshold. These deterministic hand-derived examples are public development candidates, not holdout.

Two sequential agent actions, each ten time units, no errors, no host loss. Every checkpoint blocks further dependent actions until approval reaches the agent. Notification and approval each travel for one time unit; review takes two time units; one user who is unavailable before t=25, always available thereafter. No concurrent review or other tasks are modeled. Both policies are assumed to produce the same correct output in this error-free fixture; this does not establish equivalent quality under error.

| Policy | Checkpoint-ready times | Notification arrivals | Review intervals | Approval arrivals | Elapsed | Active review | Agent wait for approval (all checkpoints) | Wait for user availability after delivery |
|---|---|---|---|---|---:|---:|---:|---:|
| Every-step | 10,38 | 11,39 | 25-27;39-41 | 28,42 | 42 | 4 | 22 | 14 |
| Final-only | 20 | 21 | 25-27 | 28 | 28 | 2 | 8 | 4 |

When the user is always available, every-step elapsed is 28 and final-only is 24. A 14-unit difference with unavailability vs 4 units without is a consequence of the stipulated timeline, not a measurement of human productivity. The first fixture's agent wait includes review, notification and response travel; do not add these again. A user waiting for an agent is not the same as an agent waiting for a user. Actual human-blocked time is undefined here because no user demand/attention trace is specified. Distinguish task release, execution completion, notification delivery, review start/end, acknowledgement received and terminal authority state. In a later trace with an explicit user demand/attention schedule, measure active review and blocked intervals separately and avoid double-counting overlap. Required approval cannot be skipped for latency. Include error and mandatory-approval cases before comparing quality or generalizing H1.

The fixture was selected for interpretability, not representativeness. No scientific comparator adopted, no sample size or numerical acceptance threshold set.