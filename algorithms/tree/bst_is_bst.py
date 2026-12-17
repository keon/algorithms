"""
Given a binary tree, determine if it is a valid binary search tree (BST).

Assume a BST is defined as follows:

The left subtree of a node contains only nodes
with keys less than the node's key.
The right subtree of a node contains only nodes
with keys greater than the node's key.
Both the left and right subtrees must also be binary search trees.
Example 1:
    2
   / \
  1   3
Binary tree [2,1,3], return true.
Example 2:
    1
   / \
  2   3
Binary tree [1,2,3], return false.

An in-order scan takes O(n) time and O(h) stack space for height h.

>>> from algorithms.data_structures import ArrayTree
>>> tree = ArrayTree([2, 1, 3])
>>> is_bst(tree), is_bst(ArrayTree([2, 2]))
(True, False)
"""

from algorithms.data_structures.tree import BinaryNode, TreeInput, tree_root
from algorithms.data_structures.tree import TreeNode as TreeNode


def is_bst(root: TreeInput) -> bool:
    """
    :type root: BinaryNode
    :rtype: bool
    """
    root = tree_root(root)

    stack: list[BinaryNode] = []
    pre = None

    while root is not None or stack:
        while root is not None:
            stack.append(root)
            root = root.left
        root = stack.pop()
        if pre is not None and root.val <= pre.val:
            return False
        pre = root
        root = root.right

    return True
