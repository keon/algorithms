"""
Count Islands (BFS)

Given a 2D grid of 1s (land) and 0s (water), count the number of islands
using breadth-first search.  An island is a group of adjacent lands
connected horizontally or vertically.

Reference: https://leetcode.com/problems/number-of-islands/

Complexity:
    Time:  O(M * N)
    Space: O(M * N)
"""

from __future__ import annotations

from collections import deque


def count_islands(grid: list[list[int]]) -> int:
    """Return the number of islands in *grid*.

    Args:
        grid: 2D matrix of 0s and 1s.

    Returns:
        Number of connected components of 1s.

    Examples:
        >>> count_islands([[1, 0], [0, 1]])
        2
    """
    visited: set[tuple[int, int]] = set()
    count = 0
    for i, row in enumerate(grid):
        for j, cell in enumerate(row):
            if cell != 1 or (i, j) in visited:
                continue
            count += 1
            visited.add((i, j))
            queue = deque([(i, j)])
            while queue:
                x, y = queue.popleft()
                for r, c in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
                    if (
                        0 <= r < len(grid)
                        and 0 <= c < len(grid[r])
                        and grid[r][c] == 1
                        and (r, c) not in visited
                    ):
                        visited.add((r, c))
                        queue.append((r, c))
    return count
