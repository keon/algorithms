"""
Longest Consecutive Sequence in Binary Tree

Given a binary tree, find the length of the longest consecutive sequence path
from parent to child (values increasing by one).

Reference: https://en.wikipedia.org/wiki/Binary_tree

Complexity:
    Time:  O(n)
    Space: O(n) due to recursion stack
"""

from __future__ import annotations

from algorithms.data_structures.tree import BinaryNode, TreeInput, tree_root
from algorithms.data_structures.tree import TreeNode as TreeNode


def longest_consecutive(root: TreeInput) -> int:
    """Find the length of the longest parent-to-child consecutive sequence.

    Args:
        root: The root of the binary tree.

    Returns:
        The length of the longest consecutive sequence path.

    Examples:
        >>> longest_consecutive(None)
        0
    """
    root = tree_root(root)
    if root is None:
        return 0
    return _dfs(root, 0, root.val)


def _dfs(root: BinaryNode | None, current: int, target: int) -> int:
    """Return the longest run seen at this node or below it."""
    if root is None:
        return 0
    current = current + 1 if root.val == target else 1
    return max(
        current,
        _dfs(root.left, current, root.val + 1),
        _dfs(root.right, current, root.val + 1),
    )
