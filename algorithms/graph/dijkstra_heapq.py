"""
Dijkstra's Shortest-Path Algorithm (Heap-Optimised)

Computes single-source shortest paths in a graph with non-negative edge
weights using a min-heap (priority queue) for efficient vertex selection.

This adjacency-list implementation is faster than the O(V²) matrix version
for sparse graphs.

Reference: https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm

Complexity:
    Time:  O((V + E) log V)  using a binary heap
    Space: O(V + E)
"""

from __future__ import annotations

from itertools import count

from algorithms.data_structures.graph.protocols import V
from algorithms.data_structures.heap import HeapFactory, heap_pop, heap_push, new_heap

from ._views import OMITTED, Omitted, WeightedInput, arcs, vertices_of, weights_of


def dijkstra(
    graph: WeightedInput[V],
    source: V,
    target: V | None | Omitted = OMITTED,
    *,
    heap_factory: HeapFactory[tuple[float, int, V]] = list,
) -> tuple[int | float, list[V]]:
    """Return the shortest distance and path from *source* to *target*.

    Args:
        graph: Graph or adjacency mapping from each vertex to
               {neighbour: weight}.
        source: Starting vertex.
        target: Destination vertex.  When omitted, compute shortest
                distances to all reachable vertices and return the path
                to the last vertex relaxed. Explicit None selects that
                default only when None is not a vertex.
        heap_factory: Create empty minimum-first storage for the search.

    Returns:
        A ``(distance, path)`` tuple where *distance* is the total
        shortest-path cost and *path* is the list of vertices from
        *source* to *target* inclusive.  If *target* is unreachable the
        distance is ``float('inf')`` and the path is empty.

    Examples:
        >>> g = {
        ...     "s": {"a": 2, "b": 1},
        ...     "a": {"s": 3, "b": 4, "c": 8},
        ...     "b": {"s": 4, "a": 2, "d": 2},
        ...     "c": {"a": 2, "d": 7, "t": 4},
        ...     "d": {"b": 1, "c": 11, "t": 5},
        ...     "t": {"c": 3, "d": 5},
        ... }
        >>> dijkstra(g, "s", "t")
        (8, ['s', 'b', 'd', 't'])
    """
    if any(weight < 0 for _, _, weight in arcs(graph)):
        raise ValueError("Dijkstra requires nonnegative weights")
    if target is None and None not in vertices_of(graph):
        target = OMITTED
    neighbors = weights_of(graph)
    dist: dict[V, float] = {source: 0}
    prev: dict[V, V] = {}
    order = count()
    heap = new_heap(heap_factory)
    heap_push(heap, (0, next(order), source))
    last = source
    while heap:
        d, _, u = heap_pop(heap)
        if d > dist[u]:
            continue
        if not isinstance(target, Omitted) and u == target:
            last = u
            break
        for v, weight in neighbors(u):
            alt = d + weight
            if alt < dist.get(v, float("inf")):
                dist[v] = alt
                prev[v] = u
                last = v
                heap_push(heap, (alt, next(order), v))

    if not isinstance(target, Omitted) and target not in dist:
        return float("inf"), []

    path = [last]
    while path[-1] != source:
        path.append(prev[path[-1]])
    return dist[last], path[::-1]
