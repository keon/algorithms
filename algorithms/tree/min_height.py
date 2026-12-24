"""
Minimum Depth of Binary Tree

Given a binary tree, find its minimum depth. The minimum depth is the number
of nodes along the shortest path from the root down to the nearest leaf.

Reference: https://en.wikipedia.org/wiki/Binary_tree

Complexity:
    Time:  O(n)
    Space: O(n)
"""

from __future__ import annotations

from typing import Literal, cast, overload

from algorithms.data_structures.tree import BinaryNode, TreeInput, tree_root
from algorithms.data_structures.tree import TreeNode as TreeNode


@overload
def min_depth(self: TreeInput, /) -> int: ...


@overload
def min_depth(*, root: TreeInput) -> int: ...


@overload
def min_depth(self: object, root: TreeInput) -> int: ...


def min_depth(self: object = None, root: TreeInput | Literal[False] = False) -> int:
    """Compute the minimum depth of a binary tree using recursion.

    Args:
        self: Unused parameter (kept for backward compatibility).
        root: The root of the binary tree.

    Returns:
        The minimum depth of the tree.
    """
    node = cast(TreeInput, self) if root is False else root
    return _min_depth(tree_root(node))


def _min_depth(root: BinaryNode | None) -> int:
    if root is None:
        return 0
    if root.left is None:
        return 1 + _min_depth(root.right)
    if root.right is None:
        return 1 + _min_depth(root.left)
    return 1 + min(_min_depth(root.left), _min_depth(root.right))


def min_height(root: TreeInput) -> int:
    """Compute the minimum depth of a binary tree using iterative BFS.

    Args:
        root: The root of the binary tree.

    Returns:
        The minimum depth (number of levels to nearest leaf) of the tree.

    Examples:
        >>> min_height(None)
        0
    """
    root = tree_root(root)
    if root is None:
        return 0
    height = 0
    level: list[BinaryNode] = [root]
    while level:
        height += 1
        new_level: list[BinaryNode] = []
        for node in level:
            if node.left is None and node.right is None:
                return height
            if node.left is not None:
                new_level.append(node.left)
            if node.right is not None:
                new_level.append(node.right)
        level = new_level
    return height
