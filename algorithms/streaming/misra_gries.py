"""
Misra-Gries Frequency Estimation

Given a list of items and a value k, returns every item that appears at least
n/k times, where n is the length of the list. Defaults to k=2 (majority
problem).

Reference: https://en.wikipedia.org/wiki/Misra%E2%80%93Gries_summary

Complexity:
    Time:  O(n) amortized with expected constant-time dictionary operations
    Space: O(k)
"""

from __future__ import annotations


def misras_gries(array: list[int], k: int = 2) -> dict[str, int] | None:
    """Find all elements appearing at least n/k times.

    Args:
        array: A list of integers.
        k: The frequency threshold divisor (default 2).

    Returns:
        A dict mapping element (as string) to its frequency, or None
        if no element meets the threshold.

    Examples:
        >>> misras_gries([1, 4, 4, 4, 5, 4, 4])
        {'4': 5}
        >>> misras_gries([0, 0, 0, 1, 1, 1, 1])
        {'1': 4}
        >>> misras_gries([0, 0, 0, 0, 1, 1, 1, 2, 2], 3)
        {'0': 4, '1': 3}
    """
    if k <= 0:
        raise ValueError("k must be positive")
    candidates: dict[int, int] = {}
    for item in array:
        if item in candidates or len(candidates) < k:
            candidates[item] = candidates.get(item, 0) + 1
        else:
            for key in list(candidates):
                candidates[key] -= 1
                if candidates[key] == 0:
                    del candidates[key]

    # Verify candidates in one pass. Keep string keys for existing callers.
    counts = dict.fromkeys(candidates, 0)
    for item in array:
        if item in counts:
            counts[item] += 1
    return {str(key): n for key, n in counts.items() if n * k >= len(array)} or None
