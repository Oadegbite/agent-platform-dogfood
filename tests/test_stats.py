"""Behavioural tests for dogfood.stats.

Red on main by design — each failure is a backlog item (see README).
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from dogfood.stats import mean, median, mode, percentile, variance  # noqa: E402


class TestMean(unittest.TestCase):
    def test_mean_of_values(self):
        self.assertAlmostEqual(mean([1, 2, 3, 4]), 2.5)

    def test_mean_of_empty_raises_value_error(self):
        with self.assertRaises(ValueError):
            mean([])


class TestMedian(unittest.TestCase):
    def test_median_odd(self):
        self.assertEqual(median([3, 1, 2]), 2)

    def test_median_even_averages_the_middle_pair(self):
        self.assertAlmostEqual(median([1, 2, 3, 4]), 2.5)


class TestMode(unittest.TestCase):
    def test_mode_returns_most_frequent(self):
        self.assertEqual(mode([1, 2, 2, 3]), 2)

    def test_mode_ties_return_smallest(self):
        self.assertEqual(mode([7, 7, 2, 2]), 2)

    def test_mode_of_empty_raises_value_error(self):
        with self.assertRaises(ValueError):
            mode([])


class TestVariance(unittest.TestCase):
    def test_variance_of_values(self):
        self.assertAlmostEqual(variance([1, 2, 3, 4]), 1.25)

    def test_variance_of_single_value_is_zero(self):
        self.assertEqual(variance([7]), 0.0)

    def test_variance_of_empty_raises_value_error(self):
        with self.assertRaises(ValueError):
            variance([])


class TestPercentile(unittest.TestCase):
    def test_median_uses_linear_interpolation(self):
        self.assertAlmostEqual(percentile([1, 2, 3, 4], 50), 2.5)

    def test_bounds_return_min_and_max(self):
        self.assertEqual(percentile([1, 2, 3, 4], 0), 1)
        self.assertEqual(percentile([1, 2, 3, 4], 100), 4)

    def test_of_empty_raises_value_error(self):
        with self.assertRaises(ValueError):
            percentile([], 50)

    def test_percentile_above_100_raises_value_error(self):
        with self.assertRaises(ValueError):
            percentile([1, 2], 150)

    def test_percentile_below_zero_raises_value_error(self):
        with self.assertRaises(ValueError):
            percentile([1, 2], -1)


if __name__ == "__main__":
    unittest.main()
