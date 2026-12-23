"""
Integer Partition

Count the number of ways a positive integer can be represented as a sum
of positive integers (order does not matter).

Reference: https://en.wikipedia.org/wiki/Partition_(number_theory)

Complexity:
    Time:  O(n^2)
    Space: O(n)
"""

from __future__ import annotations


def int_divide(decompose: int) -> int:
    """Count the number of partitions of a positive integer.

    Args:
        decompose: The positive integer to partition.

    Returns:
        Number of distinct partitions.

    Examples:
        >>> int_divide(4)
        5
        >>> int_divide(7)
        15
    """
    if decompose < 0:
        return 0
    # Add each possible part in ascending order to avoid counting permutations.
    ways = [1] + [0] * decompose
    for part in range(1, decompose + 1):
        for total in range(part, decompose + 1):
            ways[total] += ways[total - part]
    return ways[decompose]
