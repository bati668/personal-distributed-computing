"""Deterministic, discrete-slot infrastructure model; no physical timing model."""

import copy

from algorithms.local_fallback import choose_action as fallback_action
from baselines.remote_only import choose_action as remote_action

POLICIES = {"remote_only": remote_action, "local_fallback": fallback_action}


def validate_workload(workload):
    if not isinstance(workload, dict):
        raise ValueError("workload must be an object")
    if not isinstance(workload.get("id"), str) or not workload["id"]:
        raise ValueError("nonempty workload id required")
    if type(workload.get("seed")) is not int:
        raise ValueError("integer seed required")
    tasks, slots = workload.get("tasks"), workload.get("slots")
    if not isinstance(tasks, list) or not 1 <= len(tasks) <= 1000:
        raise ValueError("tasks must contain 1..1000 public synthetic entries")
    if not isinstance(slots, list) or not 1 <= len(slots) <= 10000:
        raise ValueError("slots must contain 1..10000 entries")
    seen = set()
    for task in tasks:
        if not isinstance(task, dict) or not isinstance(task.get("id"), str) or not task["id"]:
            raise ValueError("task ids must be nonempty strings")
        if task["id"] in seen or type(task.get("input_cached")) is not bool:
            raise ValueError("task ids must be unique and cache flags boolean")
        seen.add(task["id"])
    if any(not isinstance(s, dict) or type(s.get("online")) is not bool for s in slots):
        raise ValueError("every slot must contain a boolean online flag")
    capacity = workload.get("local_capacity")
    if type(capacity) is not int or not 0 <= capacity <= 1000:
        raise ValueError("local_capacity must be an integer in 0..1000")


def simulate(workload, policy):
    """Run a trusted built-in policy. Arbitrary candidate code uses the sandbox."""
    validate_workload(workload)
    if policy not in POLICIES:
        raise ValueError("unknown policy")
    workload = copy.deepcopy(workload)
    tasks = workload["tasks"]
    local, authoritative, trace = set(), set(), []
    counters = {"local_completions": 0, "remote_commits": 0,
                "reconciliations": 0, "local_capacity_blocks": 0, "cache_misses": 0}
    peak = 0
    count_for = {"local_complete": "local_completions", "remote_commit": "remote_commits",
                 "reconcile": "reconciliations", "local_capacity_block": "local_capacity_blocks",
                 "cache_miss": "cache_misses"}
    for slot, state in enumerate(workload["slots"]):
        if state["online"]:
            # Deterministic task-ID order; transfer is zero-cost in this toy model.
            for task_id in sorted(local):
                authoritative.add(task_id)
                trace.append({"slot": slot, "event": "reconcile", "task_id": task_id})
                counters["reconciliations"] += 1
            local.clear()
        action = POLICIES[policy](tasks, frozenset(local | authoritative),
                                   online=state["online"], local_pending_count=len(local),
                                   local_capacity=workload["local_capacity"])
        if action is not None:
            event, task_id = action
            if event == "local_complete":
                local.add(task_id)
                peak = max(peak, len(local))
            elif event == "remote_commit":
                authoritative.add(task_id)
            counters[count_for[event]] += 1
            trace.append({"slot": slot, "event": event, "task_id": task_id})
    return {"schema_version": 1, "policy": policy, "workload": workload, "trace": trace,
            "summary": {"task_count": len(tasks), "authoritative_count": len(authoritative),
                        "recoverable_count": len(authoritative | local),
                        "local_pending_count": len(local), **counters,
                        "peak_local_results": peak}}
