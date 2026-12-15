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
from collections.abc import Iterable, Mapping
from typing import Any


def dfs_traverse(graph: Mapping[Any, Iterable[Any]], start: Any) -> set[Any]:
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
    visited: set[Any] = set()
    stack = [start]
    while stack:
        node = stack.pop()
        if node not in visited:
            visited.add(node)
            for next_node in graph.get(node, ()):
                if next_node not in visited:
                    stack.append(next_node)
    return visited


def bfs_traverse(graph: Mapping[Any, Iterable[Any]], start: Any) -> set[Any]:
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
    visited: set[Any] = set()
    queue = deque([start])
    while queue:
        node = queue.popleft()
        if node not in visited:
            visited.add(node)
            for next_node in graph.get(node, ()):
                if next_node not in visited:
                    queue.append(next_node)
    return visited


def dfs_traverse_recursive(
    graph: Mapping[Any, Iterable[Any]],
    start: Any,
    visited: set[Any] | None = None,
) -> set[Any]:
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
    if visited is None:
        visited = set()
    visited.add(start)
    for next_node in graph.get(start, ()):
        if next_node not in visited:
            dfs_traverse_recursive(graph, next_node, visited)
    return visited
