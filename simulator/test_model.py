import copy
import unittest

from simulator.model import simulate
from simulator.workloads import public_workloads


class ModelTests(unittest.TestCase):
    def fixture(self, online, cached=True, capacity=3):
        return {"id": "fixture", "seed": 7,
                "tasks": [{"id": f"t{i}", "input_cached": cached} for i in range(6)],
                "slots": [{"online": flag} for flag in online], "local_capacity": capacity}

    def test_online_parity(self):
        w = self.fixture([True] * 6)
        for policy in ("remote_only", "local_fallback"):
            r = simulate(w, policy)["summary"]
            self.assertEqual((r["authoritative_count"], r["recoverable_count"]), (6, 6))

    def test_offline_durability_is_not_authority(self):
        w = self.fixture([False] * 6)
        baseline = simulate(w, "remote_only")["summary"]
        fallback = simulate(w, "local_fallback")["summary"]
        self.assertEqual(baseline["recoverable_count"], 0)
        self.assertEqual((fallback["recoverable_count"], fallback["authoritative_count"]), (3, 0))
        self.assertEqual(fallback["local_capacity_blocks"], 3)

    def test_missing_inputs_and_zero_storage_remove_benefit(self):
        for w in (self.fixture([False] * 6, cached=False), self.fixture([False] * 6, capacity=0)):
            self.assertEqual(simulate(w, "local_fallback")["summary"]["recoverable_count"], 0)

    def test_reconnect_preserves_and_reconciles_once(self):
        r = simulate(self.fixture([False] * 4 + [True] * 2), "local_fallback")
        self.assertEqual((r["summary"]["authoritative_count"], r["summary"]["local_pending_count"]), (5, 0))
        self.assertEqual(r["summary"]["reconciliations"], 3)
        commits = [e["task_id"] for e in r["trace"] if e["event"] in ("reconcile", "remote_commit")]
        self.assertEqual(len(commits), len(set(commits)))

    def test_input_not_mutated_and_reexecution_equal(self):
        w = self.fixture([False, True, False, True])
        before = copy.deepcopy(w)
        self.assertEqual(simulate(w, "local_fallback"), simulate(w, "local_fallback"))
        self.assertEqual(w, before)

    def test_cached_work_can_follow_uncached_work(self):
        w = self.fixture([False], cached=False)
        w["tasks"][1]["input_cached"] = True
        r = simulate(w, "local_fallback")
        self.assertEqual(r["trace"], [{"slot": 0, "event": "local_complete", "task_id": "t1"}])

    def test_duplicate_and_malformed_tasks_rejected(self):
        w = self.fixture([True])
        w["tasks"][1]["id"] = w["tasks"][0]["id"]
        with self.assertRaises(ValueError):
            simulate(w, "remote_only")
        w = self.fixture([True], capacity=True)
        with self.assertRaises(ValueError):
            simulate(w, "remote_only")

    def test_matrix_identity_and_size(self):
        workloads = public_workloads()
        self.assertEqual(len(workloads), 48)
        self.assertEqual(len({w["id"] for w in workloads}), 48)
        self.assertEqual(workloads, public_workloads())

    def test_cache_coverage_does_not_depend_on_network_rng(self):
        workloads = [w for w in public_workloads()
                     if w["seed"] == 7 and w["scenario"]["cache"] == "partial"]
        self.assertTrue(all(w["tasks"] == workloads[0]["tasks"] for w in workloads))


if __name__ == "__main__":
    unittest.main()
