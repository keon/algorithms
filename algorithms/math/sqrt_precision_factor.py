"""
Square Root by Newton's Method

Compute the square root of a positive number using Newton's method
(Babylonian method) with a configurable precision factor.

Reference: https://en.wikipedia.org/wiki/Newton%27s_method#Square_root

Complexity:
    Time:  O(log(1/epsilon)) iterations for convergence
    Space: O(1)
"""

from __future__ import annotations

from math import isfinite


def square_root(n: float, epsilon: float = 0.001) -> float:
    """Compute the square root of n with maximum absolute error epsilon.

    Args:
        n: A positive number.
        epsilon: Maximum allowed absolute error.

    Returns:
        An approximation of sqrt(n).

    Examples:
        >>> abs(square_root(5, 0.001) - 2.236) < 0.002
        True
    """
    if not isfinite(n) or not isfinite(epsilon) or n < 0 or epsilon <= 0:
        raise ValueError("Expected a non-negative number and positive precision")
    if n == 0:
        return 0.0
    guess = max(1.0, n / 2)
    while True:
        updated = (guess + n / guess) / 2
        if abs(updated - guess) <= epsilon:
            return updated
        guess = updated
