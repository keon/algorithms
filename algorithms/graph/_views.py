"""Adapt graph protocols and legacy inputs at algorithm boundaries."""

from __future__ import annotations

from collections.abc import Callable, Iterable, Iterator, Mapping
from math import inf
from typing import Any, TypeAlias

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


def capacity_matrix(
    graph: WeightedInput[Any] | list[list[int]],
) -> tuple[list[Any], list[list[int]]]:
    """Flow uses integral capacities. Parallel arcs contribute independently."""
    if isinstance(graph, list):
        return list(range(len(graph))), graph
    labels = vertices_of(graph)
    index = {v: i for i, v in enumerate(labels)}
    matrix = [[0] * len(labels) for _ in labels]
    for u, v, weight in arcs(graph):
        if weight < 0 or (not isinstance(weight, int) and not weight.is_integer()):
            raise ValueError("Capacities must be nonnegative integers")
        matrix[index[u]][index[v]] += int(weight)
    return labels, matrix


def graph_rows(graph: int | GraphInput[Any]) -> dict[Any, list[Any]]:
    """Legacy mutable graph constructors also accept an initial graph."""
    if isinstance(graph, int):
        return {i: [] for i in range(graph)}
    return adjacency(graph)


def undirected_rows(graph: GraphInput[V]) -> dict[V, set[V]]:
    """The underlying undirected graph, ignoring orientation and multiplicity."""
    rows = adjacency(graph)
    result: dict[V, set[V]] = {v: set() for v in rows}
    for source, targets in rows.items():
        for target in targets:
            result[source].add(target)
            result[target].add(source)
    return result
