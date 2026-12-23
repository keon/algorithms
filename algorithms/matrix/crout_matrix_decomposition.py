"""
Crout Matrix Decomposition

Decompose a matrix A into lower-triangular matrix L and upper-triangular
matrix U such that L * U = A. L has non-zero elements only on and below
the diagonal; U has non-zero elements only on and above the diagonal
with ones on the diagonal.

Reference: https://en.wikipedia.org/wiki/Crout_matrix_decomposition

Complexity:
    Time:  O(n^3)
    Space: O(n^2)
"""

from __future__ import annotations


def crout_matrix_decomposition(
    matrix: list[list[float]],
) -> tuple[list[list[float]], list[list[float]]]:
    """Perform Crout decomposition of a square matrix.

    Args:
        matrix: Square matrix of size n x n.

    Returns:
        Tuple (L, U) of lower and upper triangular matrices.

    Raises:
        ValueError: If the input is not square or requires row pivoting.

    Examples:
        >>> crout_matrix_decomposition([[9, 9], [7, 7]])
        ([[9.0, 0.0], [7.0, 0.0]], [[1.0, 1.0], [0.0, 1.0]])
    """
    size = len(matrix)
    if any(len(row) != size for row in matrix):
        raise ValueError("Expected a square matrix")
    lower = [[0.0] * size for _ in range(size)]
    upper = [[0.0] * size for _ in range(size)]
    for j in range(size):
        upper[j][j] = 1.0
        for i in range(j, size):
            lower[i][j] = float(matrix[i][j]) - sum(
                lower[i][k] * upper[k][j] for k in range(j)
            )
        for i in range(j + 1, size):
            residual = matrix[j][i] - sum(lower[j][k] * upper[k][i] for k in range(j))
            if lower[j][j] == 0:
                if residual != 0:
                    raise ValueError("Zero pivot requires row exchange")
            else:
                upper[j][i] = residual / lower[j][j]
    return lower, upper
