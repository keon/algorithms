"""
Array Sum Combinations

Given three arrays and a target sum, find all three-element combinations
(one element from each array) that add up to the target.

Reference: https://en.wikipedia.org/wiki/Subset_sum_problem

Complexity:
    Time:  O(n^3) brute-force product of three arrays
    Space: O(n + k) for the input pools and k matching triples
"""

from __future__ import annotations

from itertools import product


def array_sum_combinations(
    array_a: list[int],
    array_b: list[int],
    array_c: list[int],
    target: int,
) -> list[list[int]]:
    """Find all combinations of one element per array that sum to target.

    Duplicate values from different positions produce separate matches.

    Args:
        array_a: First array of integers.
        array_b: Second array of integers.
        array_c: Third array of integers.
        target: The desired sum.

    Returns:
        A list of three-element lists that sum to target.

    Examples:
        >>> array_sum_combinations([1], [2], [3], 6)
        [[1, 2, 3]]
    """
    return [
        list(triple)
        for triple in product(array_a, array_b, array_c)
        if sum(triple) == target
    ]


def unique_array_sum_combinations(
    array_a: list[int],
    array_b: list[int],
    array_c: list[int],
    target: int,
) -> list[tuple[int, ...]]:
    """Find unique combinations of one element per array that sum to target.

    Uses itertools.product and filters by target sum, returning only unique
    tuples.

    Args:
        array_a: First array of integers.
        array_b: Second array of integers.
        array_c: Third array of integers.
        target: The desired sum.

    Returns:
        A list of unique tuples that sum to target.

    Examples:
        >>> sorted(unique_array_sum_combinations([1, 2], [2, 3], [3, 4], 6))
        [(1, 2, 3)]
    """

    return list(
        dict.fromkeys(
            triple
            for triple in product(array_a, array_b, array_c)
            if sum(triple) == target
        )
    )
