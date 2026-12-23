"""
Find All Cliques (Bron-Kerbosch)

Finds every maximal clique in an undirected graph.

Reference: Bron, Coen; Kerbosch, Joep (1973), "Algorithm 457: finding all
    cliques of an undirected graph", Communications of the ACM.

Complexity:
    Time:  O(V * 2^V) worst case without pivoting, plus sorting results
    Space: O(V^2) for adjacency and recursion, plus the output
"""

from __future__ import annotations

from algorithms.data_structures.graph.protocols import V

from ._views import GraphInput, sorted_labels, undirected_rows


def find_all_cliques(edges: GraphInput[V]) -> list[list[V]]:
    """Return all maximal cliques in the graph.

    Args:
        edges: Adjacency sets keyed by vertex label.

    Returns:
        A list of cliques, where each clique is a list of vertex labels.

    Examples:
        >>> find_all_cliques({'0': {'1'}, '1': {'0'}})
        [['0', '1']]
    """
    rows = undirected_rows(edges)
    clique: list[V] = []
    solutions: list[list[V]] = []

    def expand(candidates: set[V], excluded: set[V]) -> None:
        if not candidates and not excluded:
            solutions.append(clique.copy())
            return
        while candidates:
            vertex = candidates.pop()
            clique.append(vertex)
            expand(candidates & rows[vertex], excluded & rows[vertex])
            excluded.add(clique.pop())

    expand(set(rows), set())
    try:
        labels = sorted_labels(rows)
    except TypeError:
        labels = list(rows)
    rank = {label: i for i, label in enumerate(labels)}
    for solution in solutions:
        solution.sort(key=rank.__getitem__)
    return sorted(solutions, key=lambda row: [rank[v] for v in row])
