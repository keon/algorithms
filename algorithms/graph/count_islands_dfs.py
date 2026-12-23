"""
Count Islands (DFS)

Given a 2D grid of 1s (land) and 0s (water), count the number of islands
using depth-first search.

Reference: https://leetcode.com/problems/number-of-islands/

Complexity:
    Time:  O(M * N)
    Space: O(M * N) explicit stack in worst case
"""

from __future__ import annotations


def num_islands(grid: list[list[int]]) -> int:
    """Return the number of islands in *grid*.

    Args:
        grid: 2D matrix of 0s and 1s (modified in place during traversal).

    Returns:
        Number of connected components of 1s.

    Examples:
        >>> num_islands([[1, 0], [0, 1]])
        2
    """
    count = 0
    for i in range(len(grid)):
        for j, col in enumerate(grid[i]):
            if col == 1:
                _dfs(grid, i, j)
                count += 1
    return count


def _dfs(grid: list[list[int]], i: int, j: int) -> None:
    """Mark land on discovery to keep each cell on the stack at most once."""
    stack = [(i, j)]
    grid[i][j] = 0
    while stack:
        x, y = stack.pop()
        for r, c in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if 0 <= r < len(grid) and 0 <= c < len(grid[r]) and grid[r][c] == 1:
                grid[r][c] = 0
                stack.append((r, c))
