"""Public, deliberately selected scenario matrix; never a hidden holdout."""

import random


def public_workloads():
    records = []
    for network in ("online", "offline", "intermittent", "late_return"):
        for cache in ("none", "partial", "all"):
            for capacity in (0, 3):
                for seed in (7, 29):
                    network_rng = random.Random(seed)
                    cache_rng = random.Random(seed + 1)
                    if network == "online":
                        slots = [True] * 6
                    elif network == "offline":
                        slots = [False] * 6
                    elif network == "late_return":
                        slots = [False] * 4 + [True] * 2
                    else:
                        slots = [network_rng.random() >= 0.5 for _ in range(6)]
                    cached = set(cache_rng.sample(range(6), 3)) if cache == "partial" else set()
                    records.append({
                        "id": f"{network}-{cache}-c{capacity}-s{seed}", "seed": seed,
                        "tasks": [{"id": f"task-{i}", "input_cached": cache == "all" or i in cached}
                                  for i in range(6)],
                        "slots": [{"online": online} for online in slots],
                        "local_capacity": capacity,
                        "scenario": {"network": network, "cache": cache},
                    })
    return records
