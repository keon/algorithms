"""Visit a binary tree in preorder order (root, left subtree, right subtree).

Both traversals take O(n) time and use O(h) stack space for height h.

>>> from algorithms.data_structures import ArrayTree
>>> tree = ArrayTree([2, 1, 3])
>>> preorder(tree)
[2, 1, 3]
"""

from algorithms.data_structures.tree import Node as Node
from algorithms.data_structures.tree import TreeInput, tree_root
from algorithms.data_structures.tree import TreeNode as TreeNode


def preorder(root: TreeInput) -> list[int]:
    """Function to Preorder"""
    root = tree_root(root)
    res: list[int] = []
    if root is None:
        return res
    stack = []
    stack.append(root)
    while stack:
        root = stack.pop()
        res.append(root.val)
        if root.right is not None:
            stack.append(root.right)
        if root.left is not None:
            stack.append(root.left)
    return res


def preorder_rec(root: TreeInput, res: list[int] | None = None) -> list[int]:
    """Recursive Implementation"""
    root = tree_root(root)
    if res is None:
        res = []
    if root is None:
        return res
    res.append(root.val)
    preorder_rec(root.left, res)
    preorder_rec(root.right, res)
    return res
