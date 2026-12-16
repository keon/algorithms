"""
A* (A-star) Search Algorithm

Finds the shortest path in a weighted graph using a heuristic function.

Reference: https://en.wikipedia.org/wiki/A*_search_algorithm

Complexity:
    Time:  O(E log V) with a binary heap
    Space: O(V + E)
"""

from __future__ import annotations

import heapq
from collections.abc import Callable, Iterable, Mapping
from itertools import count
from typing import Any

from algorithms.data_structures.graph import WeightedGraphLike

from ._views import WeightedInput


def a_star(
    graph: dict[Any, list[tuple[Any, float]]] | WeightedInput[Any],
    start: Any,
    goal: Any,
    h: Callable[[Any], float],
) -> tuple[list[Any] | None, float]:
    """Find the shortest path using A* search.

    Args:
        graph: Weighted graph or mapping to (neighbor, cost) pairs.
        start: Starting node.
        goal: Goal node.
        h: Admissible heuristic with h(goal) equal to zero.

    Returns:
        A tuple (path, total_cost). If no path exists, returns (None, inf).

    Examples:
        >>> g = {'A': [('B', 1)], 'B': [('C', 2)], 'C': []}
        >>> a_star(g, 'A', 'C', lambda n: 0)
        (['A', 'B', 'C'], 3)
    """

    def neighbors(vertex: Any) -> Iterable[tuple[Any, float]]:
        if isinstance(graph, WeightedGraphLike):
            return graph.weighted_neighbors(vertex)
        row = graph.get(vertex, [])
        return row.items() if isinstance(row, Mapping) else row

    # A negative edge can invalidate the first goal popped from the heap,
    # even if the search has not reached that edge yet.
    vertices = (
        graph.vertices() if isinstance(graph, WeightedGraphLike) else graph.keys()
    )
    if any(weight < 0 for u in vertices for _, weight in neighbors(u)):
        raise ValueError("A* requires nonnegative weights")

    order = count()
    queue: list[tuple[float, int, float, Any]] = [(h(start), next(order), 0, start)]
    best = {start: 0.0}
    parent: dict[Any, Any] = {}
    while queue:
        _, _, cost, current = heapq.heappop(queue)
        if cost > best[current]:
            continue
        if current == goal:
            path = [current]
            while path[-1] != start:
                path.append(parent[path[-1]])
            return path[::-1], cost
        for neighbor, weight in neighbors(current):
            candidate = cost + weight
            if candidate < best.get(neighbor, float("inf")):
                best[neighbor] = candidate
                parent[neighbor] = current
                heapq.heappush(
                    queue, (candidate + h(neighbor), next(order), candidate, neighbor)
                )
    return None, float("inf")
