"""Preserve trusted public fixture runs; this is not independent evaluation."""

import argparse
import hashlib
import json
import os
import platform
import sys
from datetime import datetime, timezone
from pathlib import Path

from evaluation.correctness.checks import validate_result
from evaluation.performance.measure import measure_call
from evaluation.statistics.paired import paired_summary
from simulator.model import simulate
from simulator.workloads import public_workloads

ROOT = Path(__file__).resolve().parents[1]
SOURCE_FILES = ["simulator/model.py", "simulator/workloads.py", "simulator/run_suite.py",
                "algorithms/local_fallback.py", "baselines/remote_only.py",
                "evaluation/correctness/checks.py", "evaluation/statistics/paired.py",
                "evaluation/performance/measure.py"]


def encoded(value):
    return (json.dumps(value, ensure_ascii=True, sort_keys=True, indent=2, allow_nan=False) + "\n").encode()


def _sync_directory(path):
    descriptor = os.open(path, os.O_RDONLY | getattr(os, "O_DIRECTORY", 0))
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def _write_new(path, content):
    """Create a new artifact, flush its bytes, and persist its directory entry."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as handle:
        handle.write(content)
        handle.flush()
        os.fsync(handle.fileno())
    _sync_directory(path.parent)


def _append_record(path, value):
    line = (json.dumps(value, sort_keys=True, separators=(",", ":"), allow_nan=False) + "\n").encode()
    with path.open("ab") as handle:
        handle.write(line)
        handle.flush()
        os.fsync(handle.fileno())
    _sync_directory(path.parent)


def _write_state(output, state):
    temporary = output / "run_state.json.tmp"
    with temporary.open("wb") as handle:
        handle.write(encoded(state))
        handle.flush()
        os.fsync(handle.fileno())
    os.replace(temporary, output / "run_state.json")
    _sync_directory(output)


def _scope():
    return {
        "kind": "public_synthetic_infrastructure_exploration", "confirmatory": False,
        "hypothesis_validated": False, "independent_reproduction": False,
        "holdout_used": False, "additional_spending_jpy": 0,
        "limitations": ["No physical device, runtime continuation, AI inference, or external side effect is modeled.",
                        "Computation takes one abstract slot; reconciliation has zero modeled time and transfer cost.",
                        "Local capacity counts retained task results, not bytes; energy is not measured.",
                        "Inputs and runtime are assumed preloaded when input_cached is true; preparation is not priced.",
                        "The carried device and authoritative server never lose durable storage.",
                        "These deliberately chosen scenarios and repeated controls are not independent samples from real workloads.",
                        "Bootstrap intervals exercise the analysis pipeline; they do not support population or H3 inference."]}


def run_suite(output, *, source_revision):
    if not source_revision or len(source_revision) > 200:
        raise ValueError("record the starting revision; source hashes bind actual executed code")
    output = Path(output).resolve()
    holdout = ROOT / "evaluation" / "holdout"
    if output == holdout or holdout in output.parents:
        raise ValueError("the public fixture runner must not access holdout paths")
    output.mkdir(parents=True, exist_ok=False)
    _sync_directory(output.parent)
    raw, correctness, diagnostics = [], [], []
    state = {"status": "running", "stage": "initializing", "completed_count": 0,
             "checks_count": 0, "diagnostics_count": 0, "workload_id": None, "policy": None,
             "starting_revision": source_revision}
    execution_error = None
    manifest = None
    try:
        _write_state(output, state)
        # Read each source once: archived bytes and their hashes cannot disagree.
        sources = {p: (ROOT / p).read_bytes() for p in SOURCE_FILES}
        source_hashes = {p: hashlib.sha256(content).hexdigest() for p, content in sources.items()}
        for name, content in sources.items():
            _write_new(output / "source_snapshot" / name, content)
        # Persist the directory hierarchy as well as individual source files.
        for directory in sorted((p for p in (output / "source_snapshot").rglob("*") if p.is_dir()),
                                key=lambda p: len(p.parts), reverse=True):
            _sync_directory(directory)
        _sync_directory(output / "source_snapshot")
        _sync_directory(output)
        archive = {"schema_version": 1, "starting_revision": source_revision,
                   "source_sha256": source_hashes, "snapshot_root": "source_snapshot"}
        _write_new(output / "source_archive.json", encoded(archive))
        scope = _scope()
        environment = {"python": sys.version, "platform": platform.platform(),
                       "machine": platform.machine(), "dependencies": "Python standard library"}
        _write_new(output / "scope.json", encoded(scope))
        _write_new(output / "environment.json", encoded(environment))
        workloads = public_workloads()
        _write_new(output / "workloads.json", encoded(workloads))
        for name in ("raw_results.jsonl", "correctness.jsonl", "performance_diagnostics.jsonl"):
            _write_new(output / name, b"")
        paired = {"recoverable_count": [], "authoritative_count": [], "local_completions": []}
        state["stage"] = "execution"
        for workload in workloads:
            by_policy = {}
            for policy in ("remote_only", "local_fallback"):
                state.update(workload_id=workload["id"], policy=policy)
                _write_state(output, state)
                measurement = measure_call(simulate, workload, policy)
                result = measurement.pop("value", None)
                measurement.update({"workload_id": workload["id"], "policy": policy})
                _append_record(output / "performance_diagnostics.jsonl", measurement)
                diagnostics.append(measurement)
                state["diagnostics_count"] = len(diagnostics)
                if measurement["status"] != "completed":
                    execution_error = measurement.get("error")
                    raise RuntimeError("trusted fixture execution failed; diagnostics preserved")
                # Keep the output even if the subsequent evaluator itself fails.
                _append_record(output / "raw_results.jsonl", result)
                raw.append(result)
                state["completed_count"] = len(raw)
                _write_state(output, state)
                check = {"workload_id": workload["id"], "policy": policy, **validate_result(result)}
                _append_record(output / "correctness.jsonl", check)
                correctness.append(check)
                state["checks_count"] = len(correctness)
                _write_state(output, state)
                by_policy[policy] = result
            for metric, pairs in paired.items():
                pairs.append({"workload_id": workload["id"],
                              "baseline": by_policy["remote_only"]["summary"][metric],
                              "candidate": by_policy["local_fallback"]["summary"][metric]})
        state.update(stage="analysis", workload_id=None, policy=None)
        _write_state(output, state)
        analysis = {metric: paired_summary(pairs, seed=20261203, resamples=2000, confidence=0.95)
                    for metric, pairs in paired.items()}
        for name, value in (("correctness.json", correctness), ("analysis.json", analysis),
                            ("performance_diagnostics.json", diagnostics)):
            _write_new(output / name, encoded(value))
        status = "completed" if all(c["passed"] for c in correctness) else "correctness_failure"
        if source_hashes != {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in SOURCE_FILES}:
            status = "source_changed_during_run"
        state.update(status="completed" if status == "completed" else "failed", stage="finished")
        _write_state(output, state)
        artifact_names = ("workloads.json", "raw_results.jsonl", "correctness.json", "analysis.json",
                          "performance_diagnostics.json", "scope.json", "environment.json",
                          "correctness.jsonl", "performance_diagnostics.jsonl", "source_archive.json", "run_state.json")
        manifest = {
            "schema_version": 1, "created_at_utc": datetime.now(timezone.utc).isoformat(),
            "starting_revision": source_revision, "source_sha256": source_hashes,
            "artifact_sha256": {p: hashlib.sha256((output / p).read_bytes()).hexdigest() for p in artifact_names},
            "workload_count": len(workloads), "policy_runs": len(raw),
            "trace_checks_passed": sum(c["passed"] for c in correctness), "status": status,
            "reproduction": "Regenerate into a new directory. Compare workload/raw/correctness/analysis hashes; wall time, allocation diagnostics and timestamp may differ.",
            **{k: v for k, v in scope.items() if k != "limitations"},
        }
        if status != "completed":
            _write_new(output / "failure.json", encoded({
                **state, "error": {"type": status, "message": "completed observations retained; run failed validation"}}))
        _write_new(output / "manifest.json", encoded(manifest))
        return manifest
    except BaseException as error:
        state["status"] = "failed"
        failure = {**state, "error": execution_error or {"type": type(error).__name__, "message": str(error)}}
        try:
            _write_state(output, state)
            _write_new(output / "failure.json", encoded(failure))
        except OSError as preservation_error:
            error.add_note(f"Could not finish failure metadata: {preservation_error}")
        raise


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--source-revision", required=True)
    args = parser.parse_args()
    try:
        manifest = run_suite(args.output, source_revision=args.source_revision)
    except (ValueError, OSError, RuntimeError) as error:
        print(json.dumps({"status": "error", "error": str(error)}))
        return 1
    print(json.dumps(manifest, indent=2, sort_keys=True))
    return 0 if manifest["status"] == "completed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
