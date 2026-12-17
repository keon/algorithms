"""Read-only graph interfaces. Vertex labels must be hashable.

Traversal cost depends on storage. Scanning all vertices and outgoing edges costs
O(V + E) for adjacency lists and O(V^2) for dense matrices.

>>> from algorithms.data_structures import EdgeList
>>> graph = EdgeList([(0, 1, 2)])
>>> isinstance(graph, GraphLike) and isinstance(graph, WeightedGraphLike)
True
"""

from collections.abc import Hashable, Iterable
from typing import Protocol, TypeVar, runtime_checkable

V = TypeVar("V", bound=Hashable)


@runtime_checkable
class GraphLike(Protocol[V]):
    """Include sinks and isolated vertices, even when they have no neighbors."""

    def vertices(self) -> Iterable[V]: ...

    def neighbors(self, vertex: V) -> Iterable[V]: ...


@runtime_checkable
class WeightedGraphLike(GraphLike[V], Protocol[V]):
    """Each outgoing edge supplies its destination and finite weight."""

    def weighted_neighbors(self, vertex: V) -> Iterable[tuple[V, float]]: ...
