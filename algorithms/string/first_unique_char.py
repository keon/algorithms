"""
First Unique Character in a String

Given a string, find the first non-repeating character and return its index.
If no unique character exists, return -1.

Reference: https://leetcode.com/problems/first-unique-character-in-a-string/

Complexity:
    Time:  O(n)
    Space: O(n) for character counts
"""

from __future__ import annotations

from collections import Counter


def first_unique_char(text: str) -> int:
    """Find the index of the first non-repeating character in a string.

    Args:
        text: The input string to search.

    Returns:
        The index of the first unique character, or -1 if none exists.

    Examples:
        >>> first_unique_char("leetcode")
        0
    """
    counts = Counter(text)
    for index, char in enumerate(text):
        if counts[char] == 1:
            return index
    return -1
