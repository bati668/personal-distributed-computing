#!/usr/bin/env python3
"""Evaluate one candidate against a public synthetic workload via mandatory isolation.

This is a public development interface, not a holdout runner or an independence
claim. The candidate must print a result matching the documented trace schema.
"""

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from evaluation.correctness.checks import validate_result
from harness.orchestration.sandbox import run_candidate
from simulator.model import validate_workload
from simulator.workloads import public_workloads


def evaluate_candidate(candidate_dir, workload):
    validate_workload(workload)
    execution = run_candidate(Path(candidate_dir), {"schema_version": 1, "workload": workload})
    result = {"schema_version": 1, "scope": "public synthetic development trace check",
              "workload_id": workload["id"], "execution": execution,
              "independent_reproduction": False, "holdout_used": False,
              "scientific_validation": False, "status": "execution_failed"}
    if execution["status"] != "ok":
        return result
    output = execution["output"]
    if not isinstance(output, dict) or output.get("workload") != workload:
        result.update(status="invalid_candidate_result", errors=["candidate changed the supplied workload"])
        return result
    correctness = validate_result(output)
    result["correctness"] = correctness
    result["status"] = "trace_valid" if correctness["passed"] else "invalid_candidate_result"
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate", required=True, type=Path)
    parser.add_argument("--workload-id", default="offline-all-c3-s7")
    args = parser.parse_args()
    workloads = {w["id"]: w for w in public_workloads()}
    if args.workload_id not in workloads:
        parser.error("unknown public workload id")
    report = evaluate_candidate(args.candidate, workloads[args.workload_id])
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0 if report["status"] == "trace_valid" else 1


if __name__ == "__main__":
    raise SystemExit(main())
