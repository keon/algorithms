"""
Sort Matrix Diagonally

Given an m x n matrix of integers, sort each diagonal from top-left to
bottom-right in ascending order and return the sorted matrix. Uses a
min-heap for each diagonal.

Reference: https://leetcode.com/problems/sort-the-matrix-diagonally/

Complexity:
    Time:  O((m + n) * k * log k)  where k = min(m, n)
    Space: O(min(m, n))
"""

from __future__ import annotations

from algorithms.data_structures.heap import HeapFactory, heap_pop, new_heap


def sort_diagonally(
    mat: list[list[int]], *, heap_factory: HeapFactory[int] = list
) -> list[list[int]]:
    """Sort each top-left to bottom-right diagonal in ascending order.

    Args:
        mat: Rectangular matrix of size m x n, sorted in place.
        heap_factory: Create fresh min-heap storage for each diagonal.

    Returns:
        The matrix with each diagonal sorted.

    Examples:
        >>> sort_diagonally([[3, 3, 1, 1], [2, 2, 1, 2], [1, 1, 1, 2]])
        [[1, 1, 1, 1], [1, 2, 2, 2], [1, 2, 3, 3]]
    """
    if not mat:
        return mat
    rows, cols = len(mat), len(mat[0])
    if any(len(row) != cols for row in mat):
        raise ValueError("Expected a rectangular matrix")
    if min(rows, cols) < 2:
        return mat

    # The column minus row is constant along a diagonal.
    for offset in range(1 - rows, cols):
        row, col = max(-offset, 0), max(offset, 0)
        length = min(rows - row, cols - col)
        if length > 1:
            values = (mat[row + i][col + i] for i in range(length))
            heap = new_heap(heap_factory, values)
            for i in range(length):
                mat[row + i][col + i] = heap_pop(heap)
    return mat
