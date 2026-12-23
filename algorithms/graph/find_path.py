"""
Find Paths in a Graph

Use depth-first search to enumerate simple paths and breadth-first search
to find a shortest path without enumerating longer alternatives.

Complexity:
    Time:  O(V!) worst case for enumeration, O(V + E) for shortest path
    Space: O(V + E) excluding returned paths
"""

from __future__ import annotations

from collections import deque
from collections.abc import Iterator

from algorithms.data_structures.graph.protocols import V

from ._views import GraphInput, adjacency, neighbors_of


def _paths(
    graph: GraphInput[V], start: V, end: V, prefix: list[V] | None
) -> Iterator[list[V]]:
    # Multiple paths can visit the same row, even if it was an iterator.
    rows = adjacency(graph)
    path = [*(prefix or []), start]
    visited = set(path)

    def visit(vertex: V) -> Iterator[list[V]]:
        if vertex == end:
            yield path.copy()
            return
        for neighbor in rows.get(vertex, []):
            if neighbor not in visited:
                path.append(neighbor)
                visited.add(neighbor)
                yield from visit(neighbor)
                visited.remove(neighbor)
                path.pop()

    yield from visit(start)


def find_path(
    graph: GraphInput[V],
    start: V,
    end: V,
    path: list[V] | None = None,
) -> list[V] | None:
    """Find a path between *start* and *end* using backtracking.

    Args:
        graph: Adjacency list.
        start: Source node.
        end: Target node.
        path: Accumulated path (internal use).

    Returns:
        A list representing the path, or None if no path exists.

    Examples:
        >>> find_path({'A': ['B'], 'B': ['C'], 'C': []}, 'A', 'C')
        ['A', 'B', 'C']
    """
    return next(_paths(graph, start, end, path), None)


def find_all_path(
    graph: GraphInput[V],
    start: V,
    end: V,
    path: list[V] | None = None,
) -> list[list[V]]:
    """Find all paths between *start* and *end*.

    Args:
        graph: Adjacency list.
        start: Source node.
        end: Target node.
        path: Accumulated path (internal use).

    Returns:
        A list of all paths, where each path is a list of nodes.

    Examples:
        >>> find_all_path({'A': ['B', 'C'], 'B': ['C'], 'C': []}, 'A', 'C')
        [['A', 'B', 'C'], ['A', 'C']]
    """
    return list(_paths(graph, start, end, path))


def find_shortest_path(
    graph: GraphInput[V],
    start: V,
    end: V,
    path: list[V] | None = None,
) -> list[V] | None:
    """Find the shortest path between *start* and *end*.

    Args:
        graph: Adjacency list.
        start: Source node.
        end: Target node.
        path: Accumulated path (internal use).

    Returns:
        The shortest path as a list of nodes, or None if unreachable.

    Examples:
        >>> find_shortest_path({'A': ['B', 'C'], 'B': ['C'], 'C': []}, 'A', 'C')
        ['A', 'C']
    """
    neighbors = neighbors_of(graph)
    queue = deque([start])
    parent = {vertex: vertex for vertex in (path or [])}
    parent[start] = start
    while queue:
        vertex = queue.popleft()
        if vertex == end:
            route = [end]
            while route[-1] != start:
                route.append(parent[route[-1]])
            return (path or []) + route[::-1]
        for neighbor in neighbors(vertex):
            if neighbor not in parent:
                parent[neighbor] = vertex
                queue.append(neighbor)
    return None
