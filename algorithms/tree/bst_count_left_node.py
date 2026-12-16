"""Count nodes that are left children.

>>> from algorithms import TreeNode
>>> count_left_node(TreeNode(2, TreeNode(1), TreeNode(3)))
1
"""

from algorithms.data_structures import TreeNode


def count_left_node(root: TreeNode | None) -> int:
    if root is None:
        return 0
    elif root.left is None:
        return count_left_node(root.right)
    else:
        return 1 + count_left_node(root.left) + count_left_node(root.right)
