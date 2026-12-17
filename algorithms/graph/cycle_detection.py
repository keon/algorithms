"""
Cycle Detection

Use DFS with three-colour marking for directed graphs and parent tracking
for undirected graphs.

Reference: https://en.wikipedia.org/wiki/Cycle_(graph_theory)

Complexity:
    Time:  O(V + E)
    Space: O(V + E)
"""

from __future__ import annotations

from enum import Enum

from algorithms.data_structures.graph.protocols import V

from ._views import GraphInput, adjacency, neighbors_of


class TraversalState(Enum):
    """Vertex states during DFS traversal."""

    WHITE = 0
    GRAY = 1
    BLACK = 2


def is_in_cycle(
    graph: GraphInput[V],
    traversal_states: dict[V, TraversalState],
    vertex: V,
) -> bool:
    """Return True if *vertex* is part of a cycle.

    Args:
        graph: Adjacency list of a directed graph.
        traversal_states: Current DFS colour for each vertex.
        vertex: Vertex to inspect.

    Returns:
        True if a cycle is detected through *vertex*.
    """
    if traversal_states.get(vertex) == TraversalState.BLACK:
        return False
    if traversal_states.get(vertex) == TraversalState.GRAY:
        return True
    traversal_states[vertex] = TraversalState.GRAY
    for neighbor in neighbors_of(graph)(vertex):
        if is_in_cycle(graph, traversal_states, neighbor):
            return True
    traversal_states[vertex] = TraversalState.BLACK
    return False


def contains_cycle(graph: GraphInput[V]) -> bool:
    """Return True if *graph* contains at least one cycle.

    Args:
        graph: Graph or adjacency mapping. Mappings are directed by default.

    Returns:
        True when a cycle exists.

    Examples:
        >>> contains_cycle({'A': ['B'], 'B': ['A']})
        True
        >>> contains_cycle({'A': ['B'], 'B': []})
        False
    """
    rows = adjacency(graph)
    if not getattr(graph, "directed", True):
        # Skip one reverse edge per tree edge. A second is a parallel cycle.
        visited: set[V] = set()

        def visit(u: V, parent: V | None = None, *, root: bool = False) -> bool:
            visited.add(u)
            skipped = False
            for v in rows[u]:
                if not root and v == parent and not skipped:
                    skipped = True
                elif v in visited or visit(v, u):
                    return True
            return False

        return any(visit(v, root=True) for v in rows if v not in visited)
    traversal_states = {vertex: TraversalState.WHITE for vertex in rows}
    for vertex, state in traversal_states.items():
        if state == TraversalState.WHITE and is_in_cycle(
            rows, traversal_states, vertex
        ):
            return True
    return False
