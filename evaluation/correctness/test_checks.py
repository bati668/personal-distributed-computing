"""Adversarial trace and input checks for the public toy model."""

import copy
from pathlib import Path
import tempfile
import unittest

try:
    from evaluation.correctness.checks import public_input_path, validate_result, validate_workload
except ModuleNotFoundError:
    from checks import public_input_path, validate_result, validate_workload


def fixture():
    return {
        "schema_version": 1,
        "policy": "local_fallback",
        "workload": {
            "id": "reconciliation-fixture", "seed": 7, "local_capacity": 2,
            "tasks": [{"id": task_id, "input_cached": True} for task_id in ["a", "b", "c"]],
            "slots": [{"online": value} for value in [False, False, True, True]],
        },
        "trace": [
            {"slot": 0, "event": "local_complete", "task_id": "a"},
            {"slot": 1, "event": "local_complete", "task_id": "b"},
            {"slot": 2, "event": "reconcile", "task_id": "a"},
            {"slot": 2, "event": "reconcile", "task_id": "b"},
            {"slot": 2, "event": "remote_commit", "task_id": "c"},
        ],
        "summary": {
            "task_count": 3, "authoritative_count": 3, "recoverable_count": 3,
            "local_pending_count": 0, "local_completions": 2, "remote_commits": 1,
            "reconciliations": 2, "local_capacity_blocks": 0, "cache_misses": 0,
            "peak_local_results": 2,
        },
    }


