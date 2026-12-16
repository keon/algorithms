"""Count missing child references, counting the empty tree once.

>>> from algorithms import TreeNode
>>> num_empty(TreeNode(2, TreeNode(1)))
3
"""

from algorithms.data_structures import TreeNode


def num_empty(root: TreeNode | None) -> int:
    if root is None:
        return 1
    elif root.left is None and root.right:
        return 1 + num_empty(root.right)
    elif root.right is None and root.left:
        return 1 + num_empty(root.left)
    else:
        return num_empty(root.left) + num_empty(root.right)
