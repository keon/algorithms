"""
Bellman-Ford Algorithm for Single-Source Shortest Path

Finds the shortest paths from a source vertex to all other vertices in a
weighted directed graph.  Unlike Dijkstra's algorithm it can handle graphs
with negative edge weights.

Reference: https://en.wikipedia.org/wiki/Bellman%E2%80%93Ford_algorithm

Complexity:
    Time:  O(V * E)
    Space: O(V + E)
"""

from __future__ import annotations

from typing import cast

from algorithms.data_structures.graph.protocols import V

from ._views import WeightedInput, arcs, vertices_of


def bellman_ford(graph: WeightedInput[V], source: V) -> bool:
    """Compute shortest paths from *source* and detect negative cycles.

    Args:
        graph: Weighted directed graph as
            ``{node: {neighbor: edge_weight, ...}, ...}``.
        source: The starting vertex.

    Returns:
        True if shortest paths were computed (no negative cycle), False
        otherwise.

    Examples:
        >>> g = {'a': {'b': 1}, 'b': {'c': 2}, 'c': {}}
        >>> bellman_ford(g, 'a')
        True
    """
    _, _, has_cycle = bellman_ford_paths(graph, source)
    return not has_cycle


def bellman_ford_paths(
    graph: WeightedInput[V], source: V
) -> tuple[dict[V, float] | None, dict[V, V | None] | None, bool]:
    """Compute shortest-path distances and predecessors via Bellman-Ford."""
    edges = list(arcs(graph))
    distance = dict.fromkeys(vertices_of(graph), float("inf"))
    distance[source] = 0
    # When None is a real label, missing keys distinguish unreachable
    # vertices from vertices reached directly via None.
    predecessor: dict[V, V | None] = (
        {source: None} if None in distance else dict.fromkeys(distance)
    )
    for _ in range(len(distance) - 1):
        changed = False
        for u, v, weight in edges:
            if distance[u] + weight < distance[v]:
                distance[v] = distance[u] + weight
                predecessor[v] = u
                changed = True
        if not changed:
            break

    if any(distance[u] + weight < distance[v] for u, v, weight in edges):
        return None, None, True
    return distance, predecessor, False


def reconstruct_shortest_path(
    predecessor: dict[V, V | None], source: V, target: V
) -> list[V]:
    """Rebuild the shortest path from *source* to *target*."""
    path = [target]
    seen = {target}
    while path[-1] != source:
        if path[-1] not in predecessor:
            return []
        parent = predecessor[path[-1]]
        if parent in seen or (parent is None and None not in predecessor):
            return []
        # Membership above ensures a None parent is itself a vertex.
        vertex = cast(V, parent)
        path.append(vertex)
        seen.add(vertex)
    path.reverse()
    return path
