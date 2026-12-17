"""
Tarjan's Strongly Connected Components Algorithm

Finds all strongly connected components in a directed graph.

Reference: https://en.wikipedia.org/wiki/Tarjan%27s_strongly_connected_components_algorithm

Complexity:
    Time:  O(V + E)
    Space: O(V + E)

>>> graph = {0: [1], 1: [0, 2], 2: []}
>>> sorted(sorted(group) for group in Tarjan(graph).sccs)
[[0, 1], [2]]
"""

from __future__ import annotations

from typing import Any

from algorithms.data_structures.graph import DirectedGraph

from ._views import GraphInput, adjacency


class Tarjan:
    """Find SCCs via Tarjan's algorithm."""

    def __init__(self, dict_graph: GraphInput[Any]) -> None:
        """Build the graph and compute all SCCs.

        Args:
            dict_graph: Graph or adjacency dictionary.
        """
        rows = adjacency(dict_graph)
        # Preserve the original Node-based result for string dictionaries.
        if type(dict_graph) is dict and all(isinstance(v, str) for v in rows):
            self.graph: GraphInput[Any] = DirectedGraph(rows)
            self._rows: dict[Any, list[Any]] = self.graph.adjacency_list
        else:
            self.graph = dict_graph
            self._rows = rows
        self.stack: list[Any] = []
        self._on_stack: set[Any] = set()
        self._indices: dict[Any, int] = {}
        self._lowlinks: dict[Any, int] = {}
        self.sccs: list[list[Any]] = []

        for vertex in self._rows:
            if vertex not in self._indices:
                self._strongconnect(vertex)

    def _strongconnect(self, vertex: Any) -> None:
        """Visit a vertex and emit its component if it is the root."""
        index = len(self._indices)
        self._indices[vertex] = self._lowlinks[vertex] = index
        self.stack.append(vertex)
        self._on_stack.add(vertex)

        for adjacent in self._rows[vertex]:
            if adjacent not in self._indices:
                self._strongconnect(adjacent)
                candidate = self._lowlinks[adjacent]
            elif adjacent in self._on_stack:
                candidate = self._indices[adjacent]
            else:
                continue
            self._lowlinks[vertex] = min(self._lowlinks[vertex], candidate)

        if self._lowlinks[vertex] == index:
            component = []
            while True:
                member = self.stack.pop()
                self._on_stack.remove(member)
                component.append(member)
                if member == vertex:
                    break
            try:
                component = sorted(component)
            except TypeError:
                component.reverse()  # Mixed labels retain DFS discovery order.
            self.sccs.append(component)
