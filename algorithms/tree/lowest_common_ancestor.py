"""
Lowest Common Ancestor

Given a binary tree, find the lowest common ancestor (LCA) of two given nodes.
The LCA is the lowest node that has both nodes as descendants (a node can be a
descendant of itself).

Reference: https://en.wikipedia.org/wiki/Lowest_common_ancestor

Complexity:
    Time:  O(n)
    Space: O(n) due to recursion stack
"""

from __future__ import annotations

from typing import overload

from algorithms.data_structures.tree import BinaryNode, TreeInput, tree_root
from algorithms.data_structures.tree import TreeNode as TreeNode


@overload
def lca(root: TreeNode | None, p: BinaryNode, q: BinaryNode) -> TreeNode | None: ...


@overload
def lca(root: TreeInput, p: BinaryNode, q: BinaryNode) -> BinaryNode | None: ...


def lca(root: TreeInput, p: BinaryNode, q: BinaryNode) -> BinaryNode | None:
    """Find the lowest common ancestor of two nodes in a binary tree.

    Args:
        root: The root of the binary tree.
        p: The first target node.
        q: The second target node.

    Returns:
        The lowest common ancestor node, or None if not found.

    Examples:
        >>> from algorithms import TreeNode
        >>> node = TreeNode(1)
        >>> lca(node, node, node).val
        1
    """

    def visit(node: BinaryNode | None) -> tuple[BinaryNode | None, int]:
        if node is None:
            return None, 0
        left, left_count = visit(node.left)
        if left is not None:
            return left, 2
        right, right_count = visit(node.right)
        if right is not None:
            return right, 2
        # Count both targets if p and q refer to the same node.
        count = left_count + right_count + (node is p) + (node is q)
        return (node if count == 2 else None), count

    return visit(tree_root(root))[0]
