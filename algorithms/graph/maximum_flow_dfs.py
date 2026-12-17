"""
Maximum Flow via DFS

Computes maximum flow in a network represented as an adjacency matrix,
using DFS to find augmenting paths.

Reference: https://en.wikipedia.org/wiki/Ford%E2%80%93Fulkerson_algorithm

Complexity:
    Time:  O(E * f)  where f is the max flow value
    Space: O(V^2)
"""

from __future__ import annotations

import copy
from typing import overload

from algorithms.data_structures.graph.protocols import V

from ._views import WeightedInput, capacity_matrix, flow_endpoints


@overload
def maximum_flow_dfs(
    adjacency_matrix: list[list[int]],
    source: int | None = None,
    sink: int | None = None,
) -> int: ...


@overload
def maximum_flow_dfs(
    adjacency_matrix: WeightedInput[V], source: V | None = None, sink: V | None = None
) -> int: ...


def maximum_flow_dfs(
    adjacency_matrix: list[list[int]] | WeightedInput[V],
    source: V | None = None,
    sink: V | None = None,
) -> int:
    """Compute maximum flow using DFS augmenting paths.

    The default source and sink are the first and last vertices.

    Args:
        adjacency_matrix: Capacity matrix or weighted graph.
        source: Optional source vertex.
        sink: Optional sink vertex.

    Returns:
        The maximum flow value.

    Examples:
        >>> maximum_flow_dfs([[0, 10, 0], [0, 0, 10], [0, 0, 0]])
        10
    """
    labels, adjacency_matrix = capacity_matrix(adjacency_matrix)
    if len(adjacency_matrix) < 2:
        return 0
    start, end = flow_endpoints(labels, source, sink)
    if start == end:
        return 0
    new_array = copy.deepcopy(adjacency_matrix)
    total = 0

    while True:
        visited = [0] * len(new_array)
        path = [0] * len(new_array)

        stack: list[int] = []

        visited[start] = 1
        stack.append(start)

        while len(stack) > 0:
            src = stack.pop()
            for k in range(len(new_array)):
                if new_array[src][k] > 0 and visited[k] == 0:
                    visited[k] = 1
                    stack.append(k)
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
