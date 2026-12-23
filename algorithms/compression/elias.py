"""
Elias Gamma and Delta Coding

Universal codes for encoding positive integers. Elias gamma code uses a unary
prefix followed by a binary suffix. Elias delta code nests gamma coding for
the length prefix. Both were developed by Peter Elias.

Reference: https://en.wikipedia.org/wiki/Elias_gamma_coding

Complexity:
    Time:  O(log n) per encoded integer
    Space: O(log n)
"""

from __future__ import annotations

from collections.abc import Callable


def _unary(x: int) -> str:
    """Return the unary representation of x.

    Args:
        x: A positive integer.

    Returns:
        A unary-coded string (x-1 zeros followed by a one).
    """
    return (x - 1) * "0" + "1"


def _elias_generic(
    length_encoding: Callable[[int], str],
    x: int,
) -> str:
    """Generic Elias encoding using a pluggable length-encoding function.

    Args:
        length_encoding: A function to encode the length prefix.
        x: A positive integer to encode.

    Returns:
        The Elias-coded bit string.
    """
    if x <= 0:
        raise ValueError("Elias coding is defined only for positive integers")

    bits = f"{x:b}"
    return length_encoding(len(bits)) + bits[1:]


def elias_gamma(x: int) -> str:
    """Encode a positive integer using Elias gamma coding.

    Args:
        x: A positive integer.

    Returns:
        The Elias gamma coded bit string.

    Examples:
        >>> elias_gamma(1)
        '1'
        >>> elias_gamma(5)
        '00101'
    """
    return _elias_generic(_unary, x)


def elias_delta(x: int) -> str:
    """Encode a positive integer using Elias delta coding.

    Args:
        x: A positive integer.

    Returns:
        The Elias delta coded bit string.

    Examples:
        >>> elias_delta(1)
        '1'
        >>> elias_delta(5)
        '01101'
    """
    return _elias_generic(elias_gamma, x)
