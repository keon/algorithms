"""
Given a binary tree, return the zigzag level order traversal
of its nodes' values.
(ie, from left to right, then right to left
for the next level and alternate between).

For example:
Given binary tree [3,9,20,null,null,15,7],
    3
   / \
  9  20
    /  \
   15   7
return its zigzag level order traversal as:
[
  [3],
  [20,9],
  [15,7]
]

Visiting n nodes takes O(n) time and O(n) result space. The pending level uses
O(w) space for maximum width w.

>>> from algorithms.data_structures import ArrayTree
>>> tree = ArrayTree([2, 1, 3])
>>> zigzag_level(tree)
[[2], [3, 1]]
"""

from algorithms.data_structures.tree import TreeInput, tree_root


def zigzag_level(root: TreeInput) -> list[list[int]]:
    root = tree_root(root)
    res: list[list[int]] = []
    if root is None:
        return res
    level = [root]
    flag = 1
    while level:
        current = []
        new_level = []
        for node in level:
            current.append(node.val)
            if node.left is not None:
                new_level.append(node.left)
            if node.right is not None:
                new_level.append(node.right)
        level = new_level
        res.append(current[::flag])
        flag *= -1
    return res
