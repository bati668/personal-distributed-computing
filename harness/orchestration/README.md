# Research orchestration

- [Canonical research loop](research_loop.md)
- [Iteration and user-report template](report_template.md)
- [Repository checker](check_repository.py)
- [Infrastructure check runner](run_checks.py)
- [Candidate sandbox](sandbox.py) and [runtime assumptions](sandbox_runtime.md)
- [Public candidate trace evaluation](evaluate_public_candidate.py)
- [Public simulation suite](../../simulator/run_suite.py)

The active scheduler is an hourly ChatGPT automation, with a separate daily human-review report. The schedule does not imply a dedicated continuously running process. The commands implement bounded local steps and fail visibly when required capabilities are unavailable; no continuously deployed orchestration service or independent evaluator account exists.

Use `python3 harness/orchestration/run_checks.py` to run maintenance and executable infrastructure tests. `python3 harness/orchestration/sandbox.py probe` reports whether this host can establish the candidate boundary. A successful unit-test count, especially tests using mocks, is not evidence that the actual sandbox ran. Preserve the real probe result separately.

The public evaluator accepts only a named built-in synthetic workload and a candidate directory with `main.py`. The candidate receives JSON on stdin and must emit one JSON trace result on stdout. The supplied workload must be unchanged; summaries are independently recomputed. No private dataset input or holdout-reading mode is provided.

Run the repository checker before recording a completed maintenance or research iteration. Its success covers only the checks it actually performs. Failures require investigation and an accurate progress report; never update protected reference hashes to make unexplained changes pass.
