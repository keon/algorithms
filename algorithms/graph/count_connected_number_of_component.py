"""
Count Connected Components in an Undirected Graph

Uses DFS to count the number of connected components.

Reference: https://en.wikipedia.org/wiki/Component_(graph_theory)

Complexity:
    Time:  O(V + E)
    Space: O(V + E)
"""

from __future__ import annotations

from collections.abc import Iterable
from typing import Any

from ._views import GraphInput, undirected_rows


def count_components(
    adjacency_list: list[list[int]] | GraphInput[Any], size: int | None = None
) -> int:
    """Return the number of connected components.

    Args:
        adjacency_list: Graph, mapping or indexed list of neighbors.
        size: Legacy lists start at one when a size is supplied.

    Returns:
        The count of connected components.

    Examples:
        >>> count_components([[], [2], [1]], 2)
        1
    """
    starts: Iterable[Any]
    if isinstance(adjacency_list, list):
        # The two-argument form has historically started at vertex one.
        starts = range(1, size + 1) if size is not None else range(len(adjacency_list))
        rows = {i: set(row) for i, row in enumerate(adjacency_list)}
    else:
        rows = undirected_rows(adjacency_list)
        starts = rows.keys()
    visited: set[Any] = set()
    count = 0
    for vertex in starts:
        if vertex in visited:
            continue
        count += 1
        stack = [vertex]
        while stack:
            u = stack.pop()
            if u not in visited:
                visited.add(u)
                stack.extend(rows[u] - visited)
    return count
