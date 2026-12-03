"""Public infrastructure fixture, not an approved scientific H3 baseline."""


def choose_action(tasks, completed, *, online, local_pending_count, local_capacity):
    """Complete one unfinished task when WAN service is available."""
    if online:
        for task in tasks:
            if task["id"] not in completed:
                return "remote_commit", task["id"]
    return None
