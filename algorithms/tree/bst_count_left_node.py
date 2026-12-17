"""Count nodes that are left children.

Visiting n nodes takes O(n) time and O(h) call stack space for height h.

>>> from algorithms import TreeNode
>>> count_left_node(TreeNode(2, TreeNode(1), TreeNode(3)))
1
"""

from algorithms.data_structures.tree import TreeInput, tree_root
from algorithms.data_structures.tree import TreeNode as TreeNode


def count_left_node(root: TreeInput) -> int:
    root = tree_root(root)
    if root is None:
        return 0
    elif root.left is None:
        return count_left_node(root.right)
    else:
        return 1 + count_left_node(root.left) + count_left_node(root.right)
