"""Edmonds' blossom algorithm for maximum cardinality matching in O(V^3)."""

from __future__ import annotations

from collections import deque
from collections.abc import Iterator
from typing import overload

from algorithms.data_structures.graph.protocols import V

from ._views import GraphInput, indexed


@overload
def max_matching(n: int, edges: list[tuple[int, int]]) -> list[tuple[int, int]]: ...


@overload
def max_matching(n: GraphInput[V], edges: None = None) -> list[tuple[V, V]]: ...


def max_matching(
    n: int | GraphInput[V], edges: list[tuple[int, int]] | None = None
) -> list[tuple[int, int]] | list[tuple[V, V]]:
    """Find a maximum matching in the underlying undirected graph.

    Pass a graph, or a vertex count and pairs of integer endpoints.
    Self-loops are ignored. The returned pairs use the original labels.

    >>> max_matching(4, [(0, 1), (1, 2), (2, 3)])
    [(0, 1), (2, 3)]
    """
    if isinstance(n, int):
        if edges is None:
            raise TypeError("Pass edges with the vertex count")
        return _matching(list(range(n)), edges)
    if edges is not None:
        raise TypeError("Pass a graph on its own")
    labels, rows = indexed(n)
    return _matching(labels, [(u, v) for u, row in enumerate(rows) for v in row])


def _matching(labels: list[V], edges: list[tuple[int, int]]) -> list[tuple[V, V]]:
    n = len(labels)
    adj: list[list[int]] = [[] for _ in labels]
    for u, v in edges:
        if u != v:
            adj[u].append(v)
            adj[v].append(u)

    match = [-1] * n
    for root in range(n):
        if match[root] == -1:
            _augment_from(root, adj, match)
    return [(labels[u], labels[v]) for u, v in enumerate(match) if u < v]


def _augment_from(root: int, adj: list[list[int]], match: list[int]) -> None:
    """Grow an alternating tree, contracting odd cycles during the search."""
    n = len(adj)
    parent = [-1] * n
    base = list(range(n))
    queue = deque([root])
    outer = {root}

    def ancestors(vertex: int) -> Iterator[int]:
        while True:
            vertex = base[vertex]
            yield vertex
            if match[vertex] == -1:
                return
            vertex = parent[match[vertex]]

    def contract(u: int, v: int) -> None:
        # The two branches meet at the base of the odd cycle.
        branch = set(ancestors(u))
        common = next(a for a in ancestors(v) if a in branch)
        cycle: set[int] = set()
        for vertex, child in ((u, v), (v, u)):
            while base[vertex] != common:
                partner = match[vertex]
                cycle.update((base[vertex], base[partner]))
                parent[vertex] = child
                vertex, child = parent[partner], partner
        for i in range(n):
            if base[i] in cycle:
                base[i] = common
                if i not in outer:
                    outer.add(i)
                    queue.append(i)

    while queue:
        u = queue.popleft()
        for v in adj[u]:
            if base[u] == base[v] or match[u] == v:
                continue
            if v in outer:
                contract(u, v)
            elif parent[v] == -1:
                parent[v] = u
                if match[v] == -1:
                    # Flip every edge along the augmenting path.
                    while v != -1:
                        p = parent[v]
                        previous = match[p]
                        match[v], match[p] = p, v
                        v = previous
                    return
                outer.add(match[v])
                queue.append(match[v])
