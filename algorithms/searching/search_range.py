"""
Search Range

Given a sorted array of integers and a target value, find the starting and
ending positions of the target.  Returns [-1, -1] if the target is not found.

Reference: https://en.wikipedia.org/wiki/Binary_search_algorithm

Complexity:
    Time:  O(log n)
    Space: O(1)
"""

from __future__ import annotations

from .first_occurrence import first_occurrence
from .last_occurrence import last_occurrence


def search_range(nums: list[int], target: int) -> list[int]:
    """Find the first and last positions of *target* in *nums*.

    Args:
        nums: Sorted list of integers in ascending order.
        target: Value to search for.

    Returns:
        A two-element list ``[first, last]`` of indices, or ``[-1, -1]``
        if *target* is not present.

    Examples:
        >>> search_range([5, 7, 7, 8, 8, 8, 10], 8)
        [3, 5]
        >>> search_range([5, 7, 7, 8, 8, 8, 10], 11)
        [-1, -1]
    """
    return [first_occurrence(nums, target), last_occurrence(nums, target)]
