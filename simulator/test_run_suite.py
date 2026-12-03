"""Failure injection for artifact preservation, not scientific experiments."""

import hashlib
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from simulator import run_suite as runner


def small_workloads():
    return [{"id": name, "seed": seed, "local_capacity": 1,
             "tasks": [{"id": "a", "input_cached": True}, {"id": "b", "input_cached": True}],
             "slots": [{"online": False}, {"online": True}]}
            for seed, name in enumerate(("fixture-one", "fixture-two"))]


def records(path):
    return [json.loads(line) for line in path.read_text().splitlines()]


class RunPreservationChecks(unittest.TestCase):
    def test_execution_failure_keeps_completed_runs_and_failed_diagnostic(self):
        original = runner.simulate
        attempts = 0

        def fail_on_third(workload, policy):
            nonlocal attempts
            attempts += 1
            if attempts == 3:
                raise ValueError("injected execution failure")
            return original(workload, policy)

        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "run"
            with patch.object(runner, "public_workloads", side_effect=small_workloads), \
                    patch.object(runner, "simulate", side_effect=fail_on_third), \
                    self.assertRaises(RuntimeError):
                runner.run_suite(output, source_revision="test-fixtures-only")
            self.assertEqual(len(records(output / "raw_results.jsonl")), 2)
            self.assertEqual(len(records(output / "correctness.jsonl")), 2)
            self.assertEqual(len(records(output / "performance_diagnostics.jsonl")), 3)
            failure = json.loads((output / "failure.json").read_text())
            self.assertEqual(failure["completed_count"], 2)
            self.assertEqual(failure["workload_id"], "fixture-two")
            self.assertEqual(failure["policy"], "remote_only")
            self.assertEqual(failure["error"]["type"], "ValueError")
            self.assertEqual(failure["error"]["message"], "injected execution failure")
            self.assertEqual(json.loads((output / "run_state.json").read_text())["status"], "failed")
            self.assertTrue((output / "workloads.json").exists())
            self.assertTrue((output / "source_archive.json").exists())

    def test_analysis_failure_keeps_every_completed_observation(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "run"
            with patch.object(runner, "public_workloads", side_effect=small_workloads), \
                    patch.object(runner, "paired_summary", side_effect=ValueError("injected analysis failure")), \
                    self.assertRaises(ValueError):
                runner.run_suite(output, source_revision="test-fixtures-only")
            for name in ("raw_results.jsonl", "correctness.jsonl", "performance_diagnostics.jsonl"):
                self.assertEqual(len(records(output / name)), 4)
            failure = json.loads((output / "failure.json").read_text())
            self.assertEqual(failure["stage"], "analysis")
            self.assertEqual(failure["completed_count"], 4)
            self.assertIsNone(failure["workload_id"])
            self.assertIsNone(failure["policy"])
            self.assertEqual(failure["error"]["message"], "injected analysis failure")
            self.assertFalse((output / "analysis.json").exists())

    def test_existing_output_directory_is_refused_unchanged(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "run"
            output.mkdir()
            marker = output / "existing-evidence.txt"
            marker.write_bytes(b"preserve previous results\n")
            with self.assertRaises(FileExistsError):
                runner.run_suite(output, source_revision="test-fixtures-only")
            self.assertEqual(list(output.iterdir()), [marker])
            self.assertEqual(marker.read_bytes(), b"preserve previous results\n")

    def test_success_archives_exact_sources_and_compatible_complete_artifacts(self):
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "run"
            with patch.object(runner, "public_workloads", side_effect=small_workloads):
                manifest = runner.run_suite(output, source_revision="test-fixtures-only")
            self.assertEqual(manifest["status"], "completed")
            self.assertEqual(manifest["policy_runs"], 4)
            self.assertEqual(manifest["trace_checks_passed"], 4)
            for name, digest in manifest["source_sha256"].items():
                archived = (output / "source_snapshot" / name).read_bytes()
                self.assertEqual(hashlib.sha256(archived).hexdigest(), digest)
                self.assertEqual(archived, (runner.ROOT / name).read_bytes())
            for name, digest in manifest["artifact_sha256"].items():
                self.assertEqual(hashlib.sha256((output / name).read_bytes()).hexdigest(), digest)
            self.assertEqual(json.loads((output / "correctness.json").read_text()),
                             records(output / "correctness.jsonl"))
            self.assertEqual(json.loads((output / "performance_diagnostics.json").read_text()),
                             records(output / "performance_diagnostics.jsonl"))
            state = json.loads((output / "run_state.json").read_text())
            self.assertEqual(state["status"], "completed")
            self.assertEqual(state["completed_count"], 4)
            self.assertFalse((output / "failure.json").exists())


if __name__ == "__main__":
    unittest.main()
