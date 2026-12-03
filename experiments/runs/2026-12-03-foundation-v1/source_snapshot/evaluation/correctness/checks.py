#!/usr/bin/env python3
"""Replay public toy custody traces without trusting their reported summaries.

This is a semantic checker for the explicitly bounded simulator contract. It is
not an independent evaluator, a task-output quality checker, or holdout access.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


MAX_TASKS = 10_000
MAX_SLOTS = 100_000
MAX_EVENTS = 200_000
MAX_JSON_BYTES = 32 * 1024 * 1024
POLICIES = {"remote_only", "local_fallback"}
EVENTS = {
    "remote_commit", "local_complete", "reconcile", "local_capacity_block", "cache_miss"
}
SUMMARY_FIELDS = (
    "task_count", "authoritative_count", "recoverable_count", "local_pending_count",
    "local_completions", "remote_commits", "reconciliations", "local_capacity_blocks",
    "cache_misses", "peak_local_results",
)


def _integer(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def _identifier(value: Any) -> bool:
    return isinstance(value, str) and 0 < len(value) <= 256


def validate_workload(workload: Any) -> list[str]:
    """Return schema errors; limits bound checker work, not scientific success."""
    errors: list[str] = []
    if not isinstance(workload, dict):
        return ["workload must be an object"]
    if not _identifier(workload.get("id")):
        errors.append("workload.id must be a nonempty string of at most 256 characters")
    if not _integer(workload.get("seed")):
        errors.append("workload.seed must be an integer (not a boolean)")
    capacity = workload.get("local_capacity")
    if not _integer(capacity) or not 0 <= capacity <= MAX_TASKS:
        errors.append(f"workload.local_capacity must be an integer in [0, {MAX_TASKS}]")
    tasks = workload.get("tasks")
    if not isinstance(tasks, list) or len(tasks) > MAX_TASKS:
        errors.append(f"workload.tasks must be a list of at most {MAX_TASKS} tasks")
    else:
        seen: set[str] = set()
        for index, task in enumerate(tasks):
            if not isinstance(task, dict):
                errors.append(f"workload.tasks[{index}] must be an object")
                continue
            task_id = task.get("id")
            if not _identifier(task_id):
                errors.append(f"workload.tasks[{index}].id is invalid")
            elif task_id in seen:
                errors.append(f"duplicate task id: {task_id}")
            else:
                seen.add(task_id)
            if not isinstance(task.get("input_cached"), bool):
                errors.append(f"workload.tasks[{index}].input_cached must be a boolean")
    slots = workload.get("slots")
    if not isinstance(slots, list) or len(slots) > MAX_SLOTS:
        errors.append(f"workload.slots must be a list of at most {MAX_SLOTS} slots")
    else:
        for index, slot in enumerate(slots):
            if not isinstance(slot, dict) or not isinstance(slot.get("online"), bool):
                errors.append(f"workload.slots[{index}].online must be a boolean")
    return errors


def validate_result(result: Any) -> dict[str, Any]:
    """Check legal events and independently derive all ten aggregate fields.

    No scheduling optimality is assumed. Empty work and idle slots are legal.
    One computation attempt (including a blocked attempt) is allowed per slot.
    Reconciliation events must precede a computation attempt in an online slot.
    """
    errors: list[str] = []

    def finish(derived: dict[str, int] | None = None) -> dict[str, Any]:
        return {"passed": not errors, "errors": errors, "derived_summary": derived}

    if not isinstance(result, dict):
        errors.append("result must be an object")
        return finish()
    if not _integer(result.get("schema_version")) or result["schema_version"] != 1:
        errors.append("schema_version must be the integer 1")
    policy = result.get("policy")
    if not isinstance(policy, str) or policy not in POLICIES:
        errors.append("policy must be remote_only or local_fallback")
    errors.extend(validate_workload(result.get("workload")))
    trace = result.get("trace")
    if not isinstance(trace, list) or len(trace) > MAX_EVENTS:
        errors.append(f"trace must be a list of at most {MAX_EVENTS} events")
    summary = result.get("summary")
    if not isinstance(summary, dict):
        errors.append("summary must be an object")
    if errors:
        return finish()

    workload = result["workload"]
    tasks = {task["id"]: task for task in workload["tasks"]}
    slots = workload["slots"]
    capacity = workload["local_capacity"]
    authoritative: set[str] = set()
    pending: set[str] = set()
    attempted_slots: set[int] = set()
    previous_slot = -1
    counts = {field: 0 for field in SUMMARY_FIELDS}
    counts["task_count"] = len(tasks)

    for index, item in enumerate(trace):
        prefix = f"trace[{index}]"
        if not isinstance(item, dict):
            errors.append(f"{prefix} must be an object")
            continue
        slot = item.get("slot")
        event = item.get("event")
        task_id = item.get("task_id")
        if not _integer(slot) or not 0 <= slot < len(slots):
            errors.append(f"{prefix}.slot is outside the workload")
            continue
        if slot < previous_slot:
            errors.append(f"{prefix} is out of chronological order")
        previous_slot = max(previous_slot, slot)
        if not isinstance(event, str) or event not in EVENTS:
            errors.append(f"{prefix}.event is unknown")
            continue
        if not isinstance(task_id, str) or task_id not in tasks:
            errors.append(f"{prefix}.task_id is unknown")
            continue
        online = slots[slot]["online"]
        before = authoritative | pending

        if event == "reconcile":
            if policy != "local_fallback" or not online:
                errors.append(f"{prefix}: reconciliation requires online local_fallback")
                continue
            if slot in attempted_slots:
                errors.append(f"{prefix}: reconciliation must precede the slot's attempt")
                continue
            if task_id not in pending or task_id in authoritative:
                errors.append(f"{prefix}: reconciliation requires an unaccepted local result")
                continue
            pending.remove(task_id)
            authoritative.add(task_id)
            counts["reconciliations"] += 1
        else:
            if slot in attempted_slots:
                errors.append(f"{prefix}: more than one computation attempt in a slot")
                continue
            attempted_slots.add(slot)
            if task_id in authoritative or task_id in pending:
                errors.append(f"{prefix}: task was already completed")
                continue
            if event == "remote_commit":
                if not online:
                    errors.append(f"{prefix}: remote acceptance requires connectivity")
                    continue
                authoritative.add(task_id)
                counts["remote_commits"] += 1
            else:
                if policy != "local_fallback" or online:
                    errors.append(f"{prefix}: local attempts require offline local_fallback")
                    continue
                cached = tasks[task_id]["input_cached"]
                if event == "local_complete":
                    if not cached:
                        errors.append(f"{prefix}: local completion requires cached input")
                        continue
                    if len(pending) >= capacity:
                        errors.append(f"{prefix}: local result capacity exceeded")
                        continue
                    pending.add(task_id)
                    counts["local_completions"] += 1
                    counts["peak_local_results"] = max(counts["peak_local_results"], len(pending))
                elif event == "cache_miss":
                    if cached:
                        errors.append(f"{prefix}: cache miss reported for cached input")
                        continue
                    counts["cache_misses"] += 1
                elif event == "local_capacity_block":
                    if not cached:
                        errors.append(f"{prefix}: uncached input must be reported as a cache miss")
                        continue
                    if len(pending) < capacity:
                        errors.append(f"{prefix}: capacity block reported with available storage")
                        continue
                    counts["local_capacity_blocks"] += 1
        if not before <= (authoritative | pending):
            errors.append(f"{prefix}: acknowledged durable work was lost")
        if authoritative & pending:
            errors.append(f"{prefix}: authoritative and pending sets overlap")
        if len(pending) > capacity:
            errors.append(f"{prefix}: local capacity invariant failed")

    counts["authoritative_count"] = len(authoritative)
    counts["local_pending_count"] = len(pending)
    counts["recoverable_count"] = len(authoritative | pending)
    for field in SUMMARY_FIELDS:
        value = summary.get(field)
        if not _integer(value) or value < 0:
            errors.append(f"summary.{field} must be a nonnegative integer")
        elif value != counts[field]:
            errors.append(f"summary.{field}: reported {value}, replay derived {counts[field]}")
    return finish(counts)


def public_input_path(path: Path) -> Path:
    """Reject accidental holdout paths; this is not credential isolation."""
    expanded = path.expanduser()
    candidates = (expanded.absolute(), expanded.resolve())
    for candidate in candidates:
        if any(left == "evaluation" and right == "holdout"
               for left, right in zip(candidate.parts, candidate.parts[1:])):
            raise ValueError("public-input CLI refuses evaluation/holdout paths")
    return candidates[1]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("result", type=Path, help="public simulator result JSON")
    args = parser.parse_args()
    try:
        with public_input_path(args.result).open("rb") as handle:
            raw = handle.read(MAX_JSON_BYTES + 1)
        if len(raw) > MAX_JSON_BYTES:
            raise ValueError(f"input exceeds {MAX_JSON_BYTES} bytes")
        report = validate_result(json.loads(raw))
    except (OSError, ValueError, UnicodeError, RecursionError) as exc:
        report = {"passed": False, "errors": [str(exc)], "derived_summary": None}
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["passed"] else 1


if __name__ == "__main__":
    sys.exit(main())
