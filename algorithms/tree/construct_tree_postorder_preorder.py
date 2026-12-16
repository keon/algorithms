"""
Construct Tree from Preorder and Postorder Traversal

Given preorder and postorder traversals of a full binary tree, construct the
tree and return its inorder traversal. A full binary tree has either zero or
two children per node.

Reference: https://en.wikipedia.org/wiki/Binary_tree#Types_of_binary_trees

Complexity:
    Time:  O(n) using a postorder index
    Space: O(n) for the constructed tree
"""

from __future__ import annotations

from algorithms.data_structures.tree import TreeNode
from algorithms.tree.traversal_inorder import inorder


def construct_tree_util(
    pre: list[int], post: list[int], low: int, high: int, size: int
) -> TreeNode | None:
    """Recursively construct a binary tree from preorder and postorder arrays.

    Values must be distinct so each subtree root has a unique postorder
    position. The bounds are inclusive and describe one complete subtree.

    Args:
        pre: The preorder traversal array.
        post: The postorder traversal array.
        low: The lower bound index in the postorder array.
        high: The upper bound index in the postorder array.
        size: The total number of elements.

    Returns:
        The root of the constructed subtree, or None if bounds are invalid.

    Examples:
        >>> construct_tree_util([1, 2, 3], [2, 3, 1], 0, 2, 3) is not None
        True
    """
    if size != len(pre) or size != len(post):
        raise ValueError("Traversal sizes do not match")
    if low < 0 or high >= size or low > high:
        return None
    positions = {value: i for i, value in enumerate(post)}
    if len(positions) != size or set(pre) != positions.keys():
        raise ValueError("Expected the same distinct keys in both traversals")

    def build(start: int, first: int, last: int) -> TreeNode:
        if start + last - first >= size or pre[start] != post[last]:
            raise ValueError("Inconsistent traversal roots")
        node = TreeNode(pre[start])
        if first == last:
            return node
        split = positions[pre[start + 1]]
        # The final element is the parent. Both children must be nonempty.
        if not first <= split < last - 1:
            raise ValueError("Expected a full binary tree")
        node.left = build(start + 1, first, split)
        node.right = build(start + 2 + split - first, split + 1, last - 1)
        return node

    return build(pre.index(post[high]), low, high)


def construct_tree(pre: list[int], post: list[int], size: int) -> list[int]:
    """Construct a full binary tree and return its inorder traversal.

    Args:
        pre: The preorder traversal array.
        post: The postorder traversal array.
        size: The number of elements.

    Returns:
        A list of values representing the inorder traversal of the
        constructed tree.

    Examples:
        >>> construct_tree([1, 2, 4, 5, 3, 6, 7], [4, 5, 2, 6, 7, 3, 1], 7)
        [4, 2, 5, 1, 6, 3, 7]
    """
    root = construct_tree_util(pre, post, 0, size - 1, size)
    return inorder(root)
