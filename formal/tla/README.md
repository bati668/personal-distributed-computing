# Task custody model

Status: [TaskCustody.tla](TaskCustody.tla) and [TaskCustody.cfg](TaskCustody.cfg) are source artifacts. **TLC has not executed them.** The [Python checker](../check_custody.py) has executed a separately implemented finite-state model with the same intended durable-variant transitions. This is not a claim that a TLA+ parser or proof checker accepted the specification, nor that the two implementations were mechanically proved equivalent.

## Question and assumptions

The model examines the distinction between recoverable work and authoritative acceptance in [H3](../../hypotheses/proposed/H3.md). A finite set of tasks has immutable inputs already available on the carried device. A task ID denotes one deterministic result. Local completion atomically persists a result before acknowledging it. Carried-device storage and the authoritative server do not fail; there are no Byzantine participants. The WAN may disconnect and reconnect in any order, indefinitely. Local storage has a capacity measured in equal-size results.

Server acceptance is an atomic, durable, idempotent map update keyed by task ID. Sending a result and receiving confirmation are separate steps; a missing confirmation leaves the local copy available for retries. This is a model of storing deterministic task results. It does **not** establish exactly-once external effects, process continuation, successful conflict resolution, device-loss recovery, or completion under permanent network loss. It models no message authentication, crashes between storage writes, real storage bytes, energy, execution duration, or workload quality.

## State and actions

| Model element | TLA+ representation | Python representation |
|---|---|---|
| WAN availability | `online` Boolean | `State.online` Boolean |
| Carried durable result copies | `local` set of task IDs | `State.local` bit set |
| Results acknowledged to the user | `acknowledged` set | `State.acknowledged` bit set |
| Authoritative result acceptances | `commits` task-to-count function | `State.commits` tuple |
| Inputs available locally | Assumption for every task | Same assumption; no input-cache state |

`ToggleWAN` changes only connectivity. `CompleteLocal` stores a result and acknowledges it if there is capacity. `CompleteRemote` accepts and acknowledges a result while connected. `Submit` accepts a local result without removing its local copy; repeated submission keeps the acceptance count at one. `Confirm` removes a local copy only after the server accepted it and a confirmation can be received. Local completion is permitted while connected or disconnected, so the model does not preselect a scheduling policy.

The invariants are `TypeOK`, `AcknowledgedRecoverable` (every acknowledged task has a durable local copy or an authoritative result), `SingleAuthoritativeCommit` (each task is accepted at most once), and `CapacityRespected`. The count type admits `0..2` so the duplicate-acceptance negative control can violate its dedicated invariant; the durable actions never produce two. No liveness or fairness claim is checked.

## Reproduce the Python exploration

From the repository root, using Python 3.10 or later and only the standard library:

```sh
python3 formal/check_custody.py --tasks 3 --capacity 2
python3 formal/check_custody.py --tasks 4 --capacity 2
python3 -m unittest formal.test_custody -v
```

The first two commands traverse the complete reachable state graph if the configured state limit permits it. JSON output includes model bounds, invariants, state/transition counts, action coverage, reachability witnesses, Python version, and source SHA-256 digests. Exit code 0 means the finite exploration completed without a violation; 1 means a counterexample was found; 2 means invalid arguments or an incomplete exploration. The default 250,000-state resource cap and maximum eight tasks bound computation, not scientific acceptance. Results at a state cap are explicitly inconclusive.

The checker does not parse TLA+. The durable variant and TLA+ have the intended state/action mapping shown above; this correspondence has been reviewed, not proved. The Python checker omits implicit stuttering edges except where an enabled action naturally stutters. This does not alter the set of reachable states or the four state-invariant checks, but its transition count should not be equated to a TLC transition count.

### Negative controls

```sh
python3 formal/check_custody.py --tasks 2 --capacity 1 --variant volatile_ack
python3 formal/check_custody.py --tasks 2 --capacity 1 --variant no_dedup
```

Both are expected to exit 1 with a concrete counterexample, and automated tests require those failures. `volatile_ack` deliberately acknowledges local work without storing a durable copy; it violates recoverability immediately. `no_dedup` deliberately increments the server acceptance count on retries; it violates the at-most-one acceptance property. These mutants are test instruments, not proposed PDC algorithms. Reachability witnesses also require actual offline completion, a retry after acceptance, and local-capacity reclamation when capacity is nonzero, so an inert transition system cannot count as a successful normal test.

## TLC execution still required

The execution environment currently has Java but no installed TLC distribution. With an independently obtained and verified TLA+ tools JAR, the intended command, from the repository root, is:

```sh
java -cp /path/to/tla2tools.jar tlc2.TLC -config formal/tla/TaskCustody.cfg formal/tla/TaskCustody.tla
```

The placeholder path is not a provided dependency. No tool download, parser success, TLC run, Lean run, unbounded proof, implementation refinement, or independent reproduction is claimed. Record tool version, JAR digest, exact command, full output, and bounds when TLC is actually run. `CHECK_DEADLOCK FALSE` does not claim deadlock freedom or liveness; the model always permits a WAN toggle.

## Primary method references

- Leslie Lamport, [Specifying Systems, Chapter 14](https://lamport.azurewebsites.net/tla/book-02-03-04.pdf): finite reachable-state exploration, invariant checks, and negative-control checks against vacuous success.
- Leslie Lamport, [TLA+ Tools](https://lamport.org/tla/tools.html): SANY parsing, TLC model checking, and proof checking are distinct tool capabilities.

These references explain the method. They are not evidence that this repository's specification has passed TLC.
