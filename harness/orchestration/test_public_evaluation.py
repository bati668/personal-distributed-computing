import copy
import unittest
from unittest.mock import patch

from harness.orchestration.evaluate_public_candidate import evaluate_candidate
from simulator.model import simulate
from simulator.workloads import public_workloads


class PublicEvaluationTests(unittest.TestCase):
    """Mocked orchestration decisions only; these do not establish kernel isolation."""

    def setUp(self):
        self.workload = public_workloads()[0]

    def test_unavailable_sandbox_never_falls_back(self):
        with patch("harness.orchestration.evaluate_public_candidate.run_candidate",
                   return_value={"status": "sandbox_unavailable"}) as sandbox:
            result = evaluate_candidate("unused", self.workload)
        sandbox.assert_called_once()
        self.assertEqual(result["status"], "execution_failed")
        self.assertNotIn("correctness", result)

    def test_workload_substitution_rejected_before_scoring(self):
        candidate = simulate(self.workload, "local_fallback")
        candidate["workload"]["tasks"].pop()
        with patch("harness.orchestration.evaluate_public_candidate.run_candidate",
                   return_value={"status": "ok", "output": candidate}):
            result = evaluate_candidate("unused", self.workload)
        self.assertEqual(result["status"], "invalid_candidate_result")

    def test_summary_is_not_trusted(self):
        candidate = simulate(self.workload, "local_fallback")
        candidate["summary"]["recoverable_count"] += 1
        with patch("harness.orchestration.evaluate_public_candidate.run_candidate",
                   return_value={"status": "ok", "output": candidate}):
            result = evaluate_candidate("unused", self.workload)
        self.assertFalse(result["correctness"]["passed"])

    def test_valid_trace_does_not_promote_scientific_claim(self):
        candidate = simulate(self.workload, "local_fallback")
        with patch("harness.orchestration.evaluate_public_candidate.run_candidate",
                   return_value={"status": "ok", "output": candidate}):
            result = evaluate_candidate("unused", copy.deepcopy(self.workload))
        self.assertEqual(result["status"], "trace_valid")
        self.assertFalse(result["scientific_validation"])
        self.assertFalse(result["independent_reproduction"])


if __name__ == "__main__":
    unittest.main()
