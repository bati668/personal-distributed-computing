"""Execute only trusted public fixtures; archive raw paired runs without overwrite."""

import argparse
import hashlib
import json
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


def run_suite(output, *, source_revision):
    if not source_revision or len(source_revision) > 200:
        raise ValueError("record the starting revision; source hashes bind actual executed code")
    output = Path(output).resolve()
    holdout = ROOT / "evaluation" / "holdout"
    if output == holdout or holdout in output.parents:
        raise ValueError("the public fixture runner must not access holdout paths")
    output.mkdir(parents=True, exist_ok=False)
    source_hashes = {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in SOURCE_FILES}
    workloads = public_workloads()
    raw, correctness, diagnostics = [], [], []
    paired = {"recoverable_count": [], "authoritative_count": [], "local_completions": []}
    for workload in workloads:
        by_policy = {}
        for policy in ("remote_only", "local_fallback"):
            measurement = measure_call(simulate, workload, policy)
            if measurement["status"] != "completed":
                (output / "failure.json").write_bytes(encoded(measurement))
                raise RuntimeError("trusted fixture execution failed; failure record preserved")
            result = measurement.pop("value")
            measurement.update({"workload_id": workload["id"], "policy": policy})
            diagnostics.append(measurement)
            check = validate_result(result)
            raw.append(result)
            correctness.append({"workload_id": workload["id"], "policy": policy, **check})
            by_policy[policy] = result
        for metric, pairs in paired.items():
            pairs.append({"workload_id": workload["id"],
                          "baseline": by_policy["remote_only"]["summary"][metric],
                          "candidate": by_policy["local_fallback"]["summary"][metric]})
    analysis = {metric: paired_summary(pairs, seed=20261203, resamples=2000, confidence=0.95)
                for metric, pairs in paired.items()}
    scope = {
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
    artifacts = {
        "workloads.json": encoded(workloads),
        "raw_results.jsonl": b"".join((json.dumps(r, sort_keys=True, separators=(",", ":")) + "\n").encode() for r in raw),
        "correctness.json": encoded(correctness), "analysis.json": encoded(analysis),
        "performance_diagnostics.json": encoded(diagnostics),
        "scope.json": encoded(scope),
        "environment.json": encoded({"python": sys.version, "platform": platform.platform(),
                                     "machine": platform.machine(), "dependencies": "Python standard library"}),
    }
    for name, content in artifacts.items():
        (output / name).write_bytes(content)
    manifest = {
        "schema_version": 1, "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "starting_revision": source_revision,
        "source_sha256": source_hashes,
        "artifact_sha256": {p: hashlib.sha256(b).hexdigest() for p, b in artifacts.items()},
        "workload_count": len(workloads), "policy_runs": len(raw),
        "trace_checks_passed": sum(c["passed"] for c in correctness),
        "status": "completed" if all(c["passed"] for c in correctness) else "correctness_failure",
        "reproduction": "Regenerate into a new directory. Compare workload/raw/correctness/analysis hashes; wall time, allocation diagnostics and timestamp may differ.",
        **{k: v for k, v in scope.items() if k != "limitations"},
    }
    if source_hashes != {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest() for p in SOURCE_FILES}:
        manifest["status"] = "source_changed_during_run"
    (output / "manifest.json").write_bytes(encoded(manifest))
    return manifest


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
