"""Semantic and negative-control tests for the finite custody model."""

from math import comb
import unittest

from formal.check_custody import State, check, successors, violations


class CustodyModelTests(unittest.TestCase):
    def test_durable_bounds_complete_and_cover_real_work(self):
        for tasks, capacity in ((1, 0), (1, 1), (2, 1), (3, 2), (3, 3), (4, 2)):
            with self.subTest(tasks=tasks, capacity=capacity):
                result = check(tasks, capacity)
                self.assertTrue(result["exploration_complete"])
                self.assertIsNone(result["counterexample"])
                self.assertEqual(result["states_expanded"], result["states_discovered"])
                # Independently count all legal durable states: choose up to
                # capacity local task IDs, two acceptance states per task,
                # and two WAN states.  Every such state is reachable.
                expected_states = (2 ** (tasks + 1)) * sum(comb(tasks, k) for k in range(capacity + 1))
                self.assertEqual(result["states_discovered"], expected_states)
                self.assertGreater(result["action_coverage"]["CompleteRemote"], 0)
                if capacity:
                    self.assertTrue(all(result["reachability_witnesses"].values()))

    def test_acknowledgment_without_durable_copy_is_detected(self):
        result = check(2, 1, "volatile_ack")
        self.assertEqual(result["result"], "counterexample_found")
        trace = result["counterexample"]["trace"]
        self.assertEqual(result["counterexample"]["violated_invariants"], ["AcknowledgedRecoverable"])
        self.assertEqual([step["action"] for step in trace], ["Init", "CompleteLocal(0)"])
        self.assertFalse(trace[-1]["state"]["online"])

    def test_duplicate_acceptance_negative_control_is_detected(self):
        result = check(2, 1, "no_dedup")
        self.assertEqual(result["result"], "counterexample_found")
        self.assertIn("SingleAuthoritativeCommit", result["counterexample"]["violated_invariants"])
        self.assertEqual(max(result["counterexample"]["trace"][-1]["state"]["authoritative_commit_counts"]), 2)

    def test_lost_confirmation_retries_keep_local_copy_and_one_commit(self):
        current = State(True, 1, 1, (0,))
        once = dict(successors(current, 1, "durable"))["Submit(0)"]
        twice = dict(successors(once, 1, "durable"))["Submit(0)"]
        self.assertEqual(once, twice)
        self.assertEqual(twice.local, 1)
        self.assertEqual(twice.commits, (1,))
        self.assertEqual(violations(twice, 1, 1), [])

    def test_no_dedup_mutant_counts_a_repeated_submission_twice(self):
        current = State(True, 1, 1, (0,))
        once = dict(successors(current, 1, "no_dedup"))["Submit(0)"]
        twice = dict(successors(once, 1, "no_dedup"))["Submit(0)"]
        self.assertEqual(twice.commits, (2,))
        self.assertIn("SingleAuthoritativeCommit", violations(twice, 1, 1))

    def test_capacity_is_reclaimed_only_after_acceptance(self):
        full = State(True, 1, 1, (0, 0))
        actions = dict(successors(full, 1, "durable"))
        self.assertNotIn("CompleteLocal(1)", actions)
        self.assertNotIn("Confirm(0)", actions)
        accepted = actions["Submit(0)"]
        confirmed = dict(successors(accepted, 1, "durable"))["Confirm(0)"]
        self.assertIn("CompleteLocal(1)", dict(successors(confirmed, 1, "durable")))
        self.assertEqual(violations(confirmed, 2, 1), [])

    def test_state_limit_never_reports_pass(self):
        result = check(3, 2, max_states=1)
        self.assertEqual(result["result"], "inconclusive_state_limit")
        self.assertFalse(result["exploration_complete"])
        self.assertIsNone(result["counterexample"])

    def test_invalid_bounds_rejected(self):
        for kwargs in ({"tasks": 0}, {"tasks": 9}, {"tasks": True}, {"capacity": -1}, {"capacity": 4}, {"variant": "unknown"}, {"max_states": 0}):
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                check(**kwargs)


if __name__ == "__main__":
    unittest.main()
