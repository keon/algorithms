"""
Check Bipartite Graph

Determine whether an undirected graph is bipartite using BFS colouring.

Reference: https://en.wikipedia.org/wiki/Bipartite_graph

Complexity:
    Time:  O(V + E) for lists, O(V^2) for matrices
    Space: O(V + E)
"""

from __future__ import annotations

from collections import deque
from typing import Any

from ._views import GraphInput, undirected_rows


def check_bipartite(adj_list: list[list[int]] | GraphInput[Any]) -> bool:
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
    if isinstance(adj_list, list):
        # Legacy binary matrices use zero for absence.
        rows = undirected_rows(
            {
                i: [j for j, present in enumerate(row) if present]
                for i, row in enumerate(adj_list)
            }
        )
    else:
        rows = undirected_rows(adj_list)
    colors: dict[Any, int] = {}
    for start in rows:
        if start in colors:
            continue
        colors[start] = 0
        queue = deque([start])
        while queue:
            current = queue.popleft()
            for neighbor in rows[current]:
                if colors.get(neighbor) == colors[current]:
                    return False
                if neighbor not in colors:
                    colors[neighbor] = 1 - colors[current]
                    queue.append(neighbor)
    return True
