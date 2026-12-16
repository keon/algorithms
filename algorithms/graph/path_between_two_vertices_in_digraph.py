"""
Path Between Two Vertices in a Directed Graph

Determines whether there is a directed path from a source vertex to a
target vertex using DFS.

Complexity:
    Time:  O(V + E)
    Space: O(V)
"""

from __future__ import annotations

from typing import Any

from ._views import GraphInput, graph_rows
from .traversal import dfs_traverse


class Graph:
    """A directed graph for reachability queries."""

    def __init__(self, vertex_count: int | GraphInput[Any]) -> None:
        self.graph = graph_rows(vertex_count)
        self.vertex_count = len(self.graph)
        self.has_path = False

    def add_edge(self, source: Any, target: Any) -> None:
        self.graph.setdefault(source, []).append(target)
        self.graph.setdefault(target, [])
        self.vertex_count = len(self.graph)

    def is_reachable(self, source: Any, target: Any) -> bool:
        """Return whether a directed path exists, including the zero-edge path.

        >>> g = Graph(2); g.add_edge(0, 1); g.is_reachable(0, 1)
        True
        """
        self.has_path = is_reachable(self.graph, source, target)
        return self.has_path


def is_reachable(graph: GraphInput[Any], source: Any, target: Any) -> bool:
    return target in dfs_traverse(graph, source)
