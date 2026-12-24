"""
Integer Base Conversion

Convert integers between arbitrary bases (2-36). Supports conversion from
integer to string representation in a given base, and vice versa.

Reference: https://en.wikipedia.org/wiki/Positional_notation

Complexity:
    Time:  O(log_base(num)) for both directions
    Space: O(log_base(num))
"""

from __future__ import annotations

import string

_DIGITS = string.digits + string.ascii_uppercase


def int_to_base(num: int, base: int) -> str:
    """Convert a base-10 integer to a string in the given base.

    Args:
        num: The integer to convert.
        base: The target base (2-36).

    Returns:
        String representation of num in the given base.

    Examples:
        >>> int_to_base(5, 2)
        '101'
        >>> int_to_base(255, 16)
        'FF'
        >>> int_to_base(0, 2)
        '0'
    """
    if not 2 <= base <= len(_DIGITS):
        raise ValueError("Base must be between 2 and 36")
    if num == 0:
        return "0"
    digits = []
    value = abs(num)
    while value:
        value, remainder = divmod(value, base)
        digits.append(_DIGITS[remainder])
    sign = "-" if num < 0 else ""
    return sign + "".join(reversed(digits))


def base_to_int(str_to_convert: str, base: int) -> int:
    """Convert a string in a given base to a base-10 integer.

    Args:
        str_to_convert: The string representation of the number.
        base: The base of the input string (2-36).

    Returns:
        The base-10 integer value.

    Examples:
        >>> base_to_int('101', 2)
        5
        >>> base_to_int('FF', 16)
        255
    """
    if not 2 <= base <= len(_DIGITS):
        raise ValueError("Base must be between 2 and 36")
    sign = -1 if str_to_convert.startswith("-") else 1
    digits = str_to_convert.removeprefix("-")
    if not digits or not digits.isascii():
        raise ValueError("Expected base digits")
    result = 0
    for char in digits.upper():
        value = _DIGITS.find(char, 0, base)
        if value < 0:
            raise ValueError(f"Invalid base {base} digit {char!r}")
        result = result * base + value
    return sign * result
