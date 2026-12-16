"""Return the number of nodes in the longest root-to-leaf path.

>>> from algorithms import TreeNode
>>> height(TreeNode(2, TreeNode(1)))
2
"""

from algorithms.data_structures import TreeNode


def height(root: TreeNode | None) -> int:
    if root is None:
        return 0
    else:
        return 1 + max(height(root.left), height(root.right))
