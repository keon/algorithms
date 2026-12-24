"""Visit a binary tree in postorder order (left subtree, right subtree, root).

Both traversals take O(n) time and use O(h) stack space for height h.
The iterative traversal also buffers O(n) values in reverse order.

>>> from algorithms.data_structures import ArrayTree
>>> tree = ArrayTree([2, 1, 3])
>>> postorder(tree)
[1, 3, 2]
"""

from algorithms.data_structures.tree import Node as Node
from algorithms.data_structures.tree import TreeInput, tree_root
from algorithms.data_structures.tree import TreeNode as TreeNode


def postorder(root: TreeInput) -> list[int]:
    root = tree_root(root)
    res: list[int] = []
    if root is None:
        return res
    stack = [root]
    while stack:
        root = stack.pop()
        res.append(root.val)
        if root.left is not None:
            stack.append(root.left)
        if root.right is not None:
            stack.append(root.right)
    res.reverse()
    return res


# Recursive Implementation
def postorder_rec(root: TreeInput, res: list[int] | None = None) -> list[int]:
    root = tree_root(root)
    if res is None:
        res = []
    if root is None:
        return res
    postorder_rec(root.left, res)
    postorder_rec(root.right, res)
    res.append(root.val)
    return res
