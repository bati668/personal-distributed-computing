"""Exploratory policy for the public task-custody simulator.

This assumes a reliable carried device and preloaded inputs/runtime. It is not
a new offline-computing method, a device implementation, or a validated claim.
"""

from baselines.remote_only import choose_action as remote_action


def choose_action(tasks, completed, *, online, local_pending_count, local_capacity):
    if online:
        return remote_action(tasks, completed, online=True,
                             local_pending_count=local_pending_count,
                             local_capacity=local_capacity)
    unfinished = [task for task in tasks if task["id"] not in completed]
    if not unfinished:
        return None
    cached = [task for task in unfinished if task["input_cached"]]
    if not cached:
        return "cache_miss", unfinished[0]["id"]
    task_id = cached[0]["id"]
    if local_pending_count >= local_capacity:
        return "local_capacity_block", task_id
    return "local_complete", task_id
