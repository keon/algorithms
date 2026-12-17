"""
Maximum Depth of Binary Tree

Given a binary tree, find its maximum depth. The maximum depth is the number
of nodes along the longest path from the root down to the farthest leaf.

Reference: https://en.wikipedia.org/wiki/Binary_tree

Complexity:
    Time:  O(n)
    Space: O(n)
"""

from __future__ import annotations

from collections import deque

from algorithms.data_structures.tree import BinaryNode, TreeInput, tree_root
from algorithms.data_structures.tree import TreeNode as TreeNode


def max_height(root: TreeInput) -> int:
    """Compute the maximum depth of a binary tree using iterative BFS.

    Args:
        root: The root of the binary tree.

    Returns:
        The maximum depth (number of levels) of the tree.

    Examples:
        >>> max_height(None)
        0
    """
    root = tree_root(root)
    if root is None:
        return 0
    height = 0
    queue: deque[BinaryNode] = deque([root])
    while queue:
        height += 1
        level: deque[BinaryNode] = deque()
        while queue:
            node = queue.popleft()
            if node.left is not None:
                level.append(node.left)
            if node.right is not None:
                level.append(node.right)
        queue = level
    return height
