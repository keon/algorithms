"""
Longest Increasing Subsequence

Find the length of the longest strictly increasing subsequence in an array.

Reference: https://en.wikipedia.org/wiki/Longest_increasing_subsequence

Complexity:
    longest_increasing_subsequence:
        Time:  O(n^2)
        Space: O(n)
    longest_increasing_subsequence_optimized:
        Time:  O(n * log(n))
        Space: O(n)
    longest_increasing_subsequence_optimized2:
        Time:  O(n * log(n))
        Space: O(n)
"""

from __future__ import annotations

from algorithms.data_structures import SegmentTree


def longest_increasing_subsequence(sequence: list[int]) -> int:
    """Find length of the longest increasing subsequence using O(n^2) DP.

    Args:
        sequence: List of integers.

    Returns:
        Length of the longest strictly increasing subsequence.

    Examples:
        >>> longest_increasing_subsequence([10, 9, 2, 5, 3, 7, 101, 18])
        4
    """
    length = len(sequence)
    counts = [1 for _ in range(length)]
    for i in range(1, length):
        for j in range(0, i):
            if sequence[i] > sequence[j]:
                counts[i] = max(counts[i], counts[j] + 1)
    return max(counts, default=0)


def longest_increasing_subsequence_optimized(sequence: list[int]) -> int:
    """Find length of LIS using a segment tree for O(n*log(n)) time.

    Args:
        sequence: List of integers.

    Returns:
        Length of the longest strictly increasing subsequence.

    Examples:
        >>> longest_increasing_subsequence_optimized([10, 9, 2, 5, 3, 7, 101, 18])
        4
    """
    # Rank the values so negative and sparse inputs use linear space.
    ranks = {value: i for i, value in enumerate(sorted(set(sequence)))}
    tree = SegmentTree([0] * len(ranks), max)
    for value in sequence:
        rank = ranks[value]
        best = tree.query(0, rank - 1) or 0
        tree.update(rank, best + 1)
    return tree.query(0, len(ranks) - 1) or 0


def longest_increasing_subsequence_optimized2(sequence: list[int]) -> int:
    """Find length of LIS by processing positions in increasing value order.

    Args:
        sequence: List of integers.

    Returns:
        Length of the longest strictly increasing subsequence.

    Examples:
        >>> longest_increasing_subsequence_optimized2([10, 9, 2, 5, 3, 7, 101, 18])
        4
    """
    tree = SegmentTree([0] * len(sequence), max)
    # Process equal values right to left so they cannot extend each other.
    positions = sorted(range(len(sequence)), key=lambda i: (sequence[i], -i))
    for i in positions:
        best = tree.query(0, i - 1) or 0
        tree.update(i, best + 1)
    return tree.query(0, len(sequence) - 1) or 0
