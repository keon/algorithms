"""
Pythagorean Theorem

Given the lengths of two sides of a right-angled triangle, compute the
length of the third side using the Pythagorean theorem.

Reference: https://en.wikipedia.org/wiki/Pythagorean_theorem

Complexity:
    Time:  O(1)
    Space: O(1)
"""

from __future__ import annotations

from math import hypot, sqrt


def pythagoras(
    opposite: float | str, adjacent: float | str, hypotenuse: float | str
) -> str:
    """Compute the unknown side of a right triangle.

    Pass "?" as the unknown side to calculate it from the other two.

    Args:
        opposite: Length of the opposite side, or "?" if unknown.
        adjacent: Length of the adjacent side, or "?" if unknown.
        hypotenuse: Length of the hypotenuse, or "?" if unknown.

    Returns:
        A string describing the computed side and its value.

    Raises:
        ValueError: If the arguments are invalid.

    Examples:
        >>> pythagoras(3, 4, "?")
        'Hypotenuse = 5.0'
    """
    if any(
        side < 0
        for side in (opposite, adjacent, hypotenuse)
        if not isinstance(side, str)
    ):
        raise ValueError("Side lengths must be nonnegative")
    if (
        opposite == "?"
        and not isinstance(adjacent, str)
        and not isinstance(hypotenuse, str)
    ):
        return "Opposite = " + str(sqrt(hypotenuse**2 - adjacent**2))
    if (
        adjacent == "?"
        and not isinstance(opposite, str)
        and not isinstance(hypotenuse, str)
    ):
        return "Adjacent = " + str(sqrt(hypotenuse**2 - opposite**2))
    if (
        hypotenuse == "?"
        and not isinstance(opposite, str)
        and not isinstance(adjacent, str)
    ):
        return "Hypotenuse = " + str(hypot(opposite, adjacent))
    if "?" in (opposite, adjacent, hypotenuse):
        raise ValueError("invalid argument(s) were given.")
    return "You already know the answer!"
