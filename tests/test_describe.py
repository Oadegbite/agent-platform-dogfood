"""Behavioural tests for dogfood.describe."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from dogfood.describe import summarize  # noqa: E402


class TestSummarize(unittest.TestCase):
    def test_summarize_normal_list(self):
        summary = summarize([1, 2, 3, 4])
        self.assertEqual(summary["count"], 4)
        self.assertAlmostEqual(summary["mean"], 2.5)
        self.assertAlmostEqual(summary["median"], 2.5)
        self.assertEqual(summary["minimum"], 1)
        self.assertEqual(summary["maximum"], 4)
        self.assertAlmostEqual(summary["p90"], 3.7)

    def test_summarize_of_empty_raises_value_error(self):
        with self.assertRaises(ValueError):
            summarize([])


if __name__ == "__main__":
    unittest.main()
