"""Representative tests for original LeetCode-style Python submissions."""
from pathlib import Path
from typing import List
import unittest

ROOT = Path(__file__).resolve().parents[1]


def solution(relative_path):
    path = ROOT / relative_path
    namespace = {"List": List}
    exec(compile(path.read_text(encoding="utf-8-sig"), str(path), "exec"), namespace)
    return namespace["Solution"]()


class ExampleTests(unittest.TestCase):
    def test_two_sum(self):
        s = solution("Day 1/two_sum.py")
        self.assertEqual(s.twoSum([2, 7, 11, 15], 9), [0, 1])
        self.assertEqual(s.twoSum([3, 3], 6), [0, 1])

    def test_median_odd(self):
        s = solution("Day 10/Median of Two Sorted Arrays.py")
        self.assertEqual(s.findMedianSortedArrays([1, 3], [2]), 2.0)

    def test_median_even(self):
        s = solution("Day 10/Median of Two Sorted Arrays.py")
        self.assertEqual(s.findMedianSortedArrays([1, 2], [3, 4]), 2.5)
        self.assertEqual(s.findMedianSortedArrays([], [5, 6]), 5.5)

    def test_daily_temperatures(self):
        s = solution("Day 21/Daily Temperatures.py")
        self.assertEqual(s.dailyTemperatures([73,74,75,71,69,72,76,73]), [1,1,4,2,1,1,0,0])

    def test_merge_intervals(self):
        s = solution("Day 21/Merge Intervals.py")
        self.assertEqual(s.merge([[1,3],[2,6],[8,10],[15,18]]), [[1,6],[8,10],[15,18]])
        self.assertEqual(s.merge([]), [])


if __name__ == "__main__":
    unittest.main()
