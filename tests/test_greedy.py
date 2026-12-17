import unittest

from algorithms.greedy import (
    max_contiguous_subsequence_sum,
)


class TestMaxContiguousSubsequenceSum(unittest.TestCase):
    def test_max_contiguous_subsequence_sum(self):
        arr1 = [-2, 3, 8, -1, 4]
        arr2 = [-1, 1, 0]
        arr3 = [-1, -3, -4]
        arr4 = [-2, 3, 8, -12, 8, 4]

        self.assertEqual(max_contiguous_subsequence_sum(arr1), 14)
        self.assertEqual(max_contiguous_subsequence_sum(arr2), 1)
        self.assertEqual(max_contiguous_subsequence_sum(arr3), -1)
        self.assertEqual(max_contiguous_subsequence_sum(arr4), 12)


def test_stable_matching_requeues_replaced_proposers():
    from algorithms.greedy import gale_shapley

    men = {"a": ["x", "y"], "b": ["x", "y"]}
    women = {"x": ["b", "a"], "y": ["b", "a"]}
    assert gale_shapley(men, women) == {"a": "y", "b": "x"}
    assert gale_shapley({}, {}) == {}


if __name__ == "__main__":
    unittest.main()
