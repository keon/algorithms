"""
K-Factor of a String

The K factor of a string is the number of times 'abba' appears as a
substring. Given a length and a k_factor, count the number of strings of
that length whose K factor equals k_factor.

Reference: https://en.wikipedia.org/wiki/Dynamic_programming

Complexity:
    Time:  O(length * (k_factor + 1))
    Space: O(k_factor + 1)
"""

from __future__ import annotations


def find_k_factor(length: int, k_factor: int) -> int:
    """Count strings of given length with exactly k_factor 'abba' substrings.

    Args:
        length: Length of the strings to consider.
        k_factor: Required number of 'abba' substrings.

    Returns:
        Number of strings satisfying the K-factor constraint.

    Examples:
        >>> find_k_factor(4, 1)
        1
        >>> find_k_factor(7, 1)
        70302
    """
    if length < 0 or k_factor < 0 or (k_factor and length < 3 * k_factor + 1):
        return 0

    # For each match count, group strings by the longest suffix that is
    # a prefix of "abba". The four suffixes are "", "a", "ab" and "abb".
    counts = [(1, 0, 0, 0)] + [(0, 0, 0, 0)] * k_factor
    for _ in range(length):
        next_counts = []
        for matches, (other, a, ab, abb) in enumerate(counts):
            # Completing a match also starts a new "a", as in "abbabba".
            completed = counts[matches - 1][3] if matches else 0
            reset = 25 * (other + abb) + 24 * (a + ab)
            next_counts.append((reset, other + a + ab + completed, a, ab))
        counts = next_counts
    return sum(counts[k_factor])
