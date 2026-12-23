"""
Multiply Strings

Given two non-negative integers represented as strings, return their product
as a string without using built-in BigInteger or direct integer conversion.

Reference: https://leetcode.com/problems/multiply-strings/

Complexity:
    Time:  O(m * n) where m, n are the lengths of the two numbers
    Space: O(m + n)
"""

from __future__ import annotations


def multiply(num1: str, num2: str) -> str:
    """Multiply two numbers represented as strings.

    Args:
        num1: The first number as a string.
        num2: The second number as a string.

    Returns:
        The product of the two numbers as a string.

    Examples:
        >>> multiply("23", "23")
        '529'
        >>> multiply("000", "0042")
        '0'
        >>> multiply("9" * 5000, "9") == "8" + "9" * 4999 + "1"
        True
    """
    # Accumulate each row directly in the result, one decimal digit per slot.
    digits = [0] * (len(num1) + len(num2))
    zero = ord("0")
    for i in range(len(num1) - 1, -1, -1):
        carry = 0
        left = ord(num1[i]) - zero
        for j in range(len(num2) - 1, -1, -1):
            slot = i + j + 1
            total = digits[slot] + left * (ord(num2[j]) - zero) + carry
            carry, digits[slot] = divmod(total, 10)
        digits[i] = carry
    return "".join(map(str, digits)).lstrip("0") or "0"
