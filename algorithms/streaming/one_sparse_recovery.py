"""
Non-negative 1-Sparse Recovery

Determines whether a dynamic stream of (value, sign) tuples is 1-sparse,
meaning all values cancel out except for a single unique number. If so,
returns that number; otherwise returns None.

Reference: https://en.wikipedia.org/wiki/Sparse_recovery

Complexity:
    Time:  O(n) arithmetic operations
    Space: O(1) integer accumulators
"""

from __future__ import annotations


def one_sparse(array: list[tuple[int, str]]) -> int | None:
    """Recover the unique element from a 1-sparse stream.

    Args:
        array: Insertions (+) and deletions (-) of nonnegative integers.
            Each value must have a nonnegative final frequency.

    Returns:
        The unique element if the stream is 1-sparse, otherwise None.

    Examples:
        >>> one_sparse([(4, '+'), (2, '+'), (2, '-'), (4, '+'), (3, '+'), (3, '-')])
        4
        >>> one_sparse([(2, '+'), (2, '+'), (2, '+'),
        ...            (2, '+'), (2, '+'), (2, '+'), (1, '+')])
    """
    count = total = squares = 0
    for value, sign in array:
        if value < 0 or sign not in ("+", "-"):
            raise ValueError("Expected a nonnegative value and a + or - sign")
        delta = 1 if sign == "+" else -1
        count += delta
        total += delta * value
        squares += delta * value * value

    # The remaining values are all equal exactly when their variance is zero.
    if count > 0 and count * squares == total * total:
        return total // count
    return None
