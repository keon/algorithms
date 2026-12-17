"""
Pretty Print Tree

Prints a dictionary-based tree structure in a human-readable format showing
keys and their nested elements.

Reference: https://en.wikipedia.org/wiki/Tree_(data_structure)

Complexity:
    Time:  O(n) where n is total number of elements
    Space: O(width) additional space for binary trees
"""

from __future__ import annotations

from collections import deque
from collections.abc import Iterable, Mapping
from typing import TypeVar

from algorithms.data_structures.tree import TreeInput, tree_root

K = TypeVar("K")


def tree_print(tree: Mapping[K, Iterable[object]] | TreeInput) -> list[str]:
    """Format dictionary entries or binary nodes in level order.

    Each top-level key maps to a list of sub-elements. The output
    represents each key followed by its sub-elements joined with arrows.

    Args:
        tree: A dictionary of children or a binary tree.

    Returns:
        A list of formatted strings representing each tree branch.

    Examples:
        >>> tree_print({"a": ["Adam", "Book", 4]})
        ['a -> Adam -> Book -> 4']
    """
    if isinstance(tree, Mapping):
        return [
            " -> ".join(map(str, (key, *children))) for key, children in tree.items()
        ]

    root = tree_root(tree)
    if root is None:
        return []
    lines: list[str] = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        parts = [str(node.val)]
        for child in (node.left, node.right):
            if child is not None:
                parts.append(str(child.val))
                queue.append(child)
        lines.append(" -> ".join(parts))
    return lines
