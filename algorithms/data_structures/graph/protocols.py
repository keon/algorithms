"""Read-only graph interfaces. Vertex labels must be hashable."""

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
