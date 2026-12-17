"""
Check if a Directed Graph is Strongly Connected

A directed graph is strongly connected if every vertex is reachable from
every other vertex.  This implementation uses two DFS passes (one on the
original graph and one on the reversed graph).

Reference: https://en.wikipedia.org/wiki/Strongly_connected_component

Complexity:
    Time:  O(V + E)
    Space: O(V + E)

>>> is_strongly_connected({0: [1], 1: [0]})
True
>>> is_strongly_connected({0: [1], 1: []})
False
"""

from __future__ import annotations

from typing import Generic, cast, overload

from algorithms.data_structures.graph.protocols import V

from ._views import GraphInput, graph_rows
from .traversal import dfs_traverse


class Graph(Generic[V]):
    """A directed graph for strong-connectivity testing."""

    @overload
    def __init__(self: Graph[int], vertex_count: int) -> None: ...

    @overload
    def __init__(self, vertex_count: GraphInput[V]) -> None: ...

    def __init__(self, vertex_count: int | GraphInput[V]) -> None:
        self.graph = cast(dict[V, list[V]], graph_rows(vertex_count))
        self.vertex_count = len(self.graph)

    def add_edge(self, source: V, target: V) -> None:
        self.graph.setdefault(source, []).append(target)
        self.graph.setdefault(target, [])
        self.vertex_count = len(self.graph)

    def dfs(self) -> bool:
        """Check reachability from the first vertex."""
        if not self.graph:
            return True
        return (
            len(dfs_traverse(self.graph, next(iter(self.graph)))) == self.vertex_count
        )

    def reverse_graph(self) -> Graph[V]:
        reverse: Graph[V] = Graph({u: [] for u in self.graph})
        for source, adjacent in self.graph.items():
            for target in adjacent:
                reverse.add_edge(target, source)
        return reverse

    def is_strongly_connected(self) -> bool:
        """Each vertex must reach and be reachable from the first vertex."""
        return self.dfs() and self.reverse_graph().dfs()


def is_strongly_connected(graph: GraphInput[V]) -> bool:
    return Graph(graph).is_strongly_connected()
