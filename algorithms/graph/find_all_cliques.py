"""
Find All Cliques (Bron-Kerbosch)

Finds every maximal clique in an undirected graph.

Reference: Bron, Coen; Kerbosch, Joep (1973), "Algorithm 457: finding all
    cliques of an undirected graph", Communications of the ACM.

Complexity:
    Time:  O(3^(V/3)) worst case
    Space: O(V)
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
    compsub: list[V] = []
    solutions: list[list[V]] = []

    def _expand_clique(candidates: set[V], nays: set[V]) -> None:
        if not candidates and not nays:
            solutions.append(compsub.copy())
        else:
            for selected in candidates.copy():
                candidates.remove(selected)
                candidates_temp = _get_connected(selected, candidates)
                nays_temp = _get_connected(selected, nays)
                compsub.append(selected)
                _expand_clique(candidates_temp, nays_temp)
                nays.add(compsub.pop())

    def _get_connected(vertex: V, old_set: set[V]) -> set[V]:
        new_set: set[V] = set()
        for neighbor in rows[vertex]:
            if neighbor in old_set:
                new_set.add(neighbor)
        return new_set

    possibles = set(rows)
    _expand_clique(possibles, set())
    try:
        labels = sorted_labels(rows)
    except TypeError:
        labels = list(rows)
    rank = {label: i for i, label in enumerate(labels)}
    for clique in solutions:
        clique.sort(key=rank.__getitem__)
    return sorted(solutions, key=lambda row: [rank[v] for v in row])
