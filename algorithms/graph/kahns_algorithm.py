"""
Kahn's Algorithm (Topological Sort via BFS)

Computes a topological ordering of a directed acyclic graph using an
in-degree based BFS approach.

Reference: https://en.wikipedia.org/wiki/Topological_sorting#Kahn's_algorithm

Complexity:
    Time:  O(V + E)
    Space: O(V + E)
"""

from __future__ import annotations

from typing import overload

from algorithms.data_structures.graph.protocols import V

from ._views import GraphInput
from .topological_sort_bfs import topological_sort


class Solution:
    """Wrapper class for Kahn's topological sort."""

    @overload
    def topological_sort(self, vertices: int, adj: list[list[int]]) -> list[int]: ...

    @overload
    def topological_sort(
        self, vertices: GraphInput[V], adj: None = None
    ) -> list[V]: ...

    def topological_sort(
        self, vertices: int | GraphInput[V], adj: list[list[int]] | None = None
    ) -> list[int] | list[V]:
        """Return a topological ordering of the graph.

        Args:
            vertices: Graph, or number of vertices for an indexed list.
            adj: Adjacency list where adj[i] lists neighbours of vertex *i*.

        Returns:
            A list of vertices in topological order, or an empty list if a
            cycle is detected.

        Examples:
            >>> Solution().topological_sort(3, [[1], [2], []])
            [0, 1, 2]
        """
        try:
            if isinstance(vertices, int):
                if adj is None:
                    raise TypeError("Pass an adjacency list with the vertex count")
                return topological_sort({i: adj[i] for i in range(vertices)})
            return topological_sort(vertices)
        except ValueError:
            return []
