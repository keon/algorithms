"""Count missing child references, counting the empty tree once.

Visiting n nodes takes O(n) time and O(h) call stack space for height h.

>>> from algorithms import TreeNode
>>> num_empty(TreeNode(2, TreeNode(1)))
3
"""

from algorithms.data_structures.tree import TreeInput, tree_root
from algorithms.data_structures.tree import TreeNode as TreeNode


def num_empty(root: TreeInput) -> int:
    root = tree_root(root)
    if root is None:
        return 1
    elif root.left is None and root.right is not None:
        return 1 + num_empty(root.right)
    elif root.right is None and root.left is not None:
        return 1 + num_empty(root.left)
    else:
        return num_empty(root.left) + num_empty(root.right)
