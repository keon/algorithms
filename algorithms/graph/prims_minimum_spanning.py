"""
Prim's Minimum Spanning Tree

Computes the weight of a minimum spanning tree for a connected weighted
undirected graph using a priority queue.

Reference: https://en.wikipedia.org/wiki/Prim%27s_algorithm

Complexity:
    Time:  O(E log V)
    Space: O(V + E)
"""

from __future__ import annotations

from collections.abc import Mapping
from itertools import count
from typing import Any

from algorithms.data_structures.graph import WeightedGraphLike
from algorithms.data_structures.heap import HeapFactory, heap_pop, heap_push, new_heap

from ._views import WeightedInput, arcs


def prims_minimum_spanning(
    graph_used: dict[Any, list[list[int | Any]]] | WeightedInput[Any],
    *,
    heap_factory: HeapFactory[tuple[float, int, Any]] = list,
) -> float:
    """Return the total weight of the MST using Prim's algorithm.

    Args:
        graph_used: Weighted graph or legacy lists of [weight, neighbor] pairs.
        heap_factory: Create empty minimum-first storage for the search.

    Returns:
        Sum of edge weights in the minimum spanning tree.

    Raises:
        ValueError: If the graph is disconnected.

    Examples:
        >>> prims_minimum_spanning({1: [[1, 2]], 2: [[1, 1]]})
        1
    """
    # Like Kruskal, treat each input edge as an undirected connection.
    rows: dict[Any, list[tuple[Any, float]]]
    if isinstance(graph_used, WeightedGraphLike):
        rows = {v: [] for v in graph_used.vertices()}
        for u, v, weight in arcs(graph_used):
            rows[u].append((v, weight))
            if getattr(graph_used, "directed", True):
                rows[v].append((u, weight))
    else:
        rows = {v: [] for v in graph_used}
        for u, row in graph_used.items():
            neighbors = (
                row.items()
                if isinstance(row, Mapping)
                else ((v, weight) for weight, v in row)
            )
            for v, weight in neighbors:
                rows[u].append((v, weight))
                rows.setdefault(v, []).append((u, weight))
    if not rows:
        return 0
    order = count()
    heap = new_heap(heap_factory)
    heap_push(heap, (0, next(order), next(iter(rows))))
    visited = set()
    mincost: float = 0
    while heap:
        cost, _, node = heap_pop(heap)
        if node in visited:
            continue
        visited.add(node)
        mincost += cost
        for adjacent, distance in rows[node]:
            if adjacent not in visited:
                heap_push(heap, (distance, next(order), adjacent))
    if len(visited) != len(rows):
        raise ValueError("Graph must be connected")
    return mincost
