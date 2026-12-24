"""Edge lists preserve parallel edges and isolated vertices.

Appending an edge takes amortized O(1) time. The first neighbor query after a
change rebuilds an O(V + E) index.
"""

from __future__ import annotations

from collections.abc import Iterable, Iterator

from .conversions import Conversions, check_weight
from .protocols import V


class EdgeList(Conversions[V]):
    """Store each edge once. Build a neighbor index only when needed.

    >>> graph = EdgeList([("a", "b", 0), ("a", "b", 3)])
    >>> graph.to_adjacency_list(parallel="min")["a"]
    {'b': 0}
    """

    def __init__(
        self,
        edges: Iterable[tuple[V, V] | tuple[V, V, float]] = (),
        *,
        vertices: Iterable[V] = (),
        directed: bool = True,
    ) -> None:
        self.directed = directed
        self._vertices = dict.fromkeys(vertices)
        self._edges: list[tuple[V, V, float]] = []
        self._index: dict[V, list[tuple[V, float]]] | None = None
        for edge in edges:
            self.add_edge(*edge)

    def vertices(self) -> Iterator[V]:
        return iter(self._vertices)

    def iter_edges(self) -> Iterator[tuple[V, V, float]]:
        return iter(self._edges)

    def add_vertex(self, vertex: V) -> None:
        self._vertices[vertex] = None

    def add_edge(self, source: V, target: V, weight: float = 1) -> None:
        check_weight(weight)
        self.add_vertex(source)
        self.add_vertex(target)
        self._edges.append((source, target, weight))
        self._index = None

    def weighted_neighbors(self, vertex: V) -> Iterator[tuple[V, float]]:
        if self._index is None:
            self._index = {}
            for source, target, weight in self._edges:
                self._index.setdefault(source, []).append((target, weight))
                if not self.directed and source != target:
                    self._index.setdefault(target, []).append((source, weight))
        return iter(self._index.get(vertex, ()))
