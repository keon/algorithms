"""Return the number of nodes in the longest root-to-leaf path.

Visiting n nodes takes O(n) time and O(h) call stack space for height h.

>>> from algorithms import TreeNode
>>> height(TreeNode(2, TreeNode(1)))
2
"""

from algorithms.data_structures.tree import TreeInput, tree_root
from algorithms.data_structures.tree import TreeNode as TreeNode


def height(root: TreeInput) -> int:
    root = tree_root(root)
    if root is None:
        return 0
    else:
        return 1 + max(height(root.left), height(root.right))
