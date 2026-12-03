"""Arithmetic contracts for the illustrative planner; no hardware benchmarks.

Run: python -m unittest discover -s src/LLM_pretraining_architectures_research -p 'test_planning.py'
"""
import math
import unittest
from planning import estimate


class PlanningArithmeticTests(unittest.TestCase):
    def test_reviewed_dense_example_and_memory_layouts(self):
        x = estimate(3, 600, 32, 200, .8)
        self.assertAlmostEqual(x['model_flops_6ND'], 1.08e22)
        self.assertAlmostEqual(x['useful_training_gpu_hours'], 15000)
        self.assertAlmostEqual(x['allocated_gpu_hours'], 18750)
        self.assertAlmostEqual(x['calendar_days'], 24.4140625)
        self.assertEqual(x['adam_training_states_gb_16_bytes'], 48)
        self.assertEqual(x['adam_training_states_gb_18_bytes'], 54)
        self.assertEqual(x['adam_training_states_gb_20_bytes_separate_fp32_accumulation'], 60)
        self.assertEqual(x['native_fp32_model_and_moments_checkpoint_gb_12_bytes_no_gradients'], 36)
        self.assertEqual(x['full_checkpoint_gb_14_bytes_approx_no_gradients'], 42)

    def test_more_gpus_change_time_not_aggregate_cost_under_linear_assumption(self):
        a, b = [estimate(3, 600, g, 200, .8) for g in (8, 32)]
        self.assertAlmostEqual(a['calendar_days'], 4*b['calendar_days'])
        self.assertEqual(a['allocated_gpu_hours'], b['allocated_gpu_hours'])
        self.assertAlmostEqual(estimate(3, 600, 32, 100, .8)['calendar_days'], 2*b['calendar_days'])
        self.assertAlmostEqual(estimate(3, 600, 32, 200, .4)['calendar_days'], 2*b['calendar_days'])

    def test_moe_compute_uses_active_but_all_memory_uses_total(self):
        a = estimate(1040, 15500, 8192, 200, .8, 32)
        b = estimate(1040, 15500, 8192, 200, .8, 64)
        self.assertAlmostEqual(b['model_flops_6ND'], 2*a['model_flops_6ND'])
        self.assertEqual(a['bf16_weights_gb'], 2080)
        self.assertEqual(a['adam_training_states_gb_20_bytes_separate_fp32_accumulation'], 20800)
        self.assertEqual(a['adam_training_states_gb_20_bytes_separate_fp32_accumulation'], b['adam_training_states_gb_20_bytes_separate_fp32_accumulation'])

    def test_dense_large_example(self):
        x = estimate(1000, 15000, 65536, 200, .8)
        self.assertAlmostEqual(x['allocated_gpu_hours'], 156250000)
        self.assertEqual(x['full_checkpoint_gb_14_bytes_approx_no_gradients'], 14000)
        self.assertEqual(x['native_fp32_model_and_moments_checkpoint_gb_12_bytes_no_gradients'], 12000)

    def test_reject_invalid_resource_counts_and_assumptions(self):
        for g in (0, -1, 2.5, True, math.inf, math.nan):
            with self.subTest(g=g), self.assertRaises(ValueError):
                estimate(3, 600, g, 200, .8)
        for a in (0, -1, 1.1, math.inf, math.nan):
            with self.subTest(a=a), self.assertRaises(ValueError):
                estimate(3, 600, 32, 200, a)
        for active in (0, -1, 4, math.inf, math.nan):
            with self.subTest(active=active), self.assertRaises(ValueError):
                estimate(3, 600, 32, 200, .8, active)


if __name__ == '__main__':
    unittest.main()
