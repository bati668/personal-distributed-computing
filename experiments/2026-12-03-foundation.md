# Foundation execution — 2026-12-03

Evidence class: executed public synthetic infrastructure exploration and bounded model checks. Not confirmatory; H1–H3 remain unvalidated. Additional spending: JPY 0.

Starting repository revision: `8a1553dfb6c68afc3a523bd7e0c70e55e7586c23`, plus the explicitly authorized foundation changes. Each run records the SHA-256 of its actual executed source; the commit containing this record makes those sources available. The user requested implementation of the missing portions and explicitly authorized proceeding. Existing SSOTs and numerical acceptance criteria are unchanged.

## Reproduction commands

From the repository root:

```sh
python3 harness/orchestration/run_checks.py
python3 -m simulator.run_suite --output experiments/runs/NEW_ID --source-revision EXACT_COMMIT
python3 formal/check_custody.py --tasks 3 --capacity 2
python3 formal/check_custody.py --tasks 4 --capacity 2
python3 formal/check_custody.py --tasks 2 --capacity 1 --variant volatile_ack
python3 formal/check_custody.py --tasks 2 --capacity 1 --variant no_dedup
python3 harness/orchestration/sandbox.py probe
```

The two deliberately defective formal variants must exit 1 with a counterexample. On the current host the sandbox probe must report unavailable and exit 3; this is a preserved environment failure, not a successful isolation result. A future supported host can produce a different probe outcome, which must be recorded rather than assumed.

## Public simulation execution

The [run manifest](runs/2026-12-03-foundation-v2/manifest.json) binds source and artifact hashes. It records **48 workloads, two policies, and 96 completed policy runs**, with all 96 event traces passing independent summary recomputation by the public checker. “Independent” here describes code that replays the events without trusting the producer's aggregate; it does not describe evaluator identity or credentials.

Artifacts include [inputs](runs/2026-12-03-foundation-v2/workloads.json), [raw event results](runs/2026-12-03-foundation-v2/raw_results.jsonl), [correctness results](runs/2026-12-03-foundation-v2/correctness.json), [paired analysis](runs/2026-12-03-foundation-v2/analysis.json), [local execution diagnostics](runs/2026-12-03-foundation-v2/performance_diagnostics.json), [environment](runs/2026-12-03-foundation-v2/environment.json), and [scope](runs/2026-12-03-foundation-v2/scope.json).

The [same-environment re-execution](runs/2026-12-03-foundation-v2/reexecution.json) regenerated another 96 policy runs in a fresh temporary directory. Input, raw-result, correctness, analysis, and scope hashes matched exactly, and source hashes matched. Runtime duration, allocation diagnostics, and timestamps were excluded from byte identity. This is repeatability by the author, not independent reproduction; the repeated runs are not additional statistical samples.

### Illustrative model outcomes

Each example has six abstract tasks and six slots, seed 7. Capacity counts retained task results. The table reports recoverable results; authoritative acceptance is shown separately where it differs.

| Public condition | Remote-only recoverable | Local-fallback recoverable | Authoritative acceptance / interpretation |
|---|---:|---:|---|
| Always online; all inputs cached; capacity 3 | 6 | 6 | Both 6; no benefit in this control |
| Always offline; all inputs cached; capacity 3 | 0 | 3 | Both 0 authoritative; three results remain local |
| Always offline; no inputs cached; capacity 3 | 0 | 0 | Local runtime alone cannot create missing inputs |
| Always offline; all inputs cached; capacity 0 | 0 | 0 | No retained-result capacity, so fallback cannot complete durably |
| Four offline slots, then two online; all inputs cached; capacity 3 | 2 | 5 | 2 versus 5 authoritative, under cost-free reconciliation assumptions |

These outcomes follow the simplified model assumptions. They do not establish a practical improvement over relevant offline systems or remote-computing baselines. The paired bootstrap exercises uncertainty-analysis code on a deliberately selected scenario grid; its interval does not support population inference. No scientific success threshold was applied.

The preliminary successful [v1 run](runs/2026-12-03-foundation-v1/manifest.json), its [re-execution](runs/2026-12-03-foundation-v1/reexecution.json), and its exact [source archive](runs/2026-12-03-foundation-v1/source_archive.json) are retained. Review then identified a failure path that could lose earlier observations if a later execution or analysis failed. The v2 runner saves sources and static metadata first, appends each observation with durable writes, and records partial progress and failure context. Four regression tests exercise this behavior. V1 and V2 are infrastructure revisions over the same 48 public scenarios, not additional independent workload samples.

## Finite-state safety checks

The Python explorer examines every reachable state within each stated finite model. It checks typed state, recoverability after acknowledgment, at-most-one authoritative acceptance, and capacity. Its separate Submit/Confirm actions allow retried submissions after lost confirmation. The simulator collapses these transitions into an atomic reconciliation; no formal refinement between the two has been proved.

| Configuration | States discovered | Transitions examined | Observed result |
|---|---:|---:|---|
| [Durable, 3 tasks, capacity 2](runs/2026-12-03-custody-v1/durable-t3-c2.json) | 112 | 376 | Complete exploration; invariants satisfied within this bound |
| [Durable, 4 tasks, capacity 2](runs/2026-12-03-custody-v1/durable-t4-c2.json) | 352 | 1,344 | Complete exploration; invariants satisfied within this bound |
| [Volatile acknowledgment mutant](runs/2026-12-03-custody-v1/volatile_ack-t2-c1.json) | 3 | 2 | Recoverability counterexample found |
| [Missing deduplication mutant](runs/2026-12-03-custody-v1/no_dedup-t2-c1.json) | 17 | 26 | Duplicate acceptance counterexample found |

This is not an unbounded proof, a liveness proof, an application-correctness result, or a proof of general exactly-once external effects. [TLA+ source](../formal/tla/TaskCustody.tla) is present, but TLC and Lean have not been executed.

## Sandbox and verification evidence

The [actual sandbox probe](runs/2026-12-03-runtime-v1/sandbox_probe.json) preserves the host failure and shows that no candidate execution was attempted. The [infrastructure check report](../research_memory/2026-12-03-foundation-checks.json) records the final test count, failures, skips, source hashes, and repository consistency result. Some sandbox/orchestration tests use mocks; that fact is explicit and is not counted as successful kernel isolation.

## Unresolved research and deployment work

The public model does not compute application results, measure device energy or WAN transfer, price cache preparation/reconciliation, model borrowed-host loss, or compare implemented prior systems. Those require a bounded research workload and a suitable approved comparison design. Private holdout storage and independent evaluator credentials/environment are not provisioned. The [handoff](../harness/orchestration/independent_handoff.md) states the concrete dependencies. Milestone 1 remains open; this foundation does not close Milestones 4–7.
