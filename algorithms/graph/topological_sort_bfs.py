"""
Topological Sort (Kahn's Algorithm / BFS)

Computes a topological ordering of a directed acyclic graph.  Raises
ValueError when a cycle is detected.

Reference: https://en.wikipedia.org/wiki/Topological_sorting#Kahn's_algorithm

Complexity:
    Time:  O(V + E)
    Space: O(V + E)
"""

from __future__ import annotations

from collections import deque
from typing import overload

from algorithms.data_structures.graph.protocols import V

from ._views import GraphInput, adjacency


@overload
def topological_sort(vertices: int, edges: list[tuple[int, int]]) -> list[int]: ...


@overload
def topological_sort(vertices: GraphInput[V], edges: None = None) -> list[V]: ...


def topological_sort(
    vertices: int | GraphInput[V], edges: list[tuple[int, int]] | None = None
) -> list[int] | list[V]:
    """Return a topological ordering of the vertices.

    Args:
        vertices: Graph, or number of vertices for integer edge pairs.
        edges: Directed edges as (u, v) meaning u -> v.

    Returns:
        List of vertices in topological order.

    Raises:
        ValueError: If the graph contains a cycle.

    Examples:
        >>> topological_sort(3, [(0, 1), (1, 2)])
        [0, 1, 2]
    """
    if isinstance(vertices, int):
        if edges is None:
            raise TypeError("Pass edges with the vertex count")
        graph: dict[int, list[int]] = {i: [] for i in range(vertices)}
        for u, v in edges:
            graph[u].append(v)
        return _sort(graph)
    if edges is not None:
        raise TypeError("Pass a graph on its own")
    return _sort(adjacency(vertices))


def _sort(graph: dict[V, list[V]]) -> list[V]:
    in_degree = dict.fromkeys(graph, 0)
    for row in graph.values():
        for vertex in row:
            in_degree[vertex] += 1
    queue = deque(u for u in graph if in_degree[u] == 0)
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            in_degree[neighbor] -= 1
            if in_degree[neighbor] == 0:
                queue.append(neighbor)
    if len(order) != len(graph):
        raise ValueError("Cycle detected, topological sort failed")
    return order
