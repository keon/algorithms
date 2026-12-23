"""
Unique Subsets

Given a collection of integers that might contain duplicates, return all
possible unique subsets (the power set without duplicates).

Reference: https://leetcode.com/problems/subsets-ii/

Complexity:
    Time:  O(n * 2^n) where n is the number of elements
    Space: O(n * 2^n) to store all subsets
"""

from __future__ import annotations


def subsets_unique(nums: list[int]) -> list[tuple[int, ...]]:
    """Return all unique subsets of a list that may have duplicates.

    Args:
        nums: A list of integers, possibly with duplicates.

    Returns:
        A list of unique tuples representing each subset.

    Examples:
        >>> sorted(subsets_unique([1, 2, 2]))
        [(), (1,), (1, 2), (1, 2, 2), (2,), (2, 2)]
    """
    result: list[tuple[int, ...]] = [()]
    ordered = sorted(nums)
    previous_size = 0
    for i, value in enumerate(ordered):
        # A repeated value extends only the subsets added on the previous step.
        start = previous_size if i and value == ordered[i - 1] else 0
        previous_size = len(result)
        result.extend(result[j] + (value,) for j in range(start, previous_size))
    return result
