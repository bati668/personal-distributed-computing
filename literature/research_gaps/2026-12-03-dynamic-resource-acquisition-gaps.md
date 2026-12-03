# Candidate gap: task continuity under variable resource supply

Milestone ID: 1. Status: provisional; novelty not established. Source: [dynamic resource acquisition review](../evidence/2026-12-03-dynamic-resource-acquisition.md).

Existing work already addresses workload prediction (P044), autoscaling (P045), revocable and elastic capacity (P046), and online reservation versus rental (P047). Therefore neither dynamic provisioning nor low-priced spare capacity is sufficient novelty. Compare also FemtoClouds (P021) and state mobility (P008, P012, P031).

Candidate question: when a personal workflow can move among phone, edge, and cloud, does joint management of task state and resource acquisition reduce the total cost of quality-checked completed work under variable capacity and connectivity, versus independent resource acquisition plus an appropriate existing recovery mechanism? A plausible counterexample is a long, memory-heavy interactive task with expensive state staging and repeated interruption, or predictable steady demand already served cheaply by a reservation or owned PC.

Separate provider utilization, billable resource-hours, completed task outcomes, interruption/recovery, and user-blocked time. Include owned-device alternatives and guaranteed-capacity alternatives with equivalent task semantics. Track resource heterogeneity, minimum memory and CPU, deadline, network and authority loss, data transfer, preparation, and recovery. Model a correlated availability shock rather than assuming independent spot evictions. Do not optimize only surviving tasks or assume external actions are idempotent. No new hypothesis ID, protocol, baseline or threshold adopted; no claim of scientific validation.

Next literature leads: cross-provider spot/edge markets and interruption-aware task placement, resource discovery and mobile task demand traces, plus spatial window management. Seek contrary examples and public traces before proposing an experiment.
