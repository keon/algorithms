"""
Transitive Closure via DFS

Computes the transitive closure of a directed graph using depth-first
search.

Reference: https://en.wikipedia.org/wiki/Transitive_closure#In_graph_theory

Complexity:
    Time:  O(V * (V + E))
    Space: O(V^2)
"""

from __future__ import annotations

from typing import Any

from ._views import GraphInput, graph_rows
from .traversal import dfs_traverse


class Graph:
    """A directed graph for transitive closure computation."""

    def __init__(self, vertices: int | GraphInput[Any]) -> None:
        self.graph = graph_rows(vertices)
        self.vertex_count = len(self.graph)
        self.closure = [[0] * self.vertex_count for _ in self.graph]

    def add_edge(self, source: Any, target: Any) -> None:
        self.graph.setdefault(source, []).append(target)
        self.graph.setdefault(target, [])
        self.vertex_count = len(self.graph)

    def transitive_closure(self) -> list[list[int]]:
        """Return reachability in vertex order, including zero-length paths.

        >>> g = Graph(2); g.add_edge(0, 1); g.transitive_closure()
        [[1, 1], [0, 1]]
        """
        self.closure = transitive_closure(self.graph)
        return self.closure


def transitive_closure(graph: GraphInput[Any]) -> list[list[int]]:
    rows = graph_rows(graph)
    result = []
    for source in rows:
        reached = dfs_traverse(rows, source)
        result.append([int(v in reached) for v in rows])
    return result