class TraceChecks(unittest.TestCase):
    def assert_rejected(self, result, text):
        report = validate_result(result)
        self.assertFalse(report["passed"], report)
        self.assertTrue(any(text in error for error in report["errors"]), report)

    def test_reconciliation_preserves_recoverable_results(self):
        result = fixture()
        before = copy.deepcopy(result)
        report = validate_result(result)
        self.assertTrue(report["passed"], report)
        self.assertEqual(report["derived_summary"], result["summary"])
        self.assertEqual(result, before)

    def test_pending_is_recoverable_but_not_authoritative(self):
        result = fixture()
        result["trace"] = result["trace"][:2]
        result["summary"].update(authoritative_count=0, recoverable_count=2,
                                 local_pending_count=2, remote_commits=0, reconciliations=0)
        self.assertTrue(validate_result(result)["passed"])

    def test_remote_only_idling_offline_is_legal(self):
        result = fixture()
        result["policy"] = "remote_only"
        result["trace"] = [{"slot": 2, "event": "remote_commit", "task_id": "a"}]
        result["summary"].update(authoritative_count=1, recoverable_count=1,
                                 local_completions=0, reconciliations=0, peak_local_results=0)
        self.assertTrue(validate_result(result)["passed"])

    def test_empty_workload_is_legal(self):
        result = fixture()
        result["workload"].update(tasks=[], slots=[], local_capacity=0)
        result["trace"] = []
        result["summary"] = {key: 0 for key in result["summary"]}
        self.assertTrue(validate_result(result)["passed"])

    def test_forged_summary_rejected(self):
        result = fixture()
        result["summary"]["recoverable_count"] = 30
        self.assert_rejected(result, "replay derived")

    def test_boolean_summary_rejected(self):
        result = fixture()
        result["summary"]["remote_commits"] = True
        self.assert_rejected(result, "nonnegative integer")

    def test_missing_summary_field_rejected(self):
        result = fixture()
        del result["summary"]["remote_commits"]
        self.assert_rejected(result, "summary.remote_commits")

    def test_remote_completion_offline_rejected(self):
        result = fixture()
        result["trace"][0]["event"] = "remote_commit"
        self.assert_rejected(result, "requires connectivity")

    def test_uncached_local_completion_rejected(self):
        result = fixture()
        result["workload"]["tasks"][0]["input_cached"] = False
        self.assert_rejected(result, "requires cached input")

    def test_capacity_overflow_rejected(self):
        result = fixture()
        result["workload"]["local_capacity"] = 1
        self.assert_rejected(result, "capacity exceeded")

    def test_double_compute_slot_rejected(self):
        result = fixture()
        result["trace"][1]["slot"] = 0
        self.assert_rejected(result, "more than one computation")

    def test_duplicate_authoritative_completion_rejected(self):
        result = fixture()
        result["trace"].append({"slot": 3, "event": "remote_commit", "task_id": "c"})
        self.assert_rejected(result, "already completed")

    def test_duplicate_reconciliation_rejected(self):
        result = fixture()
        result["trace"].insert(3, {"slot": 2, "event": "reconcile", "task_id": "a"})
        self.assert_rejected(result, "requires an unaccepted")

    def test_reconcile_after_compute_rejected(self):
        result = fixture()
        result["trace"][2:] = [result["trace"][4], result["trace"][2], result["trace"][3]]
        self.assert_rejected(result, "must precede")

    def test_baseline_cannot_use_local_fallback(self):
        result = fixture()
        result["policy"] = "remote_only"
        self.assert_rejected(result, "offline local_fallback")

    def test_unknown_event_task_and_invalid_slot_rejected(self):
        for key, value, text in [("event", "silently_drop", "unknown"),
                                  ("task_id", "missing", "unknown"),
                                  ("slot", -1, "outside"),
                                  ("slot", True, "outside")]:
            with self.subTest(key=key, value=value):
                result = fixture()
                result["trace"][0][key] = value
                self.assert_rejected(result, text)

    def test_out_of_order_trace_rejected(self):
        result = fixture()
        result["trace"][0], result["trace"][1] = result["trace"][1], result["trace"][0]
        self.assert_rejected(result, "chronological order")

    def test_false_cache_miss_rejected(self):
        result = fixture()
        result["trace"][0]["event"] = "cache_miss"
        self.assert_rejected(result, "cache miss reported for cached")

    def test_false_capacity_block_rejected(self):
        result = fixture()
        result["trace"][0]["event"] = "local_capacity_block"
        self.assert_rejected(result, "available storage")

    def test_uncached_capacity_block_is_misclassified(self):
        result = fixture()
        result["workload"]["local_capacity"] = 0
        result["workload"]["tasks"][0]["input_cached"] = False
        result["trace"][0]["event"] = "local_capacity_block"
        self.assert_rejected(result, "must be reported as a cache miss")

    def test_cache_miss_and_capacity_block_have_no_completion(self):
        result = fixture()
        result["workload"]["local_capacity"] = 0
        result["workload"]["tasks"][0]["input_cached"] = False
        result["trace"] = [
            {"slot": 0, "event": "cache_miss", "task_id": "a"},
            {"slot": 1, "event": "local_capacity_block", "task_id": "b"},
        ]
        result["summary"] = {key: 0 for key in result["summary"]}
        result["summary"].update(task_count=3, cache_misses=1, local_capacity_blocks=1)
        self.assertTrue(validate_result(result)["passed"])

    def test_malformed_inputs_return_errors_not_exceptions(self):
        cases = [None, [], {}, True]
        for field, value in [("schema_version", True), ("policy", []), ("workload", None),
                             ("trace", None), ("summary", None)]:
            result = fixture()
            result[field] = value
            cases.append(result)
        for result in cases:
            with self.subTest(result=result):
                self.assertFalse(validate_result(result)["passed"])

    def test_malformed_workload_rejected(self):
        for field, value in [("seed", True), ("id", ""), ("local_capacity", -1),
                             ("local_capacity", True), ("tasks", [None]),
                             ("slots", [{"online": 1}]), ("tasks", [
                                 {"id": "a", "input_cached": True},
                                 {"id": "a", "input_cached": False}])]:
            workload = fixture()["workload"]
            workload[field] = value
            with self.subTest(field=field, value=value):
                self.assertTrue(validate_workload(workload))

    def test_cli_rejects_lexical_and_symlink_holdout_paths_without_reading(self):
        # These are nonexistent synthetic paths in a temporary directory.
        # No real holdout directory or content is read or created.
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            target = root / "evaluation" / "holdout" / "never-created.json"
            alias = root / "alias.json"
            alias.symlink_to(target)
            for path in (target, alias, target.parent / ".." / "public.json"):
                with self.subTest(path=path), self.assertRaises(ValueError):
                    public_input_path(path)


if __name__ == "__main__":
    unittest.main()
