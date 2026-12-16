"""
Time complexity : O(n)
"""

from algorithms.data_structures.tree import Node as Node
from algorithms.data_structures.tree import TreeNode


def postorder(root: TreeNode | None) -> list[int]:
    res_temp = []
    res: list[int] = []
    if not root:
        return res
    stack = []
    stack.append(root)
    while stack:
        root = stack.pop()
        res_temp.append(root.val)
        if root.left:
            stack.append(root.left)
        if root.right:
            stack.append(root.right)
    while res_temp:
        res.append(res_temp.pop())
    return res


# Recursive Implementation
def postorder_rec(root: TreeNode | None, res: list[int] | None = None) -> list[int]:
    if root is None:
        return []
    if res is None:
        res = []
    postorder_rec(root.left, res)
    postorder_rec(root.right, res)
    res.append(root.val)
    return res
