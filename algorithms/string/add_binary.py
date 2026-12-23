"""
Add Binary

Given two binary strings, return their sum as a binary string.

Reference: https://leetcode.com/problems/add-binary/

Complexity:
    Time:  O(max(m, n)) where m, n are lengths of the two strings
    Space: O(max(m, n))
"""

from __future__ import annotations

from itertools import zip_longest


def add_binary(first: str, second: str) -> str:
    """Add two binary strings and return their binary sum.

    Args:
        first: A string representing a binary number.
        second: A string representing a binary number.

    Returns:
        A string representing the binary sum of the two inputs.

    Examples:
        >>> add_binary("11", "1")
        '100'
    """
    result = []
    carry = 0
    for a, b in zip_longest(reversed(first), reversed(second), fillvalue="0"):
        if a not in "01" or b not in "01":
            raise ValueError("Expected binary digits")
        carry, digit = divmod(int(a) + int(b) + carry, 2)
        result.append(str(digit))
    if carry:
        result.append("1")
    return "".join(reversed(result))
