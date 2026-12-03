# Performance evaluation

Status: local Python execution diagnostics are implemented. Target-device performance, energy, real network conditions, and an approved comparative performance protocol remain unimplemented.

[`measure.py`](measure.py) exposes `measure_call(function, *args, **kwargs)`. It invokes the function once and returns a JSON-compatible record when the function's own result is JSON-compatible:

| Field | Meaning |
|---|---|
| `status` | `completed` or `error` |
| `value` | Return value of a successful call |
| `error` | Ordinary exception type and message, or null |
| `wall_time_seconds` | Locally observed duration using `time.perf_counter()` |
| `python_peak_traced_bytes` | Peak allocation observation from the helper's `tracemalloc` session |
| `scope` and `limitations` | Explicit boundaries of these observations |

Exception records retain unsuccessful calls for the caller to preserve and inspect. `KeyboardInterrupt` and `SystemExit` propagate after tracer cleanup. The helper refuses to run if another allocation-tracing session is already active, so it cannot reset or stop a caller's existing measurements. It is intended for serial diagnostics with exclusive ownership of that tracing session; it is not a thread-safe profiler.

Allocation tracing adds overhead to the wall-time observation. Traced Python allocations do not measure total process RSS, simulator-modeled storage, target-device memory, or energy. A single instrumented run does not control warmup, interference, CPU scheduling, network conditions, or task quality. Do not label these diagnostics a phone/edge/cloud performance comparison. Simulated time slots also must not be relabeled as measured milliseconds or joules.

The caller must preserve the environment, code and workload revisions, full result, errors, and any repetitions. Real studies still require comparable task semantics, appropriate existing baselines, hardware/runtime details, warm/cold conditions, and the approved measurement plan. This infrastructure introduces no numerical research acceptance threshold and does not read holdout material.

Run the persistent checks from the repository root:

```sh
python3 -m unittest evaluation.performance.test_measure -v
```

[`test_measure.py`](test_measure.py) covers successful result preservation, allocation observations, failed-call records, existing tracer ownership, and interrupt cleanup.
