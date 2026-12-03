"""Local Python diagnostics; no claim about target-device energy or performance."""

from __future__ import annotations

import time
import tracemalloc
from typing import Any, Callable


def measure_call(function: Callable[..., Any], *args: Any, **kwargs: Any) -> dict[str, Any]:
    """Measure one call, preserving its value or ordinary exception information.

    Requires exclusive ownership of the process's tracemalloc session. Allocation
    instrumentation changes execution cost; the output is diagnostic, not a
    controlled hardware comparison. KeyboardInterrupt/SystemExit propagate.
    """
    if not callable(function):
        raise TypeError("function must be callable")
    if tracemalloc.is_tracing():
        raise RuntimeError("measure_call requires an inactive tracemalloc session")
    value: Any = None
    error: dict[str, str] | None = None
    tracemalloc.start()
    started = time.perf_counter()
    try:
        try:
            value = function(*args, **kwargs)
        except Exception as exc:
            error = {"type": type(exc).__name__, "message": str(exc)}
        elapsed = time.perf_counter() - started
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()
    return {
        "status": "completed" if error is None else "error",
        "value": value,
        "error": error,
        "wall_time_seconds": elapsed,
        "python_peak_traced_bytes": peak,
        "scope": "local Python process diagnostics; not device performance or energy",
        "limitations": [
            "Allocation tracing adds overhead to the wall-time observation.",
            "Peak traced Python allocations are not process RSS or total system memory.",
            "No target-device energy, network delay, warmup, or cross-system comparison is measured.",
            "The caller must inspect status and preserve error records and environment metadata.",
        ],
    }
