"""
Check Bipartite Graph

Determine whether an undirected graph is bipartite using BFS colouring.

Reference: https://en.wikipedia.org/wiki/Bipartite_graph

Complexity:
    Time:  O(V^2)  (adjacency-matrix representation)
    Space: O(V)
"""

from __future__ import annotations

from collections import deque


def check_bipartite(adj_list: list[list[int]]) -> bool:
    """Return True if the graph represented by *adj_list* is bipartite.

    Args:
        adj_list: An n*n adjacency matrix where adj_list[i][j] is truthy if
            there is an edge between vertex *i* and vertex *j*.

    Returns:
        True if bipartite, False otherwise.

    Examples:
        >>> check_bipartite([[0, 1, 0], [1, 0, 1], [0, 1, 0]])
        True
    """
    vertices = len(adj_list)

    colors = [-1] * vertices
    for start in range(vertices):
        if colors[start] != -1:
            continue
        colors[start] = 0
        queue = deque([start])
        while queue:
            current = queue.popleft()
            for adjacent, edge in enumerate(adj_list[current]):
                if not edge:
                    continue
                if colors[adjacent] == colors[current]:
                    return False
                if colors[adjacent] == -1:
                    colors[adjacent] = 1 - colors[current]
                    queue.append(adjacent)
    return True
