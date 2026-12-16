"""
Tarjan's Strongly Connected Components Algorithm

Finds all strongly connected components in a directed graph.

Reference: https://en.wikipedia.org/wiki/Tarjan%27s_strongly_connected_components_algorithm

Complexity:
    Time:  O(V + E)
    Space: O(V)
"""

from __future__ import annotations

from algorithms.data_structures.graph import DirectedGraph, Node


class Tarjan:
    """Find SCCs via Tarjan's algorithm."""

    def __init__(self, dict_graph: dict[str, list[str]]) -> None:
        """Build the graph and compute all SCCs.

        Args:
            dict_graph: Adjacency dict ``{vertex: [neighbours]}``.
        """
        self.graph = DirectedGraph(dict_graph)
        self.stack: list[Node] = []
        self._on_stack: set[Node] = set()
        self._indices: dict[Node, int] = {}
        self._lowlinks: dict[Node, int] = {}
        self.sccs: list[list[Node]] = []
        for vertex in self.graph.nodes:
            if vertex not in self._indices:
                self._strongconnect(vertex)

    def _strongconnect(self, vertex: Node) -> None:
        """Visit a vertex and emit its component if it is the root."""
        index = len(self._indices)
        self._indices[vertex] = self._lowlinks[vertex] = index
        self.stack.append(vertex)
        self._on_stack.add(vertex)

        for adjacent in self.graph.adjacency_list[vertex]:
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
            self.sccs.append(sorted(component))
