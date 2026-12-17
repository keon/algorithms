"""Invert a binary tree by swapping the children of every node.

Mirroring takes O(n) time. Editing linked nodes needs O(h) stack space for height
h. Copying a container needs O(n) additional space.
"""

from typing import overload

from algorithms.data_structures.tree import TreeInput, TreeNode, to_tree_node


@overload
def reverse(root: TreeNode | None) -> None: ...


@overload
def reverse(root: TreeInput) -> TreeNode | None: ...


def reverse(root: TreeInput) -> TreeNode | None:
    """Mirror a bare TreeNode in place, returning None as before.

    Containers and read-only nodes yield an independent mirrored TreeNode.
    This preserves their search order, balance information and child indices.

    >>> reverse(None)
    """
    start = root if isinstance(root, TreeNode) else to_tree_node(root)
    if start is None:
        return None
    stack = [start]
    while stack:
        node = stack.pop()
        node.left, node.right = node.right, node.left
        if node.left is not None:
            stack.append(node.left)
        if node.right is not None:
            stack.append(node.right)
    return None if start is root else start
