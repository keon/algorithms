"""
Has Alternating Bits

Check whether a positive integer has alternating bits, meaning no two
adjacent bits share the same value.

Reference: https://en.wikipedia.org/wiki/Bit_manipulation

Complexity:
    has_alternative_bit:      O(number of bits)
    has_alternative_bit_fast: O(1)
"""

from __future__ import annotations


def has_alternative_bit(number: int) -> bool:
    """Check for alternating bits by scanning each pair of adjacent bits.

    Args:
        number: A positive integer to check.

    Returns:
        True if every pair of adjacent bits differs, False otherwise.

    Examples:
        >>> has_alternative_bit(5)
        True
        >>> has_alternative_bit(7)
        False
    """
    if number < 0:
        return False
    while number > 1:
        if (number & 1) == ((number >> 1) & 1):
            return False
        number >>= 1
    return True


def has_alternative_bit_fast(number: int) -> bool:
    """Check for alternating bits using O(1) bitmask arithmetic.

    Args:
        number: A positive integer to check.

    Returns:
        True if every pair of adjacent bits differs, False otherwise.

    Examples:
        >>> has_alternative_bit_fast(5)
        True
        >>> has_alternative_bit_fast(7)
        False
    """
    # Adjacent bits differ exactly when their XOR is all ones.
    differences = number ^ (number >> 1)
    return number >= 0 and differences & (differences + 1) == 0
