"""Visit a binary tree in inorder order (left subtree, root, right subtree).

Both traversals take O(n) time and use O(h) stack space for height h.

>>> from algorithms.data_structures import ArrayTree
>>> tree = ArrayTree([2, 1, 3])
>>> inorder(tree)
[1, 2, 3]
"""

from algorithms.data_structures.tree import BinaryNode, TreeInput, tree_root
from algorithms.data_structures.tree import Node as Node
from algorithms.data_structures.tree import TreeNode as TreeNode


def inorder(root: TreeInput) -> list[int]:
    """In order function"""
    root = tree_root(root)
    res: list[int] = []
    if root is None:
        return res
    stack: list[BinaryNode] = []
    while root is not None or stack:
        while root is not None:
            stack.append(root)
            root = root.left
        root = stack.pop()
        res.append(root.val)
        root = root.right
    return res


def inorder_rec(root: TreeInput, res: list[int] | None = None) -> list[int]:
    """Recursive Implementation"""
    root = tree_root(root)
    if res is None:
        res = []
    if root is None:
        return res
    inorder_rec(root.left, res)
    res.append(root.val)
    inorder_rec(root.right, res)
    return res


if __name__ == "__main__":
    n1 = Node(100)
    n2 = Node(50)
    n3 = Node(150)
    n4 = Node(25)
    n5 = Node(75)
    n6 = Node(125)
    n7 = Node(175)
    n1.left, n1.right = n2, n3
    n2.left, n2.right = n4, n5
    n3.left, n3.right = n6, n7

    assert inorder(n1) == [25, 50, 75, 100, 125, 150, 175]
    assert inorder_rec(n1) == [25, 50, 75, 100, 125, 150, 175]
