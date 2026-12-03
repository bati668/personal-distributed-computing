"""Check paired units, reproducibility, preserved losses, and invalid data."""

import copy
import math
from pathlib import Path
import tempfile
import unittest

try:
    from evaluation.statistics.paired import paired_summary, public_input_path
except ModuleNotFoundError:
    from paired import paired_summary, public_input_path


class PairedStatisticsChecks(unittest.TestCase):
    def test_constant_differences_known_exactly(self):
        pairs = [{"workload_id": str(i), "baseline": i, "candidate": i + 3} for i in range(4)]
        result = paired_summary(pairs, seed=17, resamples=200)
        self.assertEqual(result["n_pairs"], 4)
        self.assertEqual(result["mean_difference"], 3)
        self.assertEqual(result["bootstrap"]["interval"], [3, 3])
        self.assertFalse(result["acceptance_threshold_applied"])
        self.assertFalse(result["population_inference_supported"])

    def test_losses_and_zero_preserved(self):
        pairs = [{"workload_id": "negative", "baseline": 8, "candidate": 2},
                 {"workload_id": "zero", "baseline": 3, "candidate": 3},
                 {"workload_id": "positive", "baseline": 1, "candidate": 4}]
        before = copy.deepcopy(pairs)
        result = paired_summary(pairs, resamples=200)
        self.assertEqual(result["mean_difference"], -1)
        self.assertEqual([pair["difference"] for pair in result["pairs"]], [-6, 0, 3])
        self.assertEqual(pairs, before)

    def test_seeded_reproducibility(self):
        pairs = [{"workload_id": str(i), "baseline": i, "candidate": i * i} for i in range(6)]
        self.assertEqual(paired_summary(pairs, seed=77), paired_summary(pairs, seed=77))

    def test_single_pair_degenerate_is_explicit(self):
        result = paired_summary([{"workload_id": "only", "baseline": 4, "candidate": 2}])
        self.assertEqual(result["bootstrap"]["interval"], [-2, -2])
        self.assertTrue(any("degenerate" in caveat for caveat in result["caveats"]))

    def test_finite_extreme_mean_does_not_overflow(self):
        pairs = [{"workload_id": str(i), "baseline": 0, "candidate": 1e308} for i in range(2)]
        result = paired_summary(pairs, resamples=10)
        self.assertTrue(math.isfinite(result["mean_difference"]))
        self.assertEqual(result["mean_difference"], 1e308)

    def test_subnormal_mean_not_lost_by_scaling_first(self):
        pairs = [{"workload_id": str(i), "baseline": 0, "candidate": 5e-324} for i in range(2)]
        result = paired_summary(pairs, resamples=10)
        self.assertEqual(result["mean_difference"], 5e-324)

    def test_empty_and_duplicate_pairs_rejected(self):
        for pairs in [[], [{"workload_id": "same", "baseline": 0, "candidate": 1}] * 2]:
            with self.subTest(pairs=pairs), self.assertRaises(ValueError):
                paired_summary(pairs)

    def test_nonfinite_or_boolean_measurements_rejected(self):
        for value in [float("nan"), float("inf"), -float("inf"), True, "3", 10**1000]:
            with self.subTest(value=str(value)[:30]), self.assertRaises(ValueError):
                paired_summary([{"workload_id": "x", "baseline": 0, "candidate": value}])

    def test_overflowing_difference_rejected(self):
        with self.assertRaises(ValueError):
            paired_summary([{"workload_id": "x", "baseline": -1e308, "candidate": 1e308}])

    def test_malformed_pairs_rejected(self):
        for pairs in [None, {}, [None], [{}], [{"workload_id": [], "baseline": 0, "candidate": 1}]]:
            with self.subTest(pairs=pairs), self.assertRaises(ValueError):
                paired_summary(pairs)

    def test_invalid_options_rejected(self):
        pairs = [{"workload_id": "x", "baseline": 0, "candidate": 1}]
        for options in [{"seed": True}, {"seed": 0.1}, {"resamples": 0}, {"resamples": True},
                        {"confidence": 0}, {"confidence": 1}, {"confidence": float("nan")},
                        {"confidence": True}]:
            with self.subTest(options=options), self.assertRaises(ValueError):
                paired_summary(pairs, **options)

    def test_cli_rejects_lexical_and_symlink_holdout_paths_without_reading(self):
        # Targets are synthetic and nonexistent; no holdout contents are read.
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
