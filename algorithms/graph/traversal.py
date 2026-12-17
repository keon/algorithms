"""
Graph Traversal Algorithms

Provides DFS and BFS traversal of a graph represented as an adjacency
dictionary.

Complexity:
    Time:  O(V + E)
    Space: O(V)
"""

from __future__ import annotations

from collections import deque

from algorithms.data_structures.graph.protocols import V

from ._views import GraphInput, neighbors_of


def dfs_traverse(graph: GraphInput[V], start: V) -> set[V]:
    """Traverse the graph from *start* using iterative DFS.

    Args:
        graph: Graph or mapping from vertices to iterable neighbors.
        start: Starting node.

    Returns:
        Set of visited nodes.

    Examples:
        >>> sorted(dfs_traverse({'a': ['b'], 'b': []}, 'a'))
        ['a', 'b']
    """
    neighbors = neighbors_of(graph)
    visited: set[V] = set()
    stack = [start]
    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            for next_node in neighbors(node):
                if next_node not in visited:
                    stack.append(next_node)
    return visited


def bfs_traverse(graph: GraphInput[V], start: V) -> set[V]:
    """Traverse the graph from *start* using BFS.

    Args:
        graph: Graph or mapping from vertices to iterable neighbors.
        start: Starting node.

    Returns:
        Set of visited nodes.

    Examples:
        >>> sorted(bfs_traverse({'a': ['b'], 'b': []}, 'a'))
        ['a', 'b']
    """
    neighbors = neighbors_of(graph)
    visited: set[V] = set()
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.add(node)
            for next_node in neighbors(node):
                if next_node not in visited:
                    queue.append(next_node)
    return visited


def dfs_traverse_recursive(
    graph: GraphInput[V],
    start: V,
    visited: set[V] | None = None,
) -> set[V]:
    """Traverse the graph from *start* using recursive DFS.

    Args:
        graph: Graph or mapping from vertices to iterable neighbors.
        start: Starting node.
        visited: Already-visited set (internal use).

    Returns:
        Set of visited nodes.

    Examples:
        >>> sorted(dfs_traverse_recursive({'a': ['b'], 'b': []}, 'a'))
        ['a', 'b']
    """
    reached = set() if visited is None else visited
    neighbors = neighbors_of(graph)

    def visit(node: V) -> None:
        reached.add(node)
        for neighbor in neighbors(node):
            if neighbor not in reached:
                visit(neighbor)

    visit(start)
    return reached
