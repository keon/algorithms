"""
Subtree Check

Given two binary trees s and t, check whether t is a subtree of s. A subtree
of s is a tree consisting of a node in s and all of its descendants.

Reference: https://en.wikipedia.org/wiki/Binary_tree

Complexity:
    Time:  O(m * n) where m and n are sizes of the two trees
    Space: O(m) due to BFS queue
"""

from __future__ import annotations

import collections

from algorithms.data_structures.tree import BinaryNode, TreeInput, tree_root
from algorithms.data_structures.tree import TreeNode as TreeNode
from algorithms.tree.same_tree import is_same_tree


def is_subtree(big: TreeInput, small: TreeInput) -> bool:
    """Check whether the small tree is a subtree of the big tree.

    Args:
        big: The root of the larger tree.
        small: The root of the potential subtree.

    Returns:
        True if small is a subtree of big, False otherwise.

    Examples:
        >>> from algorithms import TreeNode
        >>> node = TreeNode(1)
        >>> is_subtree(node, node)
        True
    """
    big, small = tree_root(big), tree_root(small)
    if small is None:
        return True
    if big is None:
        return False
    queue: collections.deque[BinaryNode] = collections.deque()
    queue.append(big)
    while queue:
        node = queue.popleft()
        if node.val == small.val and is_same_tree(node, small):
            return True
        if node.left is not None:
            queue.append(node.left)
        if node.right is not None:
            queue.append(node.right)
    return False
