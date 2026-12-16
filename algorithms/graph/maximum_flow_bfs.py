"""
Maximum Flow via BFS

Computes maximum flow in a network represented as an adjacency matrix,
using BFS to find augmenting paths.

Reference: https://en.wikipedia.org/wiki/Ford%E2%80%93Fulkerson_algorithm

Complexity:
    Time:  O(V * E^2)
    Space: O(V^2)
"""

from __future__ import annotations

import copy
import queue
from typing import Any

from ._views import WeightedInput, capacity_matrix


def maximum_flow_bfs(
    adjacency_matrix: list[list[int]] | WeightedInput[Any],
    source: Any = None,
    sink: Any = None,
) -> int:
    """Compute maximum flow using BFS augmenting paths.

    The default source and sink are the first and last vertices.

    Args:
        adjacency_matrix: Capacity matrix or weighted graph.
        source: Optional source vertex.
        sink: Optional sink vertex.

    Returns:
        The maximum flow value.

    Examples:
        >>> maximum_flow_bfs([[0, 10, 0], [0, 0, 10], [0, 0, 0]])
        10
    """
    labels, adjacency_matrix = capacity_matrix(adjacency_matrix)
    if len(adjacency_matrix) < 2:
        return 0
    start = 0 if source is None else labels.index(source)
    end = len(labels) - 1 if sink is None else labels.index(sink)
    if start == end:
        return 0
    new_array = copy.deepcopy(adjacency_matrix)
    total = 0

    while True:
        visited = [0] * len(new_array)
        path = [0] * len(new_array)

        bfs: queue.Queue[int] = queue.Queue()

        visited[start] = 1
        bfs.put(start)

        while bfs.qsize() > 0:
            src = bfs.get()
            for k in range(len(new_array)):
                if new_array[src][k] > 0 and visited[k] == 0:
                    visited[k] = 1
                    bfs.put(k)
                    path[k] = src

        if visited[end] == 0:
            break

        tmp = end
        min_flow = new_array[path[tmp]][tmp]
        while tmp != start:
            if min_flow > new_array[path[tmp]][tmp]:
                min_flow = new_array[path[tmp]][tmp]
            tmp = path[tmp]

        tmp = end

        while tmp != start:
            # Reverse residual capacity lets later paths reroute this flow.
            new_array[path[tmp]][tmp] -= min_flow
            new_array[tmp][path[tmp]] += min_flow
            tmp = path[tmp]

        total = total + min_flow

    return total
