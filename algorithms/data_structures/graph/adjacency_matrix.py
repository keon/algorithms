"""Dense adjacency matrix with explicit labels and infinity for missing edges.

The matrix takes O(V^2) space. For existing vertices, accessing one cell takes
O(1) expected time and scanning a row takes O(V) time.
"""

from __future__ import annotations

from collections.abc import Iterable, Iterator, Sequence
from math import inf

from .conversions import Conversions, check_weight
from .protocols import V


class AdjacencyMatrix(Conversions[V]):
    """Rows and columns share vertex order. A zero is always a real edge.

    >>> graph = AdjacencyMatrix(["a", "b"])
    >>> graph.add_edge("a", "b", 0)
    >>> graph.matrix
    [[inf, 0], [inf, inf]]
    """

    def __init__(self, vertices: Iterable[V] = (), directed: bool = True) -> None:
        self.directed = directed
        self._index: dict[V, int] = {}
        self.matrix: list[list[float]] = []
        for vertex in vertices:
            self.add_vertex(vertex)

    @classmethod
    def from_matrix(
        cls,
        matrix: Sequence[Sequence[float]],
        *,
        vertices: Iterable[V],
        directed: bool = True,
        missing: float = inf,
    ) -> AdjacencyMatrix[V]:
        """Import labeled rows. Set missing=0 only for legacy zero-filled input."""
        result = cls(vertices, directed)
        labels = list(result.vertices())
        if len(labels) != len(matrix) or any(len(row) != len(labels) for row in matrix):
            raise ValueError("Expected a square matrix matching the vertex labels")
        for i, row in enumerate(matrix):
            for j, weight in enumerate(row):
                if not directed and matrix[j][i] != weight:
                    raise ValueError("Undirected matrices must be symmetric")
                if weight != missing:
                    result.add_edge(labels[i], labels[j], weight)
        return result

    def vertices(self) -> Iterator[V]:
        return iter(self._index)

    def add_vertex(self, vertex: V) -> None:
        if vertex not in self._index:
            self._index[vertex] = len(self._index)
            for row in self.matrix:
                row.append(inf)
            self.matrix.append([inf] * len(self._index))

    def add_edge(self, source: V, target: V, weight: float = 1) -> None:
        check_weight(weight)
        self.add_vertex(source)
        self.add_vertex(target)
        i, j = self._index[source], self._index[target]
        self.matrix[i][j] = weight
        if not self.directed:
            self.matrix[j][i] = weight

    def weighted_neighbors(self, vertex: V) -> Iterator[tuple[V, float]]:
        if vertex in self._index:
            row = self.matrix[self._index[vertex]]
            for target, j in self._index.items():
                if row[j] != inf:
                    yield target, row[j]
