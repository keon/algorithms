"""
Sum of Sub-Squares

Given a square matrix of size n x n and an integer k, compute the sum
of all k x k sub-squares and return the results as a matrix.

Reference: https://www.geeksforgeeks.org/given-n-x-n-square-matrix-find-sum-sub-squares-size-k-x-k/

Complexity:
    Time:  O(n^2)
    Space: O(n) auxiliary, plus O((n - k + 1)^2) for the result
"""

from __future__ import annotations


def sum_sub_squares(matrix: list[list[int]], k: int) -> list[list[int]] | None:
    """Compute sums of all k x k sub-squares in the matrix.

    Args:
        matrix: Square matrix of size n x n.
        k: Side length of the sub-squares.

    Returns:
        Matrix of sub-square sums, or None if k > n.

    Examples:
        >>> sum_sub_squares([[1, 1, 1], [2, 2, 2], [3, 3, 3]], 2)
        [[6, 6], [10, 10]]
    """
    size = len(matrix)
    if k > size:
        return None
    result_size = size - k + 1
    result = [[0] * result_size for _ in range(result_size)]
    if k <= 0:
        return result

    # Keep the sum of the last k rows in each column.
    columns = [0] * size
    for i, row in enumerate(matrix):
        for j in range(size):
            columns[j] += row[j]
            if i >= k:
                columns[j] -= matrix[i - k][j]
        if i < k - 1:
            continue

        # Slide a width-k window across the column sums.
        sums = result[i - k + 1]
        sums[0] = sum(columns[:k])
        for j in range(1, result_size):
            sums[j] = sums[j - 1] - columns[j - 1] + columns[j + k - 1]
    return result
