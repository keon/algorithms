"""Weight each value by its depth, starting at one for the root.

Visiting n nodes takes O(n) time and O(h) call stack space for height h.

>>> from algorithms import TreeNode
>>> depth_sum(TreeNode(2, TreeNode(1), TreeNode(3)), 2)
10
"""

from algorithms.data_structures.tree import TreeInput, tree_root
from algorithms.data_structures.tree import TreeNode as TreeNode


def depth_sum(root: TreeInput, n: int = 1) -> int:
    """Weight the root at depth one. The legacy n argument is unused."""
    return recur_depth_sum(root, 1)


def recur_depth_sum(root: TreeInput, n: int) -> int:
    root = tree_root(root)
    if root is None:
        return 0
    elif root.left is None and root.right is None:
        return root.val * n
    else:
        return (
            n * root.val
            + recur_depth_sum(root.left, n + 1)
            + recur_depth_sum(root.right, n + 1)
        )
