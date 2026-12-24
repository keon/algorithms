"""
Is Sorted

Check whether a stack is sorted in ascending order from bottom to top
without removing any values.

Reference: https://en.wikipedia.org/wiki/Stack_(abstract_data_type)

Complexity:
    Time:  O(n)
    Space: O(1)
"""

from __future__ import annotations

from itertools import pairwise

from algorithms.data_structures.stack import StackInput, top_first


def is_sorted(stack: StackInput[int]) -> bool:
    """Check if a stack is sorted in ascending order (bottom to top).

    Args:
        stack: A top-first stack or a bottom-first sequence.

    Returns:
        True if sorted in ascending order, False otherwise.

    Examples:
        >>> is_sorted([1, 2, 3, 4, 5, 6])
        True
        >>> is_sorted([6, 3, 5, 1, 2, 4])
        False
        >>> stack = [1, 2, 3]
        >>> is_sorted(stack)
        True
        >>> stack  # original stack is preserved
        [1, 2, 3]
    """
    return all(upper >= lower for upper, lower in pairwise(top_first(stack)))
