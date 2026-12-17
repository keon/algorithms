"""Dictionary-backed adjacency lists for sparse graphs.

Storage takes O(V + E) space. Adding an edge takes O(1) expected time. Scanning a
row costs O(1 + d) for d outgoing neighbors.
"""

from __future__ import annotations

from collections.abc import Iterable, Iterator, Mapping
from dataclasses import dataclass, field

from .conversions import Conversions, check_weight
from .protocols import V


@dataclass
class Graph(Conversions[V], Mapping[V, dict[V, float]]):
    """Weighted adjacency mapping. Repeated insertions replace the weight.

    >>> g = Graph.unweighted({"a": ["b", "c"], "b": ["c"]})
    >>> g["a"]
    {'b': 1, 'c': 1}
    >>> g.add_edge("b", "c", 0)
    >>> list(g.weighted_neighbors("b"))
    [('c', 0)]
    """

    adj: dict[V, dict[V, float]] = field(default_factory=dict)
    directed: bool = True

    def __post_init__(self) -> None:
        # Copy before filling in sink-only vertices and reverse edges.
        self.adj = {v: dict(row) for v, row in self.adj.items()}
        for u, row in list(self.adj.items()):
            for v, weight in row.items():
                if not self.directed and self.adj.get(v, {}).get(u, weight) != weight:
                    raise ValueError("Conflicting weights for an undirected edge")
                self.add_edge(u, v, weight)

    def __getitem__(self, node: V) -> dict[V, float]:
        return self.adj[node]

    def __iter__(self) -> Iterator[V]:
        return iter(self.adj)

    def __len__(self) -> int:
        return len(self.adj)

    @classmethod
    def unweighted(
        cls, adj: Mapping[V, Iterable[V]], directed: bool = True
    ) -> Graph[V]:
        """Build a graph with unit edge weights."""
        return cls({v: dict.fromkeys(row, 1) for v, row in adj.items()}, directed)

    def add_vertex(self, vertex: V) -> None:
        self.adj.setdefault(vertex, {})

    def add_edge(self, source: V, target: V, weight: float = 1) -> None:
        """Insert an edge, adding its reverse in undirected graphs."""
        check_weight(weight)
        self.adj.setdefault(source, {})[target] = weight
        self.add_vertex(target)
        if not self.directed:
            self.adj[target][source] = weight

    def vertices(self) -> Iterator[V]:
        # Older callers can still modify .adj directly or load an older pickle.
        # Such mappings may contain vertices only as edge destinations.
        yield from self.adj
        sinks: set[V] = set()
        for row in self.adj.values():
            for v in row:
                if v not in self.adj and v not in sinks:
                    sinks.add(v)
                    yield v

    def nodes(self) -> set[V]:
        return set(self.vertices())

    def weighted_neighbors(self, vertex: V) -> Iterable[tuple[V, float]]:
        return self.adj.get(vertex, {}).items()


AdjacencyList = Graph
