"""Local diagnostic success/failure records and allocation-tracer ownership."""

import tracemalloc
import unittest

try:
    from evaluation.performance.measure import measure_call
except ModuleNotFoundError:
    from measure import measure_call


class LocalMeasurementChecks(unittest.TestCase):
    def test_success_preserves_result_and_reports_allocation(self):
        result = measure_call(lambda n: [0] * n, 4096)
        self.assertEqual(result["status"], "completed")
        self.assertEqual(len(result["value"]), 4096)
        self.assertIsNone(result["error"])
        self.assertGreaterEqual(result["wall_time_seconds"], 0)
        self.assertGreater(result["python_peak_traced_bytes"], 0)
        self.assertFalse(tracemalloc.is_tracing())

    def test_failed_call_is_retained_and_tracer_is_stopped(self):
        def fail():
            raise RuntimeError("expected diagnostic failure")

        result = measure_call(fail)
        self.assertEqual(result["status"], "error")
        self.assertIsNone(result["value"])
        self.assertEqual(result["error"], {"type": "RuntimeError", "message": "expected diagnostic failure"})
        self.assertFalse(tracemalloc.is_tracing())

    def test_existing_tracer_is_neither_reset_nor_stopped(self):
        tracemalloc.start()
        try:
            with self.assertRaises(RuntimeError):
                measure_call(lambda: 0)
            self.assertTrue(tracemalloc.is_tracing())
        finally:
            tracemalloc.stop()

    def test_interrupt_propagates_after_cleanup(self):
        def interrupt():
            raise KeyboardInterrupt()

        with self.assertRaises(KeyboardInterrupt):
            measure_call(interrupt)
        self.assertFalse(tracemalloc.is_tracing())


if __name__ == "__main__":
    unittest.main()
