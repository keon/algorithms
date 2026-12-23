"""Adapt graph protocols and legacy inputs at algorithm boundaries."""

from __future__ import annotations

from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from math import inf
from typing import Generic, TypeAlias, cast, overload

from algorithms.data_structures._ordering import Comparable
from algorithms.data_structures.graph import EdgeList, GraphLike, WeightedGraphLike
from algorithms.data_structures.graph.protocols import V

GraphInput: TypeAlias = GraphLike[V] | Mapping[V, Iterable[V]]
WeightedInput: TypeAlias = WeightedGraphLike[V] | Mapping[V, Mapping[V, float]]


def neighbors_of(graph: GraphInput[V]) -> Callable[[V], Iterable[V]]:
    if isinstance(graph, GraphLike):
        return graph.neighbors
    return lambda vertex: graph.get(vertex, ())


def weights_of(graph: WeightedInput[V]) -> Callable[[V], Iterable[tuple[V, float]]]:
    if isinstance(graph, WeightedGraphLike):
        return graph.weighted_neighbors
    return lambda vertex: graph.get(vertex, {}).items()


def adjacency(graph: GraphInput[V]) -> dict[V, list[V]]:
    """Materialize once for algorithms needing all rows or repeated passes."""
    vertices = graph.vertices() if isinstance(graph, GraphLike) else graph.keys()
    neighbors = neighbors_of(graph)
    rows = {u: list(neighbors(u)) for u in vertices}
    for row in list(rows.values()):
        for v in row:
            rows.setdefault(v, [])
    return rows


def indexed(graph: GraphInput[V]) -> tuple[list[V], list[list[int]]]:
    rows = adjacency(graph)
    positions = {v: i for i, v in enumerate(rows)}
    return list(rows), [[positions[v] for v in row] for row in rows.values()]


def vertices_of(graph: WeightedInput[V]) -> list[V]:
    if isinstance(graph, WeightedGraphLike):
        return list(graph.vertices())
    vertices = dict.fromkeys(graph)
    for row in graph.values():
        vertices.update(dict.fromkeys(row))
    return list(vertices)


def arcs(graph: WeightedInput[V]) -> Iterator[tuple[V, V, float]]:
    """Visit both orientations of undirected edges, once for a self-loop."""
    if isinstance(graph, EdgeList):
        for u, v, weight in graph.iter_edges():
            yield u, v, weight
            if not graph.directed and u != v:
                yield v, u, weight
        return
    neighbors = weights_of(graph)
    for u in vertices_of(graph):
        for v, weight in neighbors(u):
            yield u, v, weight


def distance_matrix(graph: WeightedInput[V]) -> tuple[list[V], list[list[float]]]:
    """Minimum parallel weight, zero-length paths and infinity for missing edges."""
    labels = vertices_of(graph)
    index = {v: i for i, v in enumerate(labels)}
    matrix = [[inf] * len(labels) for _ in labels]
    for i in range(len(labels)):
        matrix[i][i] = 0
    for u, v, weight in arcs(graph):
        i, j = index[u], index[v]
        matrix[i][j] = min(matrix[i][j], weight)
    return labels, matrix


@overload
def capacity_matrix(graph: list[list[int]]) -> tuple[list[int], list[list[int]]]: ...


@overload
def capacity_matrix(graph: WeightedInput[V]) -> tuple[list[V], list[list[int]]]: ...


def capacity_matrix(
    graph: WeightedInput[V] | list[list[int]],
) -> tuple[list[V] | list[int], list[list[int]]]:
    """Flow uses integral capacities. Parallel arcs contribute independently."""
    if isinstance(graph, list):
        if any(len(row) != len(graph) for row in graph):
            raise ValueError("Expected a square capacity matrix")
        if any(not isinstance(c, int) or c < 0 for row in graph for c in row):
            raise ValueError("Capacities must be nonnegative integers")
        return list(range(len(graph))), graph
    labels = vertices_of(graph)
    index = {v: i for i, v in enumerate(labels)}
    matrix = [[0] * len(labels) for _ in labels]
    for u, v, weight in arcs(graph):
        if weight < 0 or (not isinstance(weight, int) and not weight.is_integer()):
            raise ValueError("Capacities must be nonnegative integers")
        matrix[index[u]][index[v]] += int(weight)
    return labels, matrix


class Omitted:
    """Distinguish an omitted endpoint from a vertex labelled None."""


OMITTED = Omitted()


def flow_endpoints(
    labels: Sequence[V], source: V | None | Omitted, sink: V | None | Omitted
) -> tuple[int, int]:
    """Default to the first and last vertices for unspecified endpoints."""

    def index(vertex: V | None | Omitted, default: int) -> int:
        # Explicit None selects the default only when it is not a label.
        if isinstance(vertex, Omitted) or (vertex is None and None not in labels):
            return default
        return labels.index(vertex)

    return index(source, 0), index(sink, len(labels) - 1)


class MutableGraph(Generic[V]):
    """Shared adjacency storage for the legacy directed graph wrappers."""

    def __init__(self, graph: int | GraphInput[V]) -> None:
        # Each public count constructor specializes its graph to integer labels.
        if isinstance(graph, int):
            self.graph = cast(dict[V, list[V]], {i: [] for i in range(graph)})
        else:
            self.graph = adjacency(graph)
        self.vertex_count = len(self.graph)

    def add_edge(self, source: V, target: V) -> None:
        self.graph.setdefault(source, []).append(target)
        self.graph.setdefault(target, [])
        self.vertex_count = len(self.graph)


def sorted_labels(labels: Iterable[V]) -> list[V]:
    """Try natural order. Callers handle TypeError for unordered or mixed labels."""
    return sorted(labels, key=lambda label: cast(Comparable, label))


def undirected_rows(graph: GraphInput[V]) -> dict[V, set[V]]:
    """The underlying undirected graph, ignoring orientation and multiplicity."""
    rows = adjacency(graph)
    result: dict[V, set[V]] = {v: set() for v in rows}
    for source, targets in rows.items():
        for target in targets:
            result[source].add(target)
            result[target].add(source)
    return result
