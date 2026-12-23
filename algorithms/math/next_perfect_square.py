"""
Next Perfect Square

Given a number, find the next perfect square if the input is itself a perfect
square. Otherwise, return -1.

Reference: https://en.wikipedia.org/wiki/Square_number

Complexity:
    Time:  O(1)
    Space: O(1)
"""

from __future__ import annotations

from math import isqrt


def find_next_square(sq: float) -> int:
    """Find the next perfect square after sq.

    Args:
        sq: A non-negative number to check.

    Returns:
        The next perfect square if sq is a perfect square, otherwise -1.

    Examples:
        >>> find_next_square(121)
        144
        >>> find_next_square(10)
        -1
    """
    if sq < 0 or (isinstance(sq, float) and not sq.is_integer()):
        return -1
    root = isqrt(int(sq))
    return (root + 1) ** 2 if root * root == sq else -1


def find_next_square2(sq: float) -> int:
    """Find the next perfect square.

    Args:
        sq: A non-negative number to check.

    Returns:
        The next perfect square if sq is a perfect square, otherwise -1.

    Examples:
        >>> find_next_square2(121)
        144
        >>> find_next_square2(10)
        -1
    """
    return find_next_square(sq)
