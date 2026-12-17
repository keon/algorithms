"""
Walls and Gates

Fill each empty room (INF) with the distance to its nearest gate (0).
Walls are represented by -1.

Reference: https://leetcode.com/problems/walls-and-gates/

Complexity:
    Time:  O(M * N)
    Space: O(M * N) queue
"""

from __future__ import annotations

from collections import deque


def walls_and_gates(rooms: list[list[int]]) -> None:
    """Fill *rooms* in place with distances to nearest gates.

    Args:
        rooms: 2D grid (-1 = wall, 0 = gate, INF = empty room).

    Examples:
        >>> r = [[float('inf'), 0]]; walls_and_gates(r); r
        [[1, 0]]
    """
    queue = deque(
        (i, j) for i, row in enumerate(rooms) for j, cell in enumerate(row) if cell == 0
    )
    while queue:
        i, j = queue.popleft()
        distance = rooms[i][j] + 1
        for x, y in ((i - 1, j), (i + 1, j), (i, j - 1), (i, j + 1)):
            if (
                0 <= x < len(rooms)
                and 0 <= y < len(rooms[x])
                and rooms[x][y] > distance
            ):
                rooms[x][y] = distance
                queue.append((x, y))
