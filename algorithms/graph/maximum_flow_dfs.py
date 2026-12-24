"""
Maximum Flow via DFS

Computes maximum flow in a network represented as an adjacency matrix,
using DFS to find augmenting paths.

Reference: https://en.wikipedia.org/wiki/Ford%E2%80%93Fulkerson_algorithm

Complexity:
    Time:  O(V^2 * (f + 1))  where f is the max flow value
    Space: O(V^2)
"""

from __future__ import annotations

from typing import overload

from algorithms.data_structures.graph.protocols import V

from ._views import OMITTED, Omitted, WeightedInput, capacity_matrix, flow_endpoints
from .maximum_flow import _augmenting_flow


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
    source: V | None | Omitted = OMITTED,
    sink: V | None | Omitted = OMITTED,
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
    return _augmenting_flow(adjacency_matrix, start, end, breadth_first=False)
