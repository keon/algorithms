"""
Time complexity : O(n)
"""

from algorithms.data_structures.tree import Node as Node
from algorithms.data_structures.tree import TreeNode


def preorder(root: TreeNode | None) -> list[int]:
    """Function to Preorder"""
    res: list[int] = []
    if not root:
        return res
    stack = []
    stack.append(root)
    while stack:
        root = stack.pop()
        res.append(root.val)
        if root.right:
            stack.append(root.right)
        if root.left:
            stack.append(root.left)
    return res


def preorder_rec(root: TreeNode | None, res: list[int] | None = None) -> list[int]:
    """Recursive Implementation"""
    if root is None:
        return []
    if res is None:
        res = []
    res.append(root.val)
    preorder_rec(root.left, res)
    preorder_rec(root.right, res)
    return res
