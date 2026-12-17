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

from collections.abc import Hashable, Iterable
from typing import Generic, TypeGuard, TypeVar, cast, overload

from algorithms.data_structures.graph import DirectedGraph, Node
from algorithms.data_structures.graph.protocols import V

from ._views import GraphInput, adjacency, sorted_labels

_W = TypeVar("_W", bound=Hashable)
_Row = TypeVar("_Row", bound=Iterable[str])


def _string_rows(rows: dict[V, list[V]]) -> TypeGuard[dict[str, list[str]]]:
    # adjacency() includes sink-only vertices, so every neighbor is also a key.
    return all(isinstance(vertex, str) for vertex in rows)


class Tarjan(Generic[V]):
    """Find SCCs via Tarjan's algorithm.

    Plain dictionaries of strings retain the original Node-based result.
    Graph representations and other mappings preserve their vertex labels.
    """

    @overload
    def __init__(self: Tarjan[Node], dict_graph: dict[str, _Row]) -> None: ...

    @overload
    def __init__(self, dict_graph: GraphInput[V]) -> None: ...

    def __init__(self, dict_graph: GraphInput[_W]) -> None:
        """Build the graph and compute all SCCs.

        Args:
            dict_graph: Graph or adjacency dictionary.
        """
        rows = adjacency(dict_graph)
        self.graph: GraphInput[V] | DirectedGraph
        self._rows: dict[V, list[V]]
        # Each branch selects the label type in the corresponding overload.
        if type(dict_graph) is dict and _string_rows(rows):
            self.graph = DirectedGraph(rows)
            self._rows = cast(dict[V, list[V]], self.graph.adjacency_list)
        else:
            self.graph = cast(GraphInput[V], dict_graph)
            self._rows = cast(dict[V, list[V]], rows)
        self.stack: list[V] = []
        self._on_stack: set[V] = set()
        self._indices: dict[V, int] = {}
        self._lowlinks: dict[V, int] = {}
        self.sccs: list[list[V]] = []

        for vertex in self._rows:
            if vertex not in self._indices:
                self._strongconnect(vertex)

    def _strongconnect(self, vertex: V) -> None:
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
                component = sorted_labels(component)
            except TypeError:
                component.reverse()  # Mixed labels retain DFS discovery order.
            self.sccs.append(component)
