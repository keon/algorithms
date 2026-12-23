"""
Matrix Multiplication

Multiply two compatible matrices and return their product. The number of
columns in the multiplicand must equal the number of rows in the multiplier.

Reference: https://en.wikipedia.org/wiki/Matrix_multiplication

Complexity:
    Time:  O(m * n * p)  for (m x n) * (n x p)
    Space: O((m + n) * p)
"""

from __future__ import annotations


def multiply(
    multiplicand: list[list[int]], multiplier: list[list[int]]
) -> list[list[int]]:
    """Multiply two matrices.

    Args:
        multiplicand: Matrix of size m x n.
        multiplier: Matrix of size n x p.

    Returns:
        Product matrix of size m x p.

    Raises:
        ValueError: If the matrices are not compatible for multiplication.

    Examples:
        >>> multiply([[1, 2, 3], [2, 1, 1]], [[1], [2], [3]])
        [[14], [7]]
    """
    if not multiplicand:
        return []
    if any(len(row) != len(multiplier) for row in multiplicand):
        raise ValueError(
            "The first matrix's width must equal the second matrix's height"
        )
    columns = list(zip(*multiplier, strict=True))
    return [
        [sum(a * b for a, b in zip(row, column, strict=True)) for column in columns]
        for row in multiplicand
    ]
