"""
Dijkstra's Single-Source Shortest-Path Algorithm

Finds shortest distances from a source vertex to every other vertex in a
graph with non-negative edge weights.

Reference: https://en.wikipedia.org/wiki/Dijkstra%27s_algorithm

Complexity:
    Time:  O(V^2)  (adjacency-matrix representation)
    Space: O(V^2) including the stored matrix
"""

from __future__ import annotations

from typing import Generic, cast, overload

from algorithms.data_structures.graph.protocols import V

from ._views import WeightedInput, distance_matrix


class Dijkstra(Generic[V]):
    """Dense Dijkstra. Output follows the order of the vertices attribute.

    Dijkstra(n) retains the legacy zero-as-absent matrix convention.
    Dijkstra(graph) accepts zero-weight edges and arbitrary labels.
    """

    @overload
    def __init__(self: Dijkstra[int], vertex_count: int) -> None: ...

    @overload
    def __init__(self, vertex_count: WeightedInput[V]) -> None: ...

    def __init__(self, vertex_count: int | WeightedInput[V]) -> None:
        self.vertices: list[V]
        self.graph: list[list[float]]
        self._legacy = isinstance(vertex_count, int)
        if isinstance(vertex_count, int):
            self.vertices = cast(list[V], list(range(vertex_count)))
            self.graph = [[0] * vertex_count for _ in self.vertices]
        else:
            self.vertices, self.graph = distance_matrix(vertex_count)
        self.vertex_count = len(self.vertices)

    def min_distance(self, dist: list[float], min_dist_set: list[bool]) -> int:
        """Return the unvisited vertex with the smallest distance.

        Args:
            dist: Current shortest distances.
            min_dist_set: Flags indicating already-processed vertices.

        Returns:
            Index of the closest unvisited vertex.
        """
        min_dist = float("inf")
        min_index = 0
        for target in range(self.vertex_count):
            if min_dist_set[target]:
                continue
            if dist[target] < min_dist:
                min_dist = dist[target]
                min_index = target
        return min_index

    def dijkstra(self, src: V) -> list[float]:
        """Compute shortest distances from *src* to all other vertices.

        Args:
            src: Source label, or index for a legacy matrix.

        Returns:
            List of shortest distances indexed by vertex.

        Examples:
            >>> g = Dijkstra(3)
            >>> g.graph = [[0, 1, 4], [1, 0, 2], [4, 2, 0]]
            >>> g.dijkstra(0)
            [0, 1, 3]
        """
        dist: list[float] = [float("inf")] * self.vertex_count
        if any(w < 0 for row in self.graph for w in row):
            raise ValueError("Dijkstra requires nonnegative weights")
        dist[self.vertices.index(src)] = 0
        min_dist_set = [False] * self.vertex_count

        for _ in range(self.vertex_count):
            source = self.min_distance(dist, min_dist_set)
            min_dist_set[source] = True

            for target in range(self.vertex_count):
                if min_dist_set[target] or (
                    self._legacy and self.graph[source][target] == 0
                ):
                    continue
                if dist[target] > dist[source] + self.graph[source][target]:
                    dist[target] = dist[source] + self.graph[source][target]

        return dist
