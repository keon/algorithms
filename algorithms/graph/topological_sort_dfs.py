"""
Topological Sort

Topological sort produces a linear ordering of vertices in a directed
acyclic graph (DAG) such that for every directed edge (u, v), vertex u
depends on v. Both DFS implementations list dependencies first.

Reference: https://en.wikipedia.org/wiki/Topological_sorting

Complexity:
    Time:  O(V + E)
    Space: O(V + E)
"""

from __future__ import annotations

from algorithms.data_structures.graph.protocols import V

from ._views import GraphInput, adjacency

_GRAY, _BLACK = 0, 1


def top_sort_recursive(graph: GraphInput[V]) -> list[V]:
    """Return a topological ordering of *graph* using recursive DFS.

    Args:
        graph: Adjacency-list representation of a directed graph.

    Returns:
        A list of vertices in topological order.

    Raises:
        ValueError: If the graph contains a cycle.

    Examples:
        >>> top_sort_recursive({'a': ['b'], 'b': []})
        ['b', 'a']
    """
    order: list[V] = []
    rows = adjacency(graph)
    state: dict[V, int] = {}

    def _dfs(node: V) -> None:
        state[node] = _GRAY
        for neighbour in rows[node]:
            neighbour_state = state.get(neighbour)
            if neighbour_state == _GRAY:
                raise ValueError("cycle")
            if neighbour_state == _BLACK:
                continue
            _dfs(neighbour)
        order.append(node)
        state[node] = _BLACK

    for root in rows:
        if root not in state:
            _dfs(root)
    return order


def top_sort(graph: GraphInput[V]) -> list[V]:
    """Return a topological ordering of *graph* using an iterative approach.

    Args:
        graph: Adjacency-list representation of a directed graph.

    Returns:
        A list of vertices in topological order.

    Raises:
        ValueError: If the graph contains a cycle.

    Examples:
        >>> top_sort({'a': ['b'], 'b': []})
        ['b', 'a']
    """
    order: list[V] = []
    rows = adjacency(graph)
    state: dict[V, int] = {}

    for root in rows:
        if root in state:
            continue
        state[root] = _GRAY
        stack = [(root, iter(rows[root]))]
        while stack:
            node, children = stack[-1]
            try:
                child = next(children)
            except StopIteration:
                stack.pop()
                order.append(node)
                state[node] = _BLACK
                continue
            if state.get(child) == _GRAY:
                raise ValueError("cycle")
            if child not in state:
                state[child] = _GRAY
                stack.append((child, iter(rows[child])))
    return order
