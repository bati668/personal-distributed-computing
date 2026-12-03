#!/usr/bin/env python3
"""Exhaust a small task-custody state graph; this is not TLC or a proof assistant."""

from __future__ import annotations

import argparse
from collections import Counter, deque
from dataclasses import dataclass
import hashlib
import json
from pathlib import Path
import sys
from typing import Iterator


VARIANTS = ("durable", "volatile_ack", "no_dedup")
INVARIANTS = (
    "TypeOK",
    "AcknowledgedRecoverable",
    "SingleAuthoritativeCommit",
    "CapacityRespected",
)


@dataclass(frozen=True)
class State:
    online: bool
    local: int
    acknowledged: int
    commits: tuple[int, ...]

    def public(self) -> dict:
        return {
            "online": self.online,
            "local_durable": [i for i in range(len(self.commits)) if self.local & (1 << i)],
            "acknowledged": [i for i in range(len(self.commits)) if self.acknowledged & (1 << i)],
            "authoritative_commit_counts": list(self.commits),
        }


def violations(state: State, tasks: int, capacity: int) -> list[str]:
    mask = (1 << tasks) - 1
    accepted = sum(1 << i for i, count in enumerate(state.commits) if count > 0)
    checks = {
        "TypeOK": (
            type(state.online) is bool
            and type(state.local) is int and 0 <= state.local <= mask
            and type(state.acknowledged) is int and 0 <= state.acknowledged <= mask
            and len(state.commits) == tasks
            and all(type(count) is int and 0 <= count <= 2 for count in state.commits)
        ),
        "AcknowledgedRecoverable": state.acknowledged & ~(state.local | accepted) == 0,
        "SingleAuthoritativeCommit": all(count <= 1 for count in state.commits),
        "CapacityRespected": state.local.bit_count() <= capacity,
    }
    return [name for name, valid in checks.items() if not valid]


def successors(state: State, capacity: int, variant: str) -> Iterator[tuple[str, State]]:
    """The durable variant mirrors the actions of tla/TaskCustody.tla.

    Submit and Confirm are separate: an acknowledgment can be lost after the
    server accepts a result, so a client may submit the same task repeatedly.
    """
    yield "ToggleWAN", State(not state.online, state.local, state.acknowledged, state.commits)
    for task, count in enumerate(state.commits):
        bit = 1 << task
        if not (state.acknowledged & bit) and count == 0 and state.local.bit_count() < capacity:
            # Fault injection: acknowledge a result without persisting it.
            local = state.local if variant == "volatile_ack" else state.local | bit
            yield f"CompleteLocal({task})", State(state.online, local, state.acknowledged | bit, state.commits)
        if state.online and count == 0:
            commits = list(state.commits)
            commits[task] = 1
            yield f"CompleteRemote({task})", State(state.online, state.local, state.acknowledged | bit, tuple(commits))
        if state.online and state.local & bit:
            commits = list(state.commits)
            # The mutant stops at 2 because reaching 2 already violates safety.
            commits[task] = min(count + 1, 2) if variant == "no_dedup" else 1
            yield f"Submit({task})", State(state.online, state.local, state.acknowledged, tuple(commits))
            if count == 1:
                yield f"Confirm({task})", State(state.online, state.local & ~bit, state.acknowledged, state.commits)


def _trace(last: State, parents: dict[State, tuple[State | None, str]]) -> list[dict]:
    trace = []
    current = last
    while True:
        previous, action = parents[current]
        trace.append({"action": action, "state": current.public()})
        if previous is None:
            break
        current = previous
    return list(reversed(trace))


def check(tasks: int = 3, capacity: int = 2, variant: str = "durable", max_states: int = 250_000) -> dict:
    if type(tasks) is not int or not 1 <= tasks <= 8:
        raise ValueError("tasks must be an integer between 1 and 8")
    if type(capacity) is not int or not 0 <= capacity <= tasks:
        raise ValueError("capacity must be an integer between 0 and tasks")
    if variant not in VARIANTS:
        raise ValueError(f"variant must be one of {VARIANTS}")
    if type(max_states) is not int or not 1 <= max_states <= 1_000_000:
        raise ValueError("max_states must be an integer between 1 and 1000000")

    initial = State(False, 0, 0, (0,) * tasks)
    parents = {initial: (None, "Init")}
    queue = deque([initial])
    actions = Counter()
    transitions = 0
    explored = 0
    started = 0
    frontier = 0
    result = "satisfied_within_bound"
    counterexample = None
    witnesses = {"offline_local_completion": False, "retry_after_acceptance": False, "reclaimed_local_capacity": False}
    while queue:
        current = queue.popleft()
        started += 1
        for action, following in successors(current, capacity, variant):
            transitions += 1
            kind = action.split("(", 1)[0]
            actions[kind] += 1
            witnesses["offline_local_completion"] |= kind == "CompleteLocal" and not current.online
            witnesses["retry_after_acceptance"] |= kind == "Submit" and following == current
            witnesses["reclaimed_local_capacity"] |= kind == "Confirm"
            failed = violations(following, tasks, capacity)
            if failed:
                if following not in parents:
                    parents[following] = (current, action)
                result = "counterexample_found"
                counterexample = {"violated_invariants": failed, "trace": _trace(following, parents)}
                frontier = len(queue)
                queue.clear()
                break
            if following not in parents:
                if len(parents) >= max_states:
                    result = "inconclusive_state_limit"
                    frontier = len(queue) + 1
                    queue.clear()
                    break
                parents[following] = (current, action)
                queue.append(following)
        if result != "satisfied_within_bound":
            break
        explored += 1

    source_root = Path(__file__).resolve().parent
    digests = {}
    for relative in ("check_custody.py", "tla/TaskCustody.tla", "tla/TaskCustody.cfg"):
        source = source_root / relative
        if source.is_file():
            digests[relative] = hashlib.sha256(source.read_bytes()).hexdigest()
    return {
        "schema_version": 1,
        "model": "task_custody_v1",
        "evidence_class": "bounded_synthetic_model_check",
        "result": result,
        "parameters": {"tasks": tasks, "capacity": capacity, "variant": variant, "max_states": max_states},
        "invariants": list(INVARIANTS),
        "exploration_complete": result == "satisfied_within_bound",
        "states_discovered": len(parents),
        "states_expanded": explored,
        "states_expansion_started": started,
        "transitions_examined": transitions,
        "unexpanded_frontier_at_stop": frontier,
        "action_coverage": dict(sorted(actions.items())),
        "reachability_witnesses": witnesses,
        "counterexample": counterexample,
        "python_version": sys.version.split()[0],
        "source_sha256": digests,
        "tlc_executed": False,
        "unbounded_proof": False,
        "implementation_refinement_checked": False,
        "independent_reproduction": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--tasks", type=int, default=3)
    parser.add_argument("--capacity", type=int, default=2)
    parser.add_argument("--variant", choices=VARIANTS, default="durable")
    parser.add_argument("--max-states", type=int, default=250_000)
    args = parser.parse_args()
    try:
        result = check(args.tasks, args.capacity, args.variant, args.max_states)
    except ValueError as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["exploration_complete"] else (1 if result["counterexample"] else 2)


if __name__ == "__main__":
    raise SystemExit(main())
