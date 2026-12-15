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

import heapq
from itertools import count
from typing import Any


def prims_minimum_spanning(
    graph_used: dict[Any, list[list[int | Any]]],
) -> int:
    """Return the total weight of the MST using Prim's algorithm.

    Args:
        graph_used: Adjacency list as ``{node: [[weight, neighbour], ...]}``.

    Returns:
        Sum of edge weights in the minimum spanning tree.

    Raises:
        ValueError: If the graph is disconnected.

    Examples:
        >>> prims_minimum_spanning({1: [[1, 2]], 2: [[1, 1]]})
        1
    """
    if not graph_used:
        return 0
    # Break ties without comparing arbitrary vertex labels.
    order = count()
    heap = [(0, next(order), next(iter(graph_used)))]
    visited = set()
    mincost = 0
    while heap:
        cost, _, node = heapq.heappop(heap)
        if node in visited:
            continue
        visited.add(node)
        mincost += cost
        for distance, adjacent in graph_used[node]:
            if adjacent not in visited:
                heapq.heappush(heap, (distance, next(order), adjacent))
    if len(visited) != len(graph_used):
        raise ValueError("Graph must be connected")
    return mincost
