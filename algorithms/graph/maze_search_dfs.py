"""
Maze Search (DFS)

Find the shortest path from the top-left corner to the bottom-right corner
of a grid using depth-first search with backtracking.  Only cells with
value 1 may be traversed.  Returns -1 if no path exists.

Complexity:
    Time:  O(4^(M*N)) worst case (backtracking)
    Space: O(M * N)
"""

from __future__ import annotations


def find_path(maze: list[list[int]]) -> int:
    """Return the shortest path length in *maze*, or -1 if unreachable.

    Args:
        maze: 2D grid where 1 = passable, 0 = blocked.

    Returns:
        Minimum steps from (0,0) to (height-1, width-1), or -1.

    Examples:
        >>> find_path([[1, 1], [1, 1]])
        2
    """
    if not maze or not maze[0] or maze[0][0] != 1:
        return -1
    return _dfs(maze, 0, 0, 0, -1)


def _dfs(
    maze: list[list[int]],
    i: int,
    j: int,
    depth: int,
    cnt: int,
) -> int:
    """Recursive DFS helper for maze search.

    Args:
        maze: The grid (modified temporarily during recursion).
        i: Current row.
        j: Current column.
        depth: Current path length.
        cnt: Best path length found so far (-1 = none).

    Returns:
        Updated best path length.
    """
    if cnt != -1 and depth >= cnt:
        return cnt
    if i == len(maze) - 1 and j == len(maze[i]) - 1:
        return depth

    maze[i][j] = 0
    try:
        for x, y in ((i, j + 1), (i + 1, j), (i, j - 1), (i - 1, j)):
            if 0 <= x < len(maze) and 0 <= y < len(maze[x]) and maze[x][y] == 1:
                cnt = _dfs(maze, x, y, depth + 1, cnt)
        return cnt
    finally:
        maze[i][j] = 1
