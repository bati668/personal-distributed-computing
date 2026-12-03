# Simulator

Status: executable public synthetic infrastructure model. This does not validate H3 or represent a deployed PDC system.

## Model and implementations

[model.py](model.py) drives identical public workloads through a [remote-only reference fixture](../baselines/remote_only.py) and an [exploratory local-fallback policy](../algorithms/local_fallback.py). Every task has a unique ID and a flag indicating whether its inputs are already cached on a reliable carried device. A slot permits one abstract computation attempt. Online slots first reconcile any locally retained results, then permit a remote computation. Offline slots permit local completion only with cached inputs and sufficient result capacity.

Local completion is durable but not authoritative acceptance. At the end of a run, recoverable work is the union of authoritative results and locally pending results. Reconciliation uses task IDs and removes a local copy only after authoritative acceptance. The model never loses the carried device or server storage. It does not model borrowed-host departure, Byzantine execution, credentials, output quality, process continuation, or external side effects.

Computation consumes one abstract slot; reconciliation consumes zero modeled time or bandwidth. Capacity counts retained task results, not bytes. Cache/runtime preparation, energy, and real device performance are not modeled. The model asserts completion by task ID and does not execute an application or check its output. These simplifications prevent an end-to-end or cost-benefit claim.

## Public scenario matrix

[workloads.py](workloads.py) constructs 48 workload configurations: four connectivity patterns (always online, always offline, intermittent, late reconnect), three input-cache profiles (none, half, all), two result capacities (0 and 3), and two recorded seeds. Each workload has six tasks and six slots. Separate random generators keep cache placement constant when changing network patterns. Some controls intentionally repeat across seeds; these are not independent real-world observations.

Both policies receive the exact same workload. The matrix includes conditions where local fallback cannot help: no cached inputs, zero capacity, or already sufficient online execution. The scenarios are public development fixtures, never a holdout.

## Trace and metrics

Each event records `slot`, `event`, and `task_id`. Events are `remote_commit`, `local_complete`, `reconcile`, `local_capacity_block`, or `cache_miss`. The protected [trace checker](../evaluation/correctness/checks.py) independently replays the events and recomputes the summary.

`remote_commits` counts direct remote computations, while `reconciliations` counts local results subsequently accepted remotely; their sum gives authoritative acceptance. Cache-miss and capacity-block counters count blocked slots, not distinct tasks. `local_completions` counts abstract compute attempts that completed locally; it is not an energy or time measurement.

## Reproduction

```sh
python3 -m simulator.run_suite --output experiments/runs/my-new-run --source-revision YOUR_COMMIT
```

[run_suite.py](run_suite.py) preserves inputs, raw traces, replay checks, paired analysis, local timing/allocation diagnostics, environment, and source/output SHA-256 hashes. It refuses to overwrite old results. Re-execution must match deterministic input, trace, correctness, and analysis hashes; timestamps and execution diagnostics can differ. The paired bootstrap is descriptive of this selected matrix and does not establish population uncertainty or scientific significance.

Link each run from [experiments](../experiments/README.md). Research scope and approved evaluation gates remain in [SSOTs](../ssots/research_strategy.md).
