"""Explicit conversions preserve vertex order and reject implicit edge loss.

Reading a list or edge representation takes O(V + E) expected time. Reading or
building a dense matrix also requires O(V^2) cell visits.

>>> from algorithms.data_structures import EdgeList
>>> graph = EdgeList([("a", "b", 2), ("a", "b", 3)])
>>> graph.to_adjacency_list(parallel="sum")["a"]
{'b': 5}
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from collections.abc import Iterable, Iterator
from math import isfinite
from typing import TYPE_CHECKING, Generic, Literal

from .protocols import V

if TYPE_CHECKING:
    from .adjacency_list import Graph
    from .adjacency_matrix import AdjacencyMatrix
    from .edge_list import EdgeList

ParallelPolicy = Literal["error", "min", "max", "sum"]


def check_weight(weight: float) -> None:
    if not isinstance(weight, int) and not isfinite(weight):
        raise ValueError("Edge weights must be finite")


class Conversions(ABC, Generic[V]):
    """Shared conversions for the built-in graph representations."""

    directed: bool

    @abstractmethod
    def vertices(self) -> Iterable[V]: ...

    @abstractmethod
    def weighted_neighbors(self, vertex: V) -> Iterable[tuple[V, float]]: ...

    def neighbors(self, vertex: V) -> Iterator[V]:
        for neighbor, _ in self.weighted_neighbors(vertex):
            yield neighbor

    def iter_edges(self) -> Iterator[tuple[V, V, float]]:
        """Yield each edge once, including loops and parallel edges."""
        visited: set[V] = set()
        for source in self.vertices():
            for target, weight in self.weighted_neighbors(source):
                if self.directed or target not in visited:
                    yield source, target, weight
            visited.add(source)

    def to_edge_list(self) -> EdgeList[V]:
        from .edge_list import EdgeList

        return EdgeList(
            self.iter_edges(), vertices=self.vertices(), directed=self.directed
        )

    def _simple_edges(self, parallel: ParallelPolicy) -> Iterator[tuple[V, V, float]]:
        if parallel not in ("min", "max", "sum", "error"):
            raise ValueError("Unknown parallel-edge policy")
        weights: dict[tuple[V, V], float] = {}
        for u, v, weight in self.iter_edges():
            if not self.directed and (v, u) in weights:
                u, v = v, u
            if (u, v) in weights:
                previous = weights[u, v]
                if parallel == "error":
                    raise ValueError(
                        "Parallel edges require parallel='min', 'max' or 'sum'"
                    )
                if parallel == "min":
                    weight = min(previous, weight)
                elif parallel == "max":
                    weight = max(previous, weight)
                else:
                    weight += previous
            weights[u, v] = weight
        for (u, v), weight in weights.items():
            yield u, v, weight

    def to_adjacency_list(self, *, parallel: ParallelPolicy = "error") -> Graph[V]:
        from .adjacency_list import Graph

        graph: Graph[V] = Graph(directed=self.directed)
        for vertex in self.vertices():
            graph.add_vertex(vertex)
        for source, target, weight in self._simple_edges(parallel):
            graph.add_edge(source, target, weight)
        return graph

    def to_adjacency_matrix(
        self, *, parallel: ParallelPolicy = "error"
    ) -> AdjacencyMatrix[V]:
        from .adjacency_matrix import AdjacencyMatrix

        matrix = AdjacencyMatrix(self.vertices(), directed=self.directed)
        for source, target, weight in self._simple_edges(parallel):
            matrix.add_edge(source, target, weight)
        return matrix
