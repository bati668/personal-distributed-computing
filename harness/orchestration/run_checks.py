#!/usr/bin/env python3
"""Run repository and infrastructure checks; never count these as H3 validation."""

import argparse
import hashlib
import importlib.util
import io
import json
import platform
import sys
import unittest
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from harness.orchestration.check_repository import check

TEST_ROOTS = ("simulator", "formal", "evaluation/correctness", "evaluation/statistics",
              "evaluation/performance", "harness/orchestration")


def run_checks():
    suite = unittest.TestSuite()
    test_files = sorted(p for folder in TEST_ROOTS for p in (ROOT / folder).glob("test_*.py"))
    sources = {}
    for path in test_files:
        relative = path.relative_to(ROOT).as_posix()
        name = "pdc_test_" + "_".join(path.relative_to(ROOT).parts).replace(".", "_")
        spec = importlib.util.spec_from_file_location(name, path)
        module = importlib.util.module_from_spec(spec)
        sys.modules[name] = module
        spec.loader.exec_module(module)
        suite.addTests(unittest.defaultTestLoader.loadTestsFromModule(module))
        sources[relative] = hashlib.sha256(path.read_bytes()).hexdigest()
    text_stream = io.StringIO()
    result = unittest.TextTestRunner(stream=text_stream, verbosity=2).run(suite)
    repository = check(ROOT)
    return {
        "schema_version": 1, "checked_at_utc": datetime.now(timezone.utc).isoformat(),
        "status": "passed" if result.wasSuccessful() and repository["ok"] else "failed",
        "python": sys.version, "platform": platform.platform(),
        "unit_tests": {"run": result.testsRun, "failures": len(result.failures),
                       "errors": len(result.errors), "skipped": len(result.skipped),
                       "failed_test_ids": [t.id() for t, _ in result.failures + result.errors],
                       "skipped_tests": [{"id": t.id(), "reason": why} for t, why in result.skipped]},
        "test_source_sha256": sources, "test_log": text_stream.getvalue(),
        "repository": repository, "scope": "infrastructure correctness and rejection tests",
        "sandbox_tests_include_mocks": True, "sandbox_execution_proved_by_unit_test_count": False,
        "scientific_hypothesis_validation": False, "independent_reproduction": False,
        "holdout_accessed": False, "additional_spending_jpy": 0,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.output:
        output = args.output.resolve()
        holdout = ROOT / "evaluation" / "holdout"
        if output == holdout or holdout in output.parents:
            parser.error("holdout paths are forbidden")
        if output.exists():
            parser.error("refusing to overwrite a prior run record")
    handle = None
    try:
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            handle = args.output.open("x", encoding="utf-8")
            handle.write('{"status":"running","scope":"infrastructure checks"}\n')
            handle.flush()
        try:
            report = run_checks()
        except Exception as error:
            report = {"status": "runner_error", "error_type": type(error).__name__,
                      "error": str(error), "scientific_hypothesis_validation": False}
        payload = json.dumps(report, indent=2, sort_keys=True) + "\n"
        if handle is not None:
            handle.seek(0)
            handle.write(payload)
            handle.truncate()
    finally:
        if handle is not None:
            handle.close()
    print(payload, end="")
    return 0 if report["status"] == "passed" else 1


if __name__ == "__main__":
    raise SystemExit(main())
